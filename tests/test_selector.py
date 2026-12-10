"""Tests of the file selector (viewsmith/prepare/file_selector.py). Run: python -m unittest discover tests"""
import os
import tempfile
import unittest

from viewsmith.indexing import file_selector as fs


class Selector(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, rel, text='x = 1\n'):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w').write(text)

    def test_binary_dropped_by_content(self):  # an architecture-named Keynote file and an AppleDouble ._ file
        for rel in ('docs/architecture.key', 'src/._mod.py'):
            p = os.path.join(self.root, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'wb').write(b'PK\x03\x04\x00\x00 architecture')
        self.put('src/mod.py')
        tp = fs.third_party_dirs(self.root)
        for rel in ('docs/architecture.key', 'src/._mod.py'):
            self.assertEqual(fs.classify(rel, os.path.join(self.root, rel), tp), ('drop', 'binary or data'))
        self.assertNotEqual(fs.classify('src/mod.py', os.path.join(self.root, 'src/mod.py'), tp)[0], 'drop')

    def test_binary_test_keeps_old_encodings(self):  # raw key bytes are binary; GBK or Latin-1 comments in code are text
        self.assertTrue(fs.is_binary(bytes(range(128, 160)) + b'\x01\x02'))
        self.assertFalse(fs.is_binary('    int count = table.size();  // \u8ba1\u6570\u5668\n'.encode('gbk') * 20))
        self.assertFalse(fs.is_binary('# caf\u00e9 r\u00e9sum\u00e9\n'.encode('latin-1')))
        self.assertFalse(fs.is_binary(b''))

    def test_tier1_capped_docs_left_out_first(self):  # budget 10: tier 1 gets 6, code still gets 4
        for i in range(12):
            self.put(f'docs/page{i:02}.md', '# Page\n')
        self.put('Dockerfile', 'FROM python\n')
        self.put('deploy/k8s/app.yaml', 'apiVersion: v1\nkind: Service\n')
        for i in range(5):
            self.put(f'src/mod{i}.py')
        s = fs.select(self.root, 10)
        t1 = [x['file'] for x in s['selected'] if x['tier'] == 1]
        self.assertEqual(len(t1), 6)
        self.assertIn('Dockerfile', t1)
        self.assertIn('deploy/k8s/app.yaml', t1)
        self.assertEqual(sum(x['tier'] == 2 for x in s['selected']), 4)
        self.assertEqual(len([f for f in s['over_budget'] if f.startswith('docs/')]), 8)

    def test_small_tier1_unchanged(self):
        self.put('Dockerfile', 'FROM python\n')
        self.put('src/app.py')
        self.assertEqual([x['file'] for x in fs.select(self.root, 400)['selected']], ['Dockerfile', 'src/app.py'])

    def test_deploy_tool_folders_skipped(self):
        self.put('.terraform/modules/vpc/main.tf', 'resource "aws_vpc" "x" {}\n')
        self.put('.aws-sam/build/Fn/app.py')
        self.put('main.tf', 'resource "aws_s3_bucket" "b" {}\n')
        self.assertEqual([x['file'] for x in fs.select(self.root, 400)['selected']], ['main.tf'])

    def test_minified_library_dropped(self):  # Linguist: .js/.css lines averaging over 110 characters
        self.put('public/js/flatpickr.js', '/* flatpickr v4.5.2, @license MIT */\n' + 'var a=1;' * 2000 + '\n')
        self.put('public/js/main.js', 'const picker = flatpickr("#date");\nexport default picker;\n')
        s = fs.select(self.root, 400)
        self.assertEqual([x['file'] for x in s['selected']], ['public/js/main.js'])
        self.assertEqual(s['dropped'].get('minified (Linguist)'), 1)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'needs named pipes')
    def test_named_pipe_dropped_not_read(self):
        os.mkfifo(os.path.join(self.root, 'pipe.txt'))
        self.put('src/app.py')
        s = fs.select(self.root, 400)
        self.assertEqual(s['dropped'].get('not a regular file'), 1)


if __name__ == '__main__':
    unittest.main()
