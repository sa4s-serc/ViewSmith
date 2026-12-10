"""Tests of the README choice (viewsmith/repo.main_readme)."""
import unittest

from viewsmith.repo import main_readme


def pick(*names, longest=None):
    return main_readme({n: ('word ' * (50 if n == longest else 10)) for n in names})[0]


class MainReadme(unittest.TestCase):
    def test_english_variant_first(self):
        self.assertEqual(pick('README.md', 'README_EN.md'), 'README_EN.md')
        self.assertEqual(pick('README.md', 'README.en.md'), 'README.en.md')
        self.assertEqual(pick('readme.md', 'readme-en.md'), 'readme-en.md')

    def test_untagged_over_translation(self):
        self.assertEqual(pick('README-es.md', 'README.md'), 'README.md')
        self.assertEqual(pick('README-zh-CN.md', 'README.md', longest='README-zh-CN.md'), 'README.md')

    def test_longest_untagged(self):
        self.assertEqual(pick('README.md', 'README.txt', longest='README.md'), 'README.md')
        self.assertEqual(pick('README.md', 'README', longest='README'), 'README')

    def test_only_root(self):
        self.assertEqual(pick('docs/README.md'), '')
        self.assertEqual(pick('docs/README.md', 'README.rst'), 'README.rst')

    def test_none(self):
        self.assertEqual(main_readme({'docs/x.md': 'a'}), ('', ''))


if __name__ == '__main__':
    unittest.main()
