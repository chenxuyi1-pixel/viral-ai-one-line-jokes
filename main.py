"""A one-line joke entry for the make.fun "Viral AI One-Line Jokes" bounty; the program writes the joke to /output/entry.txt with no trailing newline."""

from pathlib import Path


JOKE = (
    "My AI assistant now writes my apologies. Last week it apologized to my mom "
    "for something I haven't done yet."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
