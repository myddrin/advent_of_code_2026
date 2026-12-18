from pathlib import Path

import pytest

from day_01.compute import Inventory, q1


@pytest.fixture(scope="session")
def small_ex() -> Inventory:
    return Inventory.from_file(Path(__file__).parent.absolute() / "small_ex.txt")


@pytest.fixture(scope="session")
def input_data() -> Inventory:
    return Inventory.from_file(Path(__file__).parent.absolute() / "input.txt")


def test_q1_small(small_ex: Inventory):
    assert q1(small_ex) == 186276


def test_q1_input(input_data: Inventory):
    assert q1(input_data) == 76923790
