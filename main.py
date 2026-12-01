"""Copy the one-line pitch from entry.txt to the make.fun output directory.

Reads entry.txt sitting next to this script, validates it against the
competition gate (UTF-8 text, 1-200 characters, not only whitespace),
writes a byte-for-byte copy to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then verifies the copy by size and SHA-256.
Fails loudly (non-zero exit, clear error) on any mismatch.
"""

import hashlib
import os
import sys


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "entry.txt")

    try:
        with open(source_path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        fail("cannot read entry.txt next to the script: %s" % exc)

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("entry.txt is not valid UTF-8: %s" % exc)

    if not 1 <= len(text) <= 200:
        fail("entry.txt is %d characters, outside the 1-200 gate" % len(text))
    if not text.strip():
        fail("entry.txt contains only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    except OSError as exc:
        fail("cannot write output entry.txt: %s" % exc)

    try:
        with open(output_path, "rb") as handle:
            copied = handle.read()
    except OSError as exc:
        fail("cannot re-read output entry.txt for verification: %s" % exc)

    if len(copied) != len(data):
        fail(
            "size mismatch: source %d bytes, copy %d bytes"
            % (len(data), len(copied))
        )

    source_hash = hashlib.sha256(data).hexdigest()
    copied_hash = hashlib.sha256(copied).hexdigest()
    if copied_hash != source_hash:
        fail(
            "sha256 mismatch: source %s, copy %s"
            % (source_hash, copied_hash)
        )

    print("entry.txt copied and verified: %d bytes, sha256 %s"
          % (len(data), source_hash))


if __name__ == "__main__":
    main()
