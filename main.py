"""World's Worst Guard Dog: The Snack Heist — wordless comedy entry.

Copies the bundled entry.png (a dopey guard dog proudly boosting a tiny
raccoon up to a kitchen counter full of donuts and cookies) into the
output directory the grader provides.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled image missing: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    if size != source.stat().st_size:
        raise IOError(f"copy truncated: {size} != {source.stat().st_size}")
    print(f"wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
