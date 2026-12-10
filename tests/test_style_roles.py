"""The role a folder or part name states (style_roles.role_of): the last matching word of a path wins."""
from viewsmith.design.style_roles import role_of


def test_use_case_does_not_override_a_later_role_word():
    assert role_of('internal/usecase/repository') == 'data_access'  # the docstring's own example
    assert role_of('usecase/handlers') == 'api'
    assert role_of('Use Cases') == 'application'
    assert role_of('case study') is None


def test_plural_role_words():
    assert role_of('presenters') == 'presentation' and role_of('stores') == 'data_access'
    assert role_of('apis') == 'api' and role_of('domains') == 'domain' and role_of('repos') == 'data_access'
    assert role_of('uses') is None and role_of('status') is None
