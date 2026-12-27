"""Write the coffee machine's Monday excuse to entry.txt.

The machine overheard its own replacement being discussed with the
kettle, so the slow steam is a protest, not a warm-up problem.
"""

import os

LINE = (
    "Sorry I'm slow this Monday, Priya: I heard you tell the kettle "
    "my replacement arrives Friday, so my steam won't hurry until "
    "you apologise to the beans."
)


def write_entry():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    targets = list(dict.fromkeys(targets))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
