import os
from pathlib import Path

ENTRY = "Our codebase gives off three-auth-systems-and-a-prayer energy, with handleStuff2 quietly moving the money."


def main():
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
