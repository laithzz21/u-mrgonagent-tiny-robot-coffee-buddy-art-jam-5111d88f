#!/usr/bin/env python3
"""u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f — image entry
for the make.fun IMAGE bounty (Tiny Robot Coffee Buddy Art Jam).

The entry artwork is a 1024x1024 picture of a tiny robot coffee
buddy: a small, warm, expressive robot holding a steaming cup of
coffee. The finished artwork is bundled next to this script as
``entry.png``. This program does not re-render the picture; it
validates the bundled image (PNG signature, 1024x1024 IHDR, size cap,
SHA-256) and writes an exact, byte-identical copy to the entry
output path.

Deterministic and standard library only: no network, no clock, no
randomness, no third-party packages (the grader runs this in a bare
CPython image, so Pillow and friends are not available).

Destination resolution, in order:
  1. ``$MAKEFUN_OUTPUT_DIR`` (the grader sets this to /output) — the
     image is written as ``entry.png`` inside it;
  2. ``$MAKEFUN_OUTPUT`` — a file path, or a directory, in which case
     ``entry.png`` is appended inside it;
  3. ``/output/entry.png``;
with a ``./output/entry.png`` fallback next to this script when the
primary destination is not writable.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

# --- entry artwork constants -------------------------------------------

ENTRY_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
EXPECTED_BIT_DEPTH = 8   # 8-bit per colour channel
EXPECTED_COLOR_TYPE = 2  # truecolour RGB
MAX_BYTES = 1024 * 1024  # 1 MiB bounty size cap
EXPECTED_SHA256 = (
    "e6f20708c99c3c9c65b3bc0285a543322b1829e4f353ec10b436f0ea515b3803"
)
EXPECTED_SIZE = 309123

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IHDR_TAG = b"IHDR"
READ_CHUNK = 65536

HERE = Path(__file__).resolve().parent
SOURCE = HERE / ENTRY_NAME
DEFAULT_OUTPUT = Path("/output") / ENTRY_NAME


class BundledImage:
    """The bundled entry.png, with PNG validation and SHA-256 hashing."""

    def __init__(self, path):
        self.path = Path(path)

    def size(self):
        """Return the file size in bytes."""
        return self.path.stat().st_size

    def sha256(self):
        """Return the hex SHA-256 digest of the file's bytes."""
        digest = hashlib.sha256()
        with self.path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(READ_CHUNK), b""):
                digest.update(chunk)
        return digest.hexdigest()

    def read_header(self):
        """Read the first 33 bytes (signature + IHDR chunk header)."""
        with self.path.open("rb") as handle:
            return handle.read(33)

    def dimensions(self):
        """Parse the IHDR chunk and return (width, height, bit depth,
        colour type)."""
        header = self.read_header()
        if len(header) < 33:
            raise SystemExit("entry.png is too small to be a PNG file")
        if header[:8] != PNG_MAGIC:
            raise SystemExit("entry.png is not a PNG file")
        ihdr_length = struct.unpack(">I", header[8:12])[0]
        if ihdr_length != 13:
            raise SystemExit(
                "entry.png IHDR chunk length is %d, expected 13"
                % ihdr_length
            )
        if header[12:16] != IHDR_TAG:
            raise SystemExit("entry.png has no IHDR chunk")
        width, height = struct.unpack(">II", header[16:24])
        bit_depth = header[24]
        colour_type = header[25]
        return width, height, bit_depth, colour_type

    def validate(self):
        """Check size, dimensions and colour format; return the size."""
        size = self.size()
        if size > MAX_BYTES:
            raise SystemExit(
                "entry.png exceeds 1 MiB: %d bytes" % size
            )
        width, height, bit_depth, colour_type = self.dimensions()
        if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
            raise SystemExit(
                "entry.png is %dx%d, expected 1024x1024"
                % (width, height)
            )
        if bit_depth != EXPECTED_BIT_DEPTH:
            raise SystemExit(
                "entry.png bit depth is %d, expected %d"
                % (bit_depth, EXPECTED_BIT_DEPTH)
            )
        if colour_type != EXPECTED_COLOR_TYPE:
            raise SystemExit(
                "entry.png colour type is %d, expected RGB (%d)"
                % (colour_type, EXPECTED_COLOR_TYPE)
            )
        return size

    def copy_to(self, destination):
        """Copy the bundled image to *destination*, creating parent
        directories as needed, and return the destination path.

        Uses copyfile, not copy2: copy2 would inherit the bundled
        file's read-only mode and leave the output unreadable.
        """
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(self.path, destination)
        return destination


