from argparse import ArgumentParser
from collections.abc import Sequence
from dataclasses import dataclass
from enum import IntEnum
from pathlib import Path
from typing import Self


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

    @classmethod
    def load(cls, value: str) -> Self:
        try:
            return Waypoint[value.upper()]
        except KeyError:
            raise ValueError(f"Invalid waypoint: {value}")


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


def main(filename: Path):
    program = Program.from_file(filename)
    print(f"Part 1: {program.distance()}")


if __name__ == "__main__":
    fd = Path(__file__).parent.absolute() / "input.txt"
    parser = ArgumentParser()
    parser.add_argument("--input", type=str, default=str(fd), help="Input file")
    args = parser.parse_args()

    main(Path(args.input))
