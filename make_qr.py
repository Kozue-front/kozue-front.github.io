"""QR コードをオフラインで作る(外部サービスは使わない)。

使い方: python make_qr.py
qr/ にアカウントごとの PNG と、このページ自体の PNG・SVG を書き出す。
"""
from pathlib import Path

import qrcode
import qrcode.image.svg

OUT = Path(__file__).parent / "qr"
OUT.mkdir(exist_ok=True)

PAGE_URL = "https://kozue-front.github.io/"

ACCOUNTS = {
    "linkedin": "https://www.linkedin.com/in/%E6%A2%A2%E7%B5%B5-%E5%B2%A9%E6%B0%B8-768232250/",
    "note": "https://note.com/kozue238",
    "x": "https://x.com/kozue23749",
}


def make(data: str, box: int = 12, border: int = 4) -> qrcode.QRCode:
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    return qr


for name, url in ACCOUNTS.items():
    make(url, box=10).make_image(fill_color="black", back_color="white").save(OUT / f"{name}.png")

# このページ自体の QR(スライドに貼る用)
page = make(PAGE_URL, box=24)
page.make_image(fill_color="black", back_color="white").save(OUT / "page.png")
page.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(OUT / "page.svg")

print("written:", sorted(p.name for p in OUT.iterdir()))
