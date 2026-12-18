from pathlib import Path

import pytest

from day_02.compute import Program, Waypoint


@pytest.fixture(scope="session")
def input_data() -> Program:
    return Program.from_file(Path(__file__).parent.absolute() / "input.txt")


class TestWaypoint:
    @pytest.mark.parametrize(
        "a, b, expected",
        (
            ("r", "o", 1),
            ("r", "r", 6),
            ("r", "v", 5),
            ("o", "r", 5),
        ),
    )
    def test_distance(self, a: str, b: str, expected: int):
        wa = Waypoint.load(a)
        wb = Waypoint.load(b)
        assert wa.distance(wb) == expected


@pytest.mark.parametrize(
    "small_ex, expected",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_small_distance(small_ex: str, expected: int):
    program = Program(tuple(Waypoint.load(w) for w in small_ex))
    assert program.distance() == expected


def test_input(input_data: Program):
    assert input_data.distance() == 3756
