import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")

with open(src, "rb") as fh:
    header = fh.read(8)
if header != b"\x89PNG\r\n\x1a\n":
    raise SystemExit("entry.png is not a PNG")

targets = []
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    targets.append(os.path.join(out_dir, "entry.png"))
targets.append("/output/entry.png")
targets.append(os.path.join(os.getcwd(), "output", "entry.png"))

written = 0
for target in targets:
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copyfile(src, target)
        written += 1
    except OSError:
        pass

if written == 0:
    raise SystemExit("could not write entry.png anywhere")
