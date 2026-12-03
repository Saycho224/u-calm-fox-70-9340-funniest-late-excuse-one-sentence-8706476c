"""Copy the one-sentence late excuse to the grader's output file.

Reads entry.txt shipped beside this script and writes it verbatim to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Python 3.13 standard library only.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print(f"error: {source} not found", file=sys.stderr)
        return 1
    text = source.read_text(encoding="utf-8")
    # Fail fast on the competition gate: 1-199 chars, not only whitespace.
    if not text.strip() or len(text) > 199:
        print(
            f"error: entry.txt must be 1-199 chars, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
