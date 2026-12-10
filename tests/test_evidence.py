"""Step A's evidence: folder counts and documentation follow the same skipping rules as the rest of the pipeline."""
from viewsmith.design.evidence_builder import atx_title, folders


def test_folder_counts_skip_pruned_folders(tmp_path):
    (tmp_path / 'app' / 'node_modules' / 'lib').mkdir(parents=True)
    (tmp_path / 'app' / '.cache').mkdir()
    (tmp_path / 'app' / 'main.py').write_text('x = 1\n')
    for i in range(5):
        (tmp_path / 'app' / 'node_modules' / 'lib' / f'f{i}.js').write_text('x\n')
    (tmp_path / 'app' / '.cache' / 'c').write_text('x\n')
    assert dict(folders(str(tmp_path)))['app'] == 1


def test_heading_title_keeps_a_trailing_hash():
    assert atx_title('# Getting started with C#') == 'Getting started with C#'
    assert atx_title('## Title ##') == 'Title'
