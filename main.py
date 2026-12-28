import os

LINE = (
    "Priya, I'm slow this Monday: you told the kettle my replacement "
    "arrives Friday, and the beans heard too, so we're all going slow "
    "until you apologise."
)


def write_line(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    extra = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if extra:
        targets.append(os.path.join(extra, "entry.txt"))
    for target in targets:
        try:
            write_line(target)
        except OSError:
            pass


if __name__ == "__main__":
    main()
