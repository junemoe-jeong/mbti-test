#!/usr/bin/env python3
"""images/og.jpg (1200x630) 생성 스크립트.

카카오톡·트위터 등에서 링크 미리보기로 쓰이는 이미지입니다.
    python3 tools/make_og.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "og.jpg"

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

INK = (44, 39, 35)
INK2 = (107, 98, 89)
ACCENT = (109, 90, 230)
ACCENT2 = (226, 138, 30)

TYPES = [
    ("ENFP", (224, 138, 30)),
    ("ISTJ", (49, 87, 126)),
    ("INFJ", (75, 78, 155)),
    ("ESFP", (224, 86, 122)),
]


def font(size):
    return ImageFont.truetype(FONT, size)


def text(d, xy, s, size, fill, stroke=0, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=fill)


def gradient():
    x = np.linspace(0, 1, W)[None, :]
    y = np.linspace(0, 1, H)[:, None]
    t = np.clip(x * 0.55 + y * 0.45, 0, 1)[..., None]
    c1 = np.array([255, 247, 240], dtype=float)
    c2 = np.array([233, 231, 255], dtype=float)
    arr = c1 + (c2 - c1) * t
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")


def blob(img, cx, cy, r, color, alpha):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    return Image.alpha_composite(img, layer)


def main():
    img = gradient()
    img = blob(img, 1090, 40, 300, (255, 214, 176), 90)
    img = blob(img, 60, 640, 260, (206, 200, 255), 110)
    img = blob(img, 760, 560, 220, (255, 232, 210), 80)

    d = ImageDraw.Draw(img)

    # 왼쪽 텍스트
    text(d, (86, 96), "MBTI", 118, ACCENT, stroke=2)
    text(d, (86, 242), "성격 유형 검사", 56, INK, stroke=1)
    text(d, (88, 336), "20문항 · 3분이면 끝", 30, INK2)
    text(d, (88, 384), "결과 카드 이미지로 저장하고 친구와 비교해요", 30, INK2)

    # 주소 알약
    pill = [88, 452, 88 + 546, 452 + 66]
    d.rounded_rectangle(pill, radius=33, fill=(255, 255, 255, 235),
                        outline=(236, 229, 220), width=2)
    text(d, (88 + 28, 452 + 33), "junemoe-jeong.github.io/mbti-test", 24, INK2, anchor="lm")

    # 오른쪽 유형 타일
    tw, th, gap = 176, 116, 16
    x0, y0 = 744, 190
    for i, (code, color) in enumerate(TYPES):
        cx = x0 + (i % 2) * (tw + gap)
        cy = y0 + (i // 2) * (th + gap)
        d.rounded_rectangle([cx, cy, cx + tw, cy + th], radius=26, fill=color)
        text(d, (cx + tw / 2, cy + th / 2), code, 40, (255, 255, 255), anchor="mm")

    img.convert("RGB").save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
    print("saved", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
