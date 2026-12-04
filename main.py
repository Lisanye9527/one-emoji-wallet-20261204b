"""One emoji for your wallet today.

Writes exactly one emoji -- the dotted-line face -- to entry.txt.
The wallet is empty to the point of being barely there: just the
outline where the money used to be. No network, no input, no deps.
"""

import os
from pathlib import Path

EMOJI = "🫥"  # U+1FAE5 DOTTED LINE FACE


def main() -> None:
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
