"""Validate the packaged front page and optionally verify a local rebuild."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

MAX_BYTES = 1024 * 1024
SIZE = (1024, 1024)


def validate_jpeg(image: bytes) -> None:
    """Check the size, baseline frame, scan header, and final JPEG marker."""
    if len(image) > MAX_BYTES or not image.startswith(b"\xff\xd8"):
        raise ValueError("Expected a JPEG of at most 1 MiB")

    position = 2
    dimensions = None
    while position + 4 <= len(image):
        if image[position] != 0xFF:
            raise ValueError("Invalid JPEG marker")
        marker = image[position + 1]
        length = int.from_bytes(image[position + 2:position + 4], "big")
        end = position + 2 + length
        if length < 2 or end > len(image):
            raise ValueError("Truncated JPEG segment")

        if marker == 0xC0 and length >= 8:
            height = int.from_bytes(image[position + 5:position + 7], "big")
            width = int.from_bytes(image[position + 7:position + 9], "big")
            dimensions = (width, height)
        if marker == 0xDA:
            if dimensions != SIZE:
                raise ValueError(f"Expected a {SIZE[0]}×{SIZE[1]} baseline JPEG")
            scan = image[end:]
            if len(scan) <= 2 or not scan.endswith(b"\xff\xd9"):
                raise ValueError("Missing JPEG scan data or end marker")
            # Pillow's offline build emits a single scan without restart markers.
            if b"\xff" in scan[:-2].replace(b"\xff\x00", b""):
                raise ValueError("Unexpected marker in the JPEG scan")
            return
        position = end

    raise ValueError("Missing JPEG scan")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true",
                        help="Regenerate and verify the front page using the local build tools")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    image = (root / "entry.jpg").read_bytes()
    validate_jpeg(image)
    if args.rebuild:
        with TemporaryDirectory() as directory:
            subprocess.run(
                [sys.executable, str(root / "build" / "render-svg.py"), directory],
                check=True,
            )
            if (Path(directory) / "entry.jpg").read_bytes() != image:
                raise ValueError("Rebuilt JPEG differs from the packaged entry.jpg")

    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(image)


if __name__ == "__main__":
    main()
