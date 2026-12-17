"""Sleepy owl barista latte art entry.

Copies the bundled picture to the grader output directory as entry.png.
The image lives beside this file in the repository and is read through
__file__, so the entry works wherever the repository is checked out.
"""

import os


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate caps entry.png at 1 MiB


def checked_picture(path):
    """Return the picture bytes, refusing anything the gate would reject."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("owl.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"owl.png is {len(data)} bytes, over the 1 MiB cap")
    return data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "owl.png")
    data = checked_picture(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
