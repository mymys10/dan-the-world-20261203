#!/usr/bin/env python3
"""Entry program for news-image-20261203 (make.fun, @nghia-le).

Thursday 3 December 2026 in one image. The picture itself ships in
this repository as entry.png; this program only places a byte-for-byte
copy of it where the grader asks for it. Standard library only, no
network, no writes anywhere inside this repository.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def entry_source():
    """Absolute path of the image shipped beside this program."""
    repo_root = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(repo_root, IMAGE_NAME)


def output_directory():
    """The grader's output directory, or the documented fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def run():
    source = entry_source()
    target_dir = output_directory()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, IMAGE_NAME)
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(run())
