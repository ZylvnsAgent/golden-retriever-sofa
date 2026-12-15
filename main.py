#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Entry image: a golden retriever sitting proudly in the middle of an
exploded sofa cushion, white fluff everywhere, wearing the unshakeable
calm of a dog who is certain nothing happened, captioned
"I have no idea how this happened."

The 1024x1024 PNG is pre-rendered and stored in this repository as
entry.png. This program copies it, byte for byte, to the output path
the grader reads.

Standard library only: the grade environment is not guaranteed to have
Pillow (or any third-party package), and the previous Pillow-drawing
version crashed there with exit code 1. Deterministic, no network.
"""
import os


def output_path():
    """Resolve where the grader expects entry.png.

    MAKEFUN_OUTPUT_DIR is the grader's output directory (proven by the
    FIRST NOTE entry); OUTPUT_DIR / OUTPUT_PATH are accepted too, and
    the default is /output/entry.png.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.png")
    out_path = os.environ.get("OUTPUT_PATH")
    if out_path:
        if os.path.isdir(out_path) or not out_path.lower().endswith(".png"):
            return os.path.join(out_path, "entry.png")
        return out_path
    return "/output/entry.png"


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_root, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert len(data) <= 1024 * 1024, len(data)

    out = output_path()
    out_dir = os.path.dirname(out)
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            # The grader normally creates the output directory itself;
            # if we cannot create it, still try writing the file.
            pass
    with open(out, "wb") as fh:
        fh.write(data)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