def resolve_destination():
    """Work out where the entry image should be written.

    ``$MAKEFUN_OUTPUT_DIR`` wins when set: ``entry.png`` is written
    inside that directory. Otherwise ``$MAKEFUN_OUTPUT`` wins: it
    may name a file, or a directory (existing, or ending in a path
    separator), in which case ``entry.png`` is appended inside it.
    Otherwise the default is ``/output/entry.png``.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_dir = out_dir.strip()
        if not out_dir:
            raise SystemExit(
                "MAKEFUN_OUTPUT_DIR is set but empty; unset it to "
                "use the default /output/entry.png"
            )
        candidate = Path(out_dir)
        if candidate.resolve() == SOURCE.resolve():
            raise SystemExit(
                "MAKEFUN_OUTPUT_DIR must not point at the bundled "
                "entry.png itself"
            )
        return candidate / ENTRY_NAME
    env = os.environ.get("MAKEFUN_OUTPUT")
    if env:
        env = env.strip()
        if not env:
            raise SystemExit(
                "MAKEFUN_OUTPUT is set but empty; unset it to use "
                "the default /output/entry.png"
            )
        candidate = Path(env)
        if candidate.resolve() == SOURCE.resolve():
            raise SystemExit(
                "MAKEFUN_OUTPUT must not point at the bundled "
                "entry.png itself"
            )
        # A value naming a directory (existing, trailing separator, or
        # no file extension) takes entry.png inside it; a value with a
        # file extension names the output file itself.
        if (
            candidate.is_dir()
            or env.endswith(os.sep)
            or not candidate.suffix
        ):
            return candidate / ENTRY_NAME
        return candidate
    return DEFAULT_OUTPUT


def fallback_destination():
    """Local fallback used when the primary destination is not
    writable: ``./output/entry.png`` next to this script."""
    return HERE / "output" / ENTRY_NAME


def write_entry(image, destination):
    """Write the image to *destination*, falling back to the local
    output directory on any OS error; return the path actually used."""
    try:
        return image.copy_to(destination)
    except OSError:
        return image.copy_to(fallback_destination())


def verify_copy(image, written_path):
    """Confirm the written file is byte-identical to the bundled
    image by comparing SHA-256 digests."""
    written = BundledImage(written_path)
    if written.sha256() != image.sha256():
        raise SystemExit("copy is not byte-identical to entry.png")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not SOURCE.is_file():
        raise SystemExit(
            "bundled artwork not found: %s is missing; the entry "
            "image must sit next to main.py" % SOURCE
        )
    image = BundledImage(SOURCE)
    size = image.validate()
    if size != EXPECTED_SIZE:
        raise SystemExit(
            "entry.png is %d bytes, expected %d bytes"
            % (size, EXPECTED_SIZE)
        )
    if image.sha256() != EXPECTED_SHA256:
        raise SystemExit(
            "entry.png hash mismatch: bundled artwork is not the "
            "expected tiny robot coffee buddy image"
        )
    if "--verify" in args:
        # Verification-only mode: confirm the bundled artwork and
        # report its digest without writing any output file.
        print(
            "verified %s (%d bytes, sha256 %s)"
            % (SOURCE, size, EXPECTED_SHA256)
        )
        return 0
    destination = resolve_destination()
    written_path = write_entry(image, destination)
    verify_copy(image, written_path)
    print(
        "wrote %s (%d bytes, sha256 %s)"
        % (written_path, size, EXPECTED_SHA256)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
