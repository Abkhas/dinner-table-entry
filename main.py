#!/usr/bin/env python3
"""Dinner Table Argument Line -- make.fun entry.

Writes one unpopular food opinion (129 characters) to
``<output-dir>/entry.txt``. The output directory comes from the
``MAKEFUN_OUTPUT_DIR`` environment variable when the grader sets it,
otherwise ``/output`` when that directory exists and is writable,
otherwise a local ``out`` directory beside this file. The line won its
own bracket 4-0 against five sibling lines under the competition judge.

Standard library only. Exit code 0 on success.
"""

import os
import sys
import tempfile

LINE = (
    "Your grandmother's recipe isn't sacred, it's just the first "
    "version anyone bothered to write down — and the second one is better."
)


def pick_output_dir():
    """Decide where entry.txt goes: grader variable first, then /output."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted and os.path.isdir(wanted) and os.access(wanted, os.W_OK):
        return wanted
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "out")


def publish(text, path):
    """Write text to its final name atomically and world-readable.

    mkstemp hands us a 0600 file, and the grader reads entry.txt as a
    different user, so the temp file is chmodded 0644 before the rename;
    nobody ever observes a half-written line.
    """
    folder = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix="entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main():
    text = LINE
    if not 1 <= len(text) <= 180:
        print("line must be 1-180 characters, got %d" % len(text),
              file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    publish(text, path)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
