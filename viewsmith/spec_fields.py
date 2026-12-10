"""The spec's multi-valued visual fields, read in one place. A field may list several values ("uni, bi"); NA and
empty mean the field gives nothing to follow."""


def values(spec, field):
    return {x.strip().lower() for x in str(spec.get(field) or '').split(',')} - {'', 'na'}


def connectors(spec):
    """Connectors Direction for plain connectors (UML dependencies, class relations and messages stay directed):
    two_headed: every connector has two heads (only 'bi');
    merge_reverse: a reverse pair A -> B, B -> A is one two-headed arrow ('bi' among the values, e.g. 'uni, bi');
    no_heads: connectors are lines without heads (only 'no').
    Anything else (uni, NA, 'uni, no', bus ...) draws one head."""
    v = values(spec, 'Connectors Direction')
    return {'two_headed': v == {'bi'}, 'merge_reverse': 'bi' in v, 'no_heads': v == {'no'}}
