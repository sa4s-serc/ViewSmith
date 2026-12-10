"""Tests of the vendored-folder rule (viewsmith/repo.vendored_dirs). Run: python -m unittest discover tests"""
import os
import tempfile
import unittest

from viewsmith import repo as R
from viewsmith.indexing import file_selector as fs

MIT = 'MIT License\n\nCopyright (c) {} {}\n\nPermission is hereby granted, free of charge, ...\n'
APACHE = '                                 Apache License\n                           Version 2.0, January 2004\n' \
         '      copyright license to reproduce, prepare Derivative Works of,\n'


class Vendored(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.tmp.name, 'acme-labs_shop')  # <owner>_<repo>, as in data/repos_clean
        R._VENDORED.clear()

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, rel, text='x = 1\n'):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w') as f:
            f.write(text)

    def test_monorepo_package_with_project_holder_is_own(self):
        self.put('LICENSE', MIT.format(2020, 'Acme Labs Inc.'))
        self.put('web/LICENSE', MIT.format(2021, 'Acme Labs'))
        self.put('web/src/app.js')
        self.assertEqual(R.vendored_dirs(self.root), set())
        self.assertIn('web/src/app.js', [x['file'] for x in fs.select(self.root, 400)['selected']])

    def test_copied_project_with_other_holder_is_vendored(self):
        self.put('LICENSE', MIT.format(2020, 'Acme Labs'))
        self.put('model/maskrcnn/LICENSE', MIT.format(2018, 'Facebook'))
        self.put('model/maskrcnn/net.py')
        self.assertEqual(R.vendored_dirs(self.root), {'model/maskrcnn'})

    def test_docs_of_vendored_folder_are_skipped(self):
        self.put('LICENSE', MIT.format(2020, 'Acme Labs'))
        self.put('README.md', '# Shop\n')
        self.put('model/maskrcnn/LICENSE', MIT.format(2018, 'Facebook'))
        self.put('model/maskrcnn/README.md', '# Mask R-CNN\n')
        self.assertEqual(sorted(R.doc_texts(self.root)), ['README.md'])
        self.assertNotIn('model/maskrcnn/net.py', [x['file'] for x in fs.select(self.root, 400)['selected']])

    def test_no_root_licence_holder_matches_owner(self):  # the project's own frontend, no licence at the root
        self.put('hub-web/LICENSE', MIT.format(2017, 'The Centre for Acme, The University of X'))
        self.put('lib/flot/LICENSE', MIT.format(2007, 'IOLA and Ole Laursen'))
        self.assertEqual(R.vendored_dirs(self.root), {'lib/flot'})

    def test_licence_without_holder_compared_by_text(self):
        self.put('LICENSE', APACHE)
        self.put('services/api/LICENSE', APACHE)          # the root licence repeated: own package
        self.put('tools/spark-2.4.5/LICENSE', APACHE + 'This product bundles ...\n')  # a different text: copied
        self.assertEqual(R.vendored_dirs(self.root), {'tools/spark-2.4.5'})

    def test_holder_parsing(self):
        self.put('a/LICENSE', 'Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>\n'
                              'Copyright (C) <year>  <name of author>\nCopyright 2019-2021 Jane Doe\n')
        self.assertEqual(R.licence_holder(os.path.join(self.root, 'a'), ['LICENSE']), {'jane', 'doe'})


if __name__ == '__main__':
    unittest.main()
