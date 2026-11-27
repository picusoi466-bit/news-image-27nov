"""News image entry: copies the 27 November 2026 news image to /output/entry.png."""

import os
import shutil

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
dest = os.path.join(out, "entry.png")
shutil.copyfile(src, dest)
# Sanity check: the output must be a real PNG.
with open(dest, "rb") as f:
    assert f.read(8) == b"\x89PNG\r\n\x1a\n", "entry.png is not a valid PNG"
