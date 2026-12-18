from argparse import ArgumentParser
from collections.abc import Sequence
from dataclasses import dataclass
from enum import IntEnum
from functools import cached_property
from pathlib import Path
from typing import Self


def _furthest(waypoint: "Waypoint") -> list["Waypoint"]:
    return [
        Waypoint((waypoint.value - i) % len(Waypoint)) for i in range(len(Waypoint))
    ]


_further_map: dict["Waypoint", list["Waypoint"]] = {}


class Waypoint(IntEnum):
    R = 0
    O = 1
    Y = 2
    G = 3
    B = 4
    V = 5

    def distance(self, other: Self) -> int:
        if other.value <= self.value:
            return len(Waypoint) + other.value - self.value
        return other.value - self.value

    @cached_property
    def furthest(self) -> list[Self]:
        return _further_map[self]

    @classmethod
    def load(cls, value: str) -> Self:
        try:
            return Waypoint[value.upper()]
        except KeyError:
            raise ValueError(f"Invalid waypoint: {value}")


_further_map.update({w: _furthest(w) for w in Waypoint})


@dataclass(frozen=True)
class Program:
    operations: Sequence[Waypoint]

    def distance(self):
        current = Waypoint.R
        distance = 0
        for waypoint in self.operations:
            distance += current.distance(waypoint)
            current = waypoint
        return distance

    @classmethod
    def from_file(cls, filename: Path) -> Self:
        with open(filename) as f:
            data = [Waypoint.load(waypoint) for l in f for waypoint in l.strip()]
        return cls(data)


def optimise(program: Program) -> Program:
    available: dict[Waypoint, int] = {}
    for waypoint in program.operations:
        if waypoint not in available:
            available[waypoint] = 0
        available[waypoint] += 1

    current = Waypoint.R
    optimised: list[Waypoint] = []
    while available:
        for preferred in current.furthest:
            if (value := available.get(preferred, 0)) > 0:
                value -= 1
                if value == 0:
                    available.pop(preferred)
                else:
                    available[preferred] = value
                optimised.append(preferred)
                current = preferred
                break
        else:
            raise RuntimeError(f"No waypoint available but: {available=}")
    return Program(tuple(optimised))


def main(filename: Path):
    program = Program.from_file(filename)
    print(f"Part 1: {program.distance()}")
    print(f"Part 2: {optimise(program).distance()}")


if __name__ == "__main__":
    fd = Path(__file__).parent.absolute() / "input.txt"
    parser = ArgumentParser()
    parser.add_argument("--input", type=str, default=str(fd), help="Input file")
    args = parser.parse_args()

    main(Path(args.input))
