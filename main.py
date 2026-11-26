"""The Worst Pizza Topping — one-line entry.

Writes exactly one line (<=140 chars, a single line, no trailing
newline) to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib
only, no network, no randomness, no environment reads beyond the
output directory.
"""

import os
import shutil

LINE = (
    "New topping: the receipt \u2014 edible paper, zero calories, "
    "and it tastes exactly like the $24 you just spent on it."
)


def clean_output_dir(path):
    """Remove only the contents of the output dir, never the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.remove(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)


def main():
    if not (1 <= len(LINE) <= 140):
        raise SystemExit("entry line must be 1-140 chars, got %d" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clean_output_dir(out_dir)

    entry_path = os.path.join(out_dir, "entry.txt")
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, entry_path)

    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")
    if open(entry_path, "rb").read() != LINE.encode("utf-8"):
        raise SystemExit("read-back bytes mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
