from pathlib import Path

import pytest

from day_02.compute import Program, Waypoint, optimise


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
        "waypoint, expected",
        (
            ("r", "rvbgyo"),
            ("o", "orvbgy"),
            ("y", "yorvbg"),
            ("g", "gyorvb"),
            ("b", "bgyorv"),
            ("v", "vbgyor"),
        ),
    )
    def test_furthest(self, waypoint: str, expected: str):
        w = Waypoint[waypoint.upper()]
        assert "".join(p.name.lower() for p in w.furthest) == expected


@pytest.mark.parametrize(
    "small_ex, expected",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
        # from q2:
        ("rrbbyy", 32),
        ("rvvvbg", 33),
        ("rvgyyyoooo", 55),
        ("rrrvvvbbbgggyyyooo", 103),
    ),
)
def test_small_distance(small_ex: str, expected: int):
    program = Program(tuple(Waypoint.load(w) for w in small_ex))
    assert program.distance() == expected


@pytest.mark.parametrize(
    "small_ex, expected",
    (
        ("rybryb", "rrbbyy"),
        ("vrvbvg", "rvvvbg"),
        ("groovyyoyo", "rvgyyyoooo"),
        ("roygbvroygbvroygbv", "rrrvvvbbbgggyyyooo"),
    ),
)
def test_optimise(small_ex: str, expected: str):
    original = Program(tuple(Waypoint.load(w) for w in small_ex))
    optimised = optimise(original)
    new_program = "".join(w.name.lower() for w in optimised.operations)
    assert len(new_program) == len(small_ex), "same length"
    assert new_program == expected
    assert optimise(optimised) == optimised, "idempotent"
    assert optimised.distance() >= original.distance(), "better"


def test_q1(input_data: Program):
    assert input_data.distance() == 3756


def test_q2(input_data: Program):
    assert optimise(input_data).distance() == 6247
