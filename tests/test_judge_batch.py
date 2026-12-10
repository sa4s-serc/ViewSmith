"""Tests of the judge's batch builder (evaluation/judge/build_batch.py). Run: python -m unittest discover tests"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

from evaluation.judge import build_batch as bb


class Batch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.refs = os.path.join(self.tmp, 'refs')
        os.makedirs(self.refs)
        self.keys = ['a_one', 'b_two', 'c_three']
        for k in self.keys:
            Image.new('RGB', (300, 200), 'white').save(os.path.join(self.refs, k + '.png'))
        json.dump({'sample': self.keys}, open(os.path.join(self.tmp, 'sample.json'), 'w'))
        self.sys = os.path.join(self.tmp, 'sys')
        for k in self.keys:
            os.makedirs(os.path.join(self.sys, k))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def build(self, *extra):
        out = os.path.join(self.tmp, 'batch')
        r = subprocess.run([sys.executable, '-m', 'evaluation.judge.build_batch', out, '--sample',
                            os.path.join(self.tmp, 'sample.json'), '--refs', self.refs,
                            '--system', f'S={self.sys}/{{k}}/view.*', *extra], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        kd = out + '_key'
        return out, json.load(open(f'{kd}/key.json')), json.load(open(f'{kd}/missing.json'))

    def test_formats_missing_unreadable_and_key_outside(self):
        Image.new('RGBA', (9000, 100), (0, 0, 0, 0)).save(os.path.join(self.sys, 'a_one', 'view.png'))  # wide, clear
        open(os.path.join(self.sys, 'b_two', 'view.png'), 'wb').write(b'not an image')
        out, key, missing = self.build('--repeat', '0')
        self.assertEqual(len(key), 1)
        self.assertEqual({(m['repo'], m['reason'].split()[0]) for m in missing}, {('b_two', 'unreadable'), ('c_three', 'no')})
        case = os.path.join(out, 'cases', next(iter(key)))
        im = Image.open(os.path.join(case, 'generated.png'))
        self.assertEqual(im.size, (4096, 46))
        self.assertEqual(im.convert('RGB').getpixel((10, 10)), (255, 255, 255))  # transparent shown on white
        self.assertFalse(os.path.exists(os.path.join(out, 'key.json')))
        self.assertEqual(sorted(os.listdir(case)), ['generated.png', 'ground_truth.png'])

    @unittest.skipUnless(shutil.which('rsvg-convert'), 'rsvg-convert not installed')
    def test_svg_converted(self):
        open(os.path.join(self.sys, 'a_one', 'view.svg'), 'w').write(
            '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="30"><rect width="40" height="30" fill="red"/></svg>')
        _, key, _ = self.build('--repeat', '0')
        self.assertEqual([v['size'] for v in key.values()], [[40, 30]])

    def test_repeats_point_to_their_first_copy(self):
        for k in self.keys:
            Image.new('RGB', (50, 50), 'black').save(os.path.join(self.sys, k, 'view.png'))
        out, key, _ = self.build('--repeat', '0.5', '--slice-size', '2')
        rep = {c: v for c, v in key.items() if 'repeat_of' in v}
        slices = json.load(open(os.path.join(out, 'slices.json')))
        which = lambda c: next(i for i, (lo, hi) in enumerate(slices) if lo <= c <= hi)
        for c, v in rep.items():  # never judged by the judge of its first copy
            self.assertNotEqual(which(c), which(v['repeat_of']))
        for lo, hi in slices:  # one view per repository in a slice
            repos = [v['repo'] for c, v in key.items() if lo <= c <= hi]
            self.assertEqual(len(repos), len(set(repos)))
        self.assertEqual(len(key), 5)
        self.assertEqual(len(rep), 2)
        for v in rep.values():
            self.assertEqual(key[v['repeat_of']]['repo'], v['repo'])
            self.assertNotIn('repeat_of', key[v['repeat_of']])

    def test_png_with_broken_text_chunk(self):
        p = os.path.join(self.tmp, 'x.png')
        Image.new('RGB', (20, 10), 'blue').save(p)
        b = open(p, 'rb').read()
        chunk = (5).to_bytes(4, 'big') + b'zTXt' + b'hello' + b'\0\0\0\0'  # a wrong checksum
        open(p, 'wb').write(b[:33] + chunk + b[33:])
        with self.assertRaises(Exception):
            Image.open(p).load()
        self.assertEqual(bb.save_pixels(p, os.path.join(self.tmp, 'y.png'), 4096), (20, 10))


if __name__ == '__main__':
    unittest.main()
