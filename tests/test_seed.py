"""The 2.0 definition: golden files, and a whole run with no network."""
from pathlib import Path

from datoso.testing import check_definition, golden, run_offline

from datoso_seed_lostlevel.seed import SEED

TESTS = Path(__file__).parent


def test_definition():
    assert check_definition(SEED) == []


def test_golden(update_golden):
    assert golden(SEED, TESTS / 'golden', update=update_golden) == []


def test_run(tmp_path):
    run = run_offline(SEED, TESTS / 'fixtures' / 'fetch', tmp_path)
    assert (run.fetched.result, run.processed.exit_code) == ('ok', 0)
    assert len(run.downloaded) == 7
    assert len(run.placed) == 5
    assert 'Consoles/Sega/Mega Drive - Genesis/Lost Level/Extras/001e - Lost Level Archive - Sega - ' \
        'Mega Drive - Genesis (Extras) (v20260515).xml' in run.placed
