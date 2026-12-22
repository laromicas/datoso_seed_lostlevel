"""The golden files (tests/golden/*.json): every DAT has its name, seed and expected path, with the settings used."""
import json
from pathlib import Path

import pytest

GOLDEN = sorted((Path(__file__).parent / 'golden').glob('*.json'))


def test_there_are_golden_files():
    assert GOLDEN


@pytest.mark.parametrize('path', GOLDEN, ids=[path.stem for path in GOLDEN])
def test_golden_file_is_complete(path):
    golden = json.loads(path.read_text(encoding='utf-8'))
    assert {'PREFIXES', 'GENERAL'} <= set(golden['generated']['settings'])
    for dat in golden['dats']:
        assert dat['name'] and dat['seed'] and dat['file'], dat
        assert dat['expected']['target'].startswith(dat['expected']['path']), dat
