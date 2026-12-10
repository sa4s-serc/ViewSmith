"""Dev/test guard of the experiment: a key listed under 'test' in dataset/split/split.json is refused without
--i-mean-test. The split file is not part of this package, so here the guard refuses nothing."""
import json
import os
import sys

SPLIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dataset', 'split', 'split.json')


def test_keys():
    if not os.path.exists(SPLIT):
        return set()
    return set(json.load(open(SPLIT, encoding='utf-8'))['test']['all'])


def refuse_test(keys, i_mean_test):
    hit = sorted(set(keys) & test_keys())
    if hit and not i_mean_test:
        sys.exit(f'refusing to run {len(hit)} test repositories (e.g. {hit[0]}) without --i-mean-test '
                 f'(protocol: the test set is run once, after approval)')
