import io
import os
import random
import string

from PIL import Image, ImageDraw, ImageFilter, ImageFont

_FONTES_DIR = os.path.join(os.path.dirname(__file__), "..", "fontes")
_FONTES = [
    os.path.join(_FONTES_DIR, "Arial-BD.ttf"),
    os.path.join(_FONTES_DIR, "BebasNeue-Regular.ttf"),
    os.path.join(_FONTES_DIR, "modern M.ttf"),
]


def gerar_texto() -> str:
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choices(chars, k=6))


def gerar_captcha(texto: str) -> bytes:
    largura, altura = 290, 90
    img  = Image.new("RGB", (largura, altura), color=(28, 28, 28))
    draw = ImageDraw.Draw(img)

    for _ in range(700):
        x = random.randint(0, largura)
        y = random.randint(0, altura)
        draw.point((x, y), fill=(random.randint(55, 110), random.randint(55, 110), random.randint(55, 110)))

    for _ in range(6):
        x1 = random.randint(0, largura)
        y1 = random.randint(0, altura)
        x2 = random.randint(0, largura)
        y2 = random.randint(0, altura)
        draw.line(
            [(x1, y1), (x2, y2)],
            fill=(random.randint(70, 140), random.randint(70, 140), random.randint(70, 140)),
            width=1,
        )

    fontes_disponiveis = [f for f in _FONTES if os.path.exists(f)]
    x_offset = 12

    for char in texto:
        fonte_path = random.choice(fontes_disponiveis) if fontes_disponiveis else None
        try:
            fonte = ImageFont.truetype(fonte_path, size=random.randint(42, 54)) if fonte_path else ImageFont.load_default()
        except Exception:
            fonte = ImageFont.load_default()

        cor = (random.randint(180, 255), random.randint(180, 255), random.randint(180, 255))
        y_offset = random.randint(4, 22)
        draw.text((x_offset, y_offset), char, font=fonte, fill=cor)
        x_offset += random.randint(36, 46)

    img = img.filter(ImageFilter.SMOOTH)

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf.read()
