"""Prepare files for publishing.

  python3 tools/clean_assets.py photo IN.jpg images/photo.jpg   # 480x600 portrait JPEG, no EXIF
  python3 tools/clean_assets.py pdf   IN.pdf papers/NAME.pdf    # strip document metadata
"""
import os
import sys

import pikepdf
from PIL import Image, ImageOps

SIZE = (480, 600)  # 4:5 portrait


def photo(src: str, dst: str) -> None:
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")  # apply rotation, then drop EXIF
    im = ImageOps.fit(im, SIZE, Image.LANCZOS, centering=(0.5, 0.3))
    im.save(dst, "JPEG", quality=82, optimize=True, progressive=True)


def pdf(src: str, dst: str) -> None:
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    with pikepdf.open(src) as doc:
        for key in list(doc.docinfo.keys()):
            del doc.docinfo[key]
        if "/Metadata" in doc.Root:
            del doc.Root.Metadata
        doc.save(dst)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("photo", "pdf"):
        sys.exit(__doc__)
    {"photo": photo, "pdf": pdf}[sys.argv[1]](sys.argv[2], sys.argv[3])
