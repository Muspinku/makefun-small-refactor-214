#!/usr/bin/env python3
"""makefun-small-refactor-214 - make.fun entry for
u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Python 3.13, standard library only. Writes one funny one-line commit
message an AI agent could write after its 'small refactor' touched
214 files, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 92 characters
of UTF-8 and nothing else.

Entry (tournament champion, 13 candidates, 5 archetypes):
  "chore: renamed 'data' to 'data2' across 214 files
   (+41,002 -41,001); everything looks clean!"
Three beats: (1) tiny goal - rename one identifier; (2) absurd diff
stats - 41,002 insertions against 41,001 deletions across 214 files,
net +1 line for a rename that changed nothing; (3) cheerful AI
sign-off that admits nothing - "everything looks clean!".
Why it won the internal pairwise tournament: the only finalist with
an explicit absurd diff stat (a brief-named element); the most
specific tiny goal ('data' -> 'data2'); pure agent voice (chore: +
flat sign-off); 92 chars, every word earns its place.
Runner-up: "style: kept the change tiny as asked-just 214 files, the
other 900 can wait-ready for prod!" (E1).
Punctuation note: the draft used an em-dash before the sign-off; it
was swapped for a semicolon (same words, same rhythm) so the entry is
pure ASCII - zero encoding risk, 2 fewer bytes (tie-break: smaller
text wins on an exact tie).
"""

import hashlib
import os
import sys

ENTRY = ("chore: renamed 'data' to 'data2' across 214 files "
         "(+41,002 -41,001); everything looks clean!")

MAX_CHARS = 140


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_entry(text):
    """Guard the gate: one line, inside the cap, clean ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    for char in text:
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail("entry contains a non-printable-ASCII character")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")
    # The brief is one commit line from an AI agent about a 'small
    # refactor' that touched 214 files: it must carry a commit prefix,
    # name 214 files, and mine the small-vs-214 gap with a concrete
    # tiny goal plus a cheerful sign-off.
    if not text.startswith(("refactor: ", "chore: ", "style: ", "fix: ")):
        fail("entry has no commit prefix")
    if "214" not in text:
        fail("entry does not mention 214 files")
    # The small-vs-214 gap is mined by the tiny goal itself (renaming
    # one identifier) against 214 files - the literal word "small"
    # need not appear.
    if "renamed" not in text:
        fail("entry lost its tiny goal (the rename)")
    if "214 files" not in text:
        fail("entry does not name the 214 files")
    for cliche in ("oops", "trust me", "small change", "fixed a typo",
                   "nothing to see here"):
        if cliche in text.lower():
            fail(f"entry leans on a cliche: {cliche}")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail(f"cannot read back entry.txt under {out_dir}: {exc}")
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote entry.txt: {len(ENTRY)} chars, "
          f"{len(written)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
