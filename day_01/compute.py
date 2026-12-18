from argparse import ArgumentParser
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from operator import itemgetter
from pathlib import Path
from typing import Self

from utils.operations import mult


@dataclass(frozen=True)
class Inventory:
    items: Mapping[int, int]

    def usage(self, n: int, *, most_used: bool = True) -> tuple[int, ...]:
        return tuple(
            item[0]
            for item in sorted(
                self.items.items(),
                key=itemgetter(1),
                reverse=most_used,
            )[:n]
        )

    @classmethod
    def from_file(cls, filename: Path) -> Self:
        items = defaultdict(int)
        with open(filename) as f:
            for i, line in enumerate(f):
                if line := line.strip():
                    try:
                        item_id = int(line)
                    except ValueError:
                        print(f"Invalid line {i}: {line!r}")
                        break
                    else:
                        items[item_id] += 1
        return cls(items)


def q1(inventory: Inventory) -> int:
    return mult(*inventory.usage(3))


def q2(inventory: Inventory) -> int:
    return mult(*inventory.usage(3, most_used=False))


def main(filename: Path):
    inventory = Inventory.from_file(filename)
    print(f"Part 1: {q1(inventory)}")
    print(f"Part 2: {q2(inventory)}")


if __name__ == "__main__":
    fd = Path(__file__).parent.absolute() / "input.txt"
    parser = ArgumentParser()
    parser.add_argument("--input", type=str, default=str(fd), help="Input file")
    args = parser.parse_args()

    main(Path(args.input))
