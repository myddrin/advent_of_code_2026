from argparse import ArgumentParser
from pathlib import Path


def main(filename: Path):
    raise NotImplementedError()


if __name__ == "__main__":
    fd = Path(__file__).parent.absolute() / "input.txt"
    parser = ArgumentParser()
    parser.add_argument("--input", type=str, default=str(fd), help="Input file")
    args = parser.parse_args()

    main(Path(args.input))
