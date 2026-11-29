"""Make 3:4 store images for digital releases.
Usage: python3 -I product_art.py COVER OUT_PREFIX "TITLE" "KIND"   e.g. "IDFK" "Digital single"
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1200, 1600
BG = (8, 8, 11)
ACID = (198, 255, 0)
DISPLAY = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MONO = "/usr/share/fonts/truetype/google-fonts/ofl/anonymouspro/AnonymousPro-Bold.ttf"


def shadowed(canvas, art, x, y, blur=40, offset=24, alpha=170):
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((x, y + offset, x + art.width, y + art.height + offset), fill=(0, 0, 0, alpha))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    canvas.paste(art, (x, y))


def spaced(draw, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def width_spaced(draw, text, font, tracking):
    return sum(draw.textlength(c, font=font) + tracking for c in text) - tracking


def main(cover_path, out_prefix, title, kind):
    cover = Image.open(cover_path).convert("RGB")

    # 1) main: dark, green glow, cover, title + format line
    c = Image.new("RGBA", (W, H), BG + (255,))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((100, 80, 1100, 1080), fill=95)
    c.paste(Image.new("RGBA", (W, H), ACID + (255,)), (0, 0), glow.filter(ImageFilter.GaussianBlur(150)))
    art = cover.resize((960, 960), Image.LANCZOS)
    shadowed(c, art, 120, 110)
    d = ImageDraw.Draw(c)
    f_title = ImageFont.truetype(DISPLAY, 120)
    while d.textlength(title.upper(), font=f_title) > 960:
        f_title = ImageFont.truetype(DISPLAY, f_title.size - 6)
    d.text((120, 1135), title.upper(), font=f_title, fill=(242, 242, 245))
    f_mono = ImageFont.truetype(MONO, 34)
    d.line((120, 1338, 170, 1338), fill=ACID, width=4)
    spaced(d, (190, 1318), f"ONE THING · {kind.upper()}", f_mono, ACID, 4)
    spaced(d, (120, 1390), "WAV + MP3 · INSTANT DOWNLOAD", ImageFont.truetype(MONO, 30), (154, 154, 168), 4)
    c.convert("RGB").save(f"{out_prefix}-1-main.jpg", quality=90)

    # 2) clean: blurred cover fills the frame, sharp cover centered
    bgc = cover.resize((H, H), Image.LANCZOS).crop(((H - W) // 2, 0, (H - W) // 2 + W, H))
    bgc = bgc.filter(ImageFilter.GaussianBlur(45))
    c2 = Image.blend(bgc, Image.new("RGB", (W, H), BG), 0.45).convert("RGBA")
    art2 = cover.resize((1000, 1000), Image.LANCZOS)
    shadowed(c2, art2, 100, 300, blur=50, offset=30, alpha=200)
    c2.convert("RGB").save(f"{out_prefix}-2-cover.jpg", quality=90)


if __name__ == "__main__":
    main(*sys.argv[1:5])
