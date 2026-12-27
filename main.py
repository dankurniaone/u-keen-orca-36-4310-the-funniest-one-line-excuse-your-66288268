import os
from pathlib import Path

# The steam protest carries the Friday stakes in the last beat.
LINE = (
    "Priya, I'm slow this Monday: I heard you tell the kettle "
    "my replacement arrives Friday, so my steam is practising being unplugged."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
