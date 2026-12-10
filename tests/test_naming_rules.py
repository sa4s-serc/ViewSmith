"""Fact names: file names stay whole; a definition line in documentation names a part, it is not a variable."""
from viewsmith.indexing.fact_extractor import norm
from viewsmith.indexing.fact_inventory import is_variable_use


def test_file_names_are_not_cut_to_their_extension():
    assert len({norm(n) for n in ('package.json', 'tsconfig.json', 'settings.json')}) == 3
    assert norm('nginx.conf') != norm('redis.conf')
    assert norm('core.MasterDb') == norm('MasterDb')  # qualified names still join their last part


def test_doc_definition_line_is_not_a_variable():
    assert not is_variable_use('Redis', 'Redis: in-memory cache for user sessions', doc=True)
    assert is_variable_use('redis', 'redis: 6379')  # a setting in a config file still is
    assert is_variable_use('HOST', 'HOST=localhost', doc=True)
