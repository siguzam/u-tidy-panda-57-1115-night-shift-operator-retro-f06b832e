import os
import shutil

TITLE = "Night Shift Operator Mission Patch"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    with open(src, "rb") as fh:
        head = fh.read(8)
    assert head[:4] == b"\x89PNG", "entry.png must be a PNG"
    size = os.path.getsize(src)
    assert size <= 1024 * 1024, size
    shutil.copyfile(src, dst)
    print("entry.png", size, "bytes")


if __name__ == "__main__":
    main()
