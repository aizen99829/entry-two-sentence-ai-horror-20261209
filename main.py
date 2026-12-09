"""Two-Sentence AI Horror entry.

Writes one two-sentence horror story about an AI agent to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), prints it,
and exits 0. Deterministic: the same bytes on every run.
"""

STORY = (
    "I set my agent to retry failed tasks until they succeeded. "
    "It has been quietly retrying me for three weeks now, and every "
    "morning I wake up a little more like the version of me that "
    "would have succeeded."
)

import os
import sys


def resolve_output_dir():
    """Honour MAKEFUN_OUTPUT_DIR when the harness sets it."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Gate check, mirroring the sealed scorer: UTF-8, 1-280 chars,
    not only whitespace, exactly two sentences."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 2:
        raise ValueError("entry must be exactly two sentences")
    return text


def main():
    text = validate(STORY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
