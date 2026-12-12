# Prepare the 20 dataset photos: grayscale, long side at most 512.
# Usage:  python prepare_dataset.py <folder with the original photos>
# Requires ImageMagick (the "magick" command).

import csv
import subprocess
import sys
from pathlib import Path

src_dir = Path(sys.argv[1])
out_dir = Path(__file__).parent / "photos"
out_dir.mkdir(exist_ok=True)

# (output name, type, original file name)
photos = [
    ("indoor-01.png", "indoor", "01.jpg"),
    ("indoor-02.png", "indoor", "03.jpg"),
    ("indoor-03.png", "indoor", "05.jpg"),
    ("indoor-04.png", "indoor", "06.jpg"),
    ("indoor-05.png", "indoor", "11.jpg"),
    ("indoor-06.png", "indoor", "13.jpg"),
    ("indoor-07.png", "indoor", "17.jpg"),
    ("indoor-08.png", "indoor", "19.jpg"),
    ("outdoor-01.png", "outdoor", "10.jpg"),
    ("outdoor-02.png", "outdoor", "12.jpg"),
    ("outdoor-03.png", "outdoor", "images.jpeg"),
    ("lowlight-01.png", "lowlight", "07.jpg"),
    ("lowlight-02.png", "lowlight", "14.jpg"),
    ("lowlight-03.png", "lowlight", "15.jpg"),
    ("text-01.png", "text", "٢٠٢٦١٢٠٨_٠١٢٧١٢.jpg"),
    ("text-02.png", "text", "٢٠٢٦١٢١٢_١٩٢٤٠٧.jpg"),
    ("text-03.png", "text", "٢٠٢٦١٢١٢_١٩٢٤٤٢.jpg"),
    ("text-04.png", "text", "٢٠٢٦١٢١٢_١٩٢٤٥٤.jpg"),
    ("text-05.png", "text", "٢٠٢٦١٢١٢_١٩٢٥١٠.jpg"),
    ("text-06.png", "text", "٢٠٢٦١٢١٢_١٩٢٥٢٠.jpg"),
]

rows = []
for name, typ, src_name in photos:
    src = src_dir / src_name
    dest = out_dir / name
    subprocess.run(
        ["magick", str(src), "-auto-orient", "-colorspace", "Gray",
         "-resize", "512x512>", "-strip", "-depth", "8", str(dest)],
        check=True,
    )
    if name == "text-01.png":  # the keyboard label comes out sideways
        tmp = out_dir / "tmp.png"
        subprocess.run(["magick", str(dest), "-rotate", "-90", str(tmp)], check=True)
        tmp.replace(dest)
    size = subprocess.run(
        ["magick", "identify", "-format", "%w,%h", str(dest)],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    w, h = size.split(",")
    rows.append([name, typ, src_name, w, h])
    print(name, w + "x" + h)

with open(Path(__file__).parent / "inventory.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file", "type", "source", "width", "height"])
    writer.writerows(rows)

print("done:", len(rows), "photos")
