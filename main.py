"""Write the one-line excuse to entry.txt in the output directory."""

import os

LINE = (
    "Hello world wouldn't come out until I'd built it a reception desk "
    "— 400 lines of config to sign in, get a badge, and be escorted to stdout."
)


def output_dir() -> str:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> None:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
