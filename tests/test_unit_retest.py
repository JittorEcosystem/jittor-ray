"""A follow-up on a different Jittor revision must leave the pin untouched."""
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from runtime import verify_sources
from support_matrix import render, state, validate


@pytest.fixture
def results():
    return json.loads((ROOT / 'support/results.json').read_bytes())


@pytest.mark.parametrize('en', [True, False])
def test_distinguish_pin_and_followup(results, en):
    support, page = render(verify_sources(), results, en)
    assert state({'id': 'unit-tests'}, 'CUDA', results) == 'blocked'
    assert 'f722430a' in support and '20/23' in support and '11/11' in support
    assert '14 / 1 / 2 | 15 / 0 / 2' in page and '6 / 0 / 0 | 6 / 0 / 0' in page
    assert results['unit_retest']['failure']['assertion'] in page
    assert 'Slurm 300983' in page.split('id="offline-training"')[1]
    assert '60' in page.split('id="offline-training"')[1]


@pytest.mark.parametrize('field', ['source', 'fallback', 'missing', 'skipped', 'timing',
                                   'transfer', 'comparison', 'reused', 'peer'])
def test_invalid_followup(results, field):
    data = results['unit_retest']
    single = data['runs']['single']['jittor']
    if field == 'source':
        data['sources'].popitem()
    elif field == 'fallback':
        data['fallback_delta'] = 1
    elif field == 'missing':
        data['runs']['dual']['torch']['outcomes'].popitem()
    elif field == 'skipped':
        single['outcomes'][next(iter(results['cuda_units']['skip_reasons']))] = 'passed'
    elif field == 'timing':
        single['outcomes'][data['failure']['node']] = 'passed'
    elif field == 'transfer':
        data['transfer_check']['core_commit'] = 'a' * 40
    elif field == 'comparison':
        data['comparison']['input_sha256'].pop('oracle')
    elif field == 'reused':
        single['raw_sha256'] = data['runs']['single']['torch']['raw_sha256']
    elif field == 'peer':
        del data['runs']['cpu']['torch']
    with pytest.raises(ValueError):
        validate(results, verify_sources())
