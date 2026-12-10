"""Count the lines of code of the sampled repositories (used for the size range in Sec. III).

Usage: python -m evaluation.count_loc <repos_dir> data/sample.csv data/sample_loc.csv

Lines of code are the non-blank lines of source files, identified by extension. Version-control folders and
vendored or generated dependency folders are skipped. The repositories are the cleaned copies used in the
experiments (diagram sources and images removed); they are not part of this package.
"""
import csv
import os
import sys

SOURCE_EXT = {
    '.py', '.java', '.kt', '.kts', '.scala', '.groovy', '.js', '.jsx', '.mjs', '.cjs', '.ts', '.tsx', '.vue',
    '.svelte', '.go', '.rs', '.c', '.h', '.cc', '.cpp', '.cxx', '.hpp', '.hh', '.cs', '.fs', '.vb', '.swift', '.m',
    '.mm', '.rb', '.php', '.pl', '.pm', '.lua', '.r', '.dart', '.ex', '.exs', '.erl', '.hrl', '.clj', '.hs', '.ml',
    '.sh', '.bash', '.ps1', '.sql', '.sol', '.html', '.css', '.scss', '.less', '.tf', '.proto', '.ino',
}
SKIP_DIRS = {'.git', '.hg', '.svn', 'node_modules', 'vendor', 'third_party', 'bower_components', '.venv', 'venv',
             '__pycache__', 'dist', 'build', 'target', '.idea', '.vscode'}


def count(root):
    total = 0
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if os.path.splitext(f)[1].lower() not in SOURCE_EXT:
                continue
            try:
                with open(os.path.join(d, f), 'rb') as fh:
                    total += sum(1 for line in fh if line.strip())
            except OSError:
                pass
    return total


def main(repos, sample, out):
    keys = [r['key'] for r in csv.DictReader(open(sample, encoding='utf-8'))]
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(['key', 'loc'])
        for k in keys:
            w.writerow([k, count(os.path.join(repos, k))])


if __name__ == '__main__':
    main(*sys.argv[1:4])
