import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

NOTE = (
    "House rules: last one up makes the tea. You lost. Again. "
    "Kettle's already on, because I cheat for you."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(NOTE) <= 140 and NOTE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE)
    # Deterministic: same bytes every run, no trailing newline drift.
    with open(path, encoding="utf-8") as f:
        assert f.read() == NOTE


if __name__ == "__main__":
    main()
