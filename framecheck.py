#!/usr/bin/env python3
"""Check numbered image sequences before shipping them to the web."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys

IMAGE_EXTENSIONS = {".avif", ".gif", ".jpeg", ".jpg", ".png", ".webp"}
FRAME_NAME = re.compile(r"(.*?)([0-9]+)$")


def inspect(directory):
    groups = defaultdict(list)
    issues = []
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        match = FRAME_NAME.fullmatch(path.stem)
        if not match:
            issues.append(f"Missing frame number: {path.name}")
            continue
        prefix, digits = match.groups()
        groups[prefix].append((int(digits), len(digits), path, path.stat().st_size))

    if not groups:
        issues.append("No numbered images found.")

    for prefix, frames in sorted(groups.items()):
        sizes = [size for _, _, _, size in frames]
        print(f"{prefix or '(no prefix)'}: {len(frames)} files, "
              f"{sum(sizes) / 1024**2:.2f} MiB total")
        largest = max(frames, key=lambda frame: frame[3])
        print(f"  Largest: {largest[2].name} ({largest[3] / 1024:.1f} KiB)")

        if len({path.suffix for _, _, path, _ in frames}) > 1:
            issues.append(f"{prefix!r}: mixed filename extensions.")
        if len({width for _, width, _, _ in frames}) > 1:
            issues.append(f"{prefix!r}: inconsistent frame-number padding.")

        previous = None
        for number, _, path, size in sorted(frames):
            if size == 0:
                issues.append(f"Empty file: {path.name}")
            if previous is not None:
                if number == previous:
                    issues.append(f"Duplicate frame {number}: {path.name}")
                elif number > previous + 1:
                    start, end = previous + 1, number - 1
                    missing = str(start) if start == end else f"{start}–{end}"
                    issues.append(f"{prefix!r}: missing frames {missing}.")
            previous = number
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Folder containing the frames")
    args = parser.parse_args()
    try:
        issues = inspect(args.directory)
    except OSError as error:
        print(f"framecheck: {error}", file=sys.stderr)
        return 2

    for issue in issues:
        print(issue, file=sys.stderr)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
