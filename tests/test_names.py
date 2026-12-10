"""Name matching (names.py, ground.generic) on names the ASCII rules cannot read."""
from viewsmith.names import merge_key, similar
from viewsmith.design.grounder import generic


def test_names_without_ascii_are_not_all_the_same():
    assert merge_key('数据库') != merge_key('用户界面')  # were both '': merged as twins in Step D
    assert not similar('数据库', '用户界面')               # were similar: one vote cluster in Step C
    assert similar('数据库', '数据库')
    assert not generic('用户界面')                         # was dropped as a generic name
    assert generic('---') and generic('')


def test_similar_is_symmetric():
    a, b = 'Process Processor Processing', 'Process Queue Worker'
    assert similar(a, b) == similar(b, a)
