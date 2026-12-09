#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — a make.fun entry.

The program writes a single sentence to the grader's output file: the
one best real-world upgrade that turns a packet of instant noodles into
a restaurant-grade bowl. Only the Python standard library is used, and
the sentence never changes between runs.
"""

import os
import sys
from pathlib import Path

SENTENCE = "Brown the butter until nutty, toss the drained noodles in it with the seasoning and a snowfall of parmesan, and the packet becomes cacio e pepe ramen."
CAP = 180


def abort(detail):
    sys.exit("sentence rejected: " + detail)


def sentence():
    text = SENTENCE.strip()
    if text == "":
        abort("the sentence is empty")
    if "\n" in text or "\r" in text:
        abort("the sentence must fit on one line")
    if not text.endswith("."):
        abort("the entry must be exactly one sentence")
    if len(text) > CAP:
        abort("the sentence is %d chars, over the %d limit" % (len(text), CAP))
    return text


def emit():
    text = sentence()
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    outfile = directory / "entry.txt"
    outfile.write_text(text, encoding="utf-8")
    if outfile.read_text(encoding="utf-8") != text:
        abort("the file on disk does not match the sentence")
    print("wrote %s (%d chars)" % (outfile, len(text)))


if __name__ == "__main__":
    emit()
