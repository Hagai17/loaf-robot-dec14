"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the finished picture (loaf.png, drawn by generate_art.py) to
/output/entry.png for the make.fun judge. The copy is atomic (temp file
+ rename) and the asset is sanity-checked against the gate first:
a real PNG signature and at most 1 MiB.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = "/output/entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def find_asset() -> str:
    for cand in (os.path.join(HERE, "loaf.png"), os.path.join(os.getcwd(), "loaf.png")):
        if os.path.isfile(cand):
            return cand
    raise FileNotFoundError("loaf.png not found next to main.py or in cwd")


def main() -> None:
    with open(find_asset(), "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("loaf.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"loaf.png is {len(data)} bytes, over the 1 MiB gate")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    tmp = DEST + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, DEST)
    print(f"wrote {DEST} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
