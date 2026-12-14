"""Generate the social preview image (docs/social.png, 1280x640).

Run from the repo root:  python scripts/make_social_image.py
Needs Pillow:  pip install pillow
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1280, 640
BG = (15, 17, 21)
CARD = (23, 26, 33)
LINE = (39, 44, 54)
FG = (232, 235, 242)
MUTED = (152, 161, 179)
ACCENT = (122, 162, 255)

FONT_DIRS = [
    "C:/Windows/Fonts",
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/System/Library/Fonts/Supplemental",
    "/Library/Fonts",
]
BOLD = ["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "Arial Bold.ttf"]
REGULAR = ["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf"]
MONO = ["consola.ttf", "cour.ttf", "DejaVuSansMono.ttf", "LiberationMono-Regular.ttf", "Courier New.ttf"]


def load_font(names, size):
    for folder in FONT_DIRS:
        for name in names:
            path = Path(folder) / name
            if path.exists():
                return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size)


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    draw.rectangle([0, 0, 12, HEIGHT], fill=ACCENT)

    title = load_font(BOLD, 88)
    sub = load_font(REGULAR, 40)
    mono = load_font(MONO, 34)
    pill = load_font(REGULAR, 28)
    small = load_font(REGULAR, 30)

    draw.text((84, 110), "Portfolio MCP Server", font=title, fill=FG)
    draw.text((84, 230), "Ask an AI about my work.", font=sub, fill=MUTED)
    draw.text((84, 284), "It answers from real data, not a PDF.", font=sub, fill=MUTED)

    command = "$ pip install portfolio-mcp-server"
    box_width = int(draw.textlength(command, font=mono)) + 56
    draw.rounded_rectangle([84, 372, 84 + box_width, 372 + 74], radius=14, fill=CARD, outline=LINE, width=2)
    draw.text((112, 392), command, font=mono, fill=ACCENT)

    x = 84
    for label in ["Python", "FastMCP", "PyPI", "MCP registry"]:
        width = int(draw.textlength(label, font=pill)) + 40
        draw.rounded_rectangle([x, 486, x + width, 486 + 50], radius=25, outline=LINE, width=2, fill=CARD)
        draw.text((x + 20, 495), label, font=pill, fill=FG)
        x += width + 14

    draw.text((84, 562), "Ayush Singh Tomar", font=small, fill=FG)
    url = "ayush-s-tomar.github.io/portfolio-mcp-server"
    draw.text((WIDTH - 84 - draw.textlength(url, font=small), 562), url, font=small, fill=ACCENT)

    out = Path(__file__).resolve().parents[1] / "docs" / "social.png"
    out.parent.mkdir(exist_ok=True)
    image.save(out, optimize=True)
    print(f"wrote {out} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()