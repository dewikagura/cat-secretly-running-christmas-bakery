#!/usr/bin/env python3
"""Copy the bundled entry image to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"Bundled entry image not found: {source}")
    destination = Path("/output/entry.png")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError as exc:
        raise SystemExit(f"Could not write {destination}: {exc}") from exc


if __name__ == "__main__":
    main()
