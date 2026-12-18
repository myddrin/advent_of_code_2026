from pathlib import Path

import pytest


@pytest.fixture(scope="session")
def small_ex_txt() -> Path:
    return Path(__file__).parent.absolute() / "small_ex.txt"


@pytest.fixture(scope="session")
def input_txt() -> Path:
    return Path(__file__).parent.absolute() / "input.txt"
