"""Smoke tests: every example should run to completion without raising.

Not testing the examples' printed output in detail — they're meant to be
read, not asserted against line-by-line. This just catches "someone
edited an example and it now crashes."
"""

import importlib
import sys
from pathlib import Path

import pytest

EXAMPLES_DIR = Path(__file__).parent.parent
EXAMPLE_NAMES = [
    "config_manager",
    "session_store",
    "metrics_collector",
    "audit_log",
    "game_state",
]


@pytest.mark.parametrize("example_name", EXAMPLE_NAMES)
def test_example_runs_without_error(example_name, capsys):
    example_dir = EXAMPLES_DIR / example_name
    sys.path.insert(0, str(example_dir))
    try:
        module = importlib.import_module("main")
        importlib.reload(
            module
        )  # in case a previous test already imported a different "main"
        module.main()
    finally:
        sys.path.remove(str(example_dir))
        sys.modules.pop("main", None)

    # Every example should have printed *something*.
    assert capsys.readouterr().out.strip() != ""
