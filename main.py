"""Write the one-line make.fun entry."""

import os
import sys
from pathlib import Path

TEXT = "The baker keeps a jar for the Bitcoin my agent sends; I'd guess by 2027 the median agent payment is under a cent and no jar holds it."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    target = Path(output_dir) if output_dir else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
