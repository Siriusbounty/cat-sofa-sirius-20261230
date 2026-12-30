"""The Cat Who Definitely Didn't Touch the Sofa — one-image entry.

Copies the bundled entry.png to the grader output directory.
Standard library only.
"""

import os
import shutil


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def check_image(path):
    """Fail loudly if the bundled picture is missing or oversized."""
    size = os.path.getsize(path)
    assert 0 < size <= 1048576, size
    with open(path, "rb") as handle:
        assert handle.read(8) == b"\x89PNG\r\n\x1a\n"
    return path


def main():
    source = check_image(source_image())
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
