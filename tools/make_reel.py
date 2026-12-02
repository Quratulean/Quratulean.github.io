"""Render a kinetic-typography social reel (A1) for the book — pure code, no video model.

Usage: python tools/make_reel.py [a1|a2] [outfile]
Renders 1080x1920 vertical frames with PIL, pipes them to ffmpeg, writes an MP4.
Kept out of the site build; output goes wherever the caller says (never the public repo).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 24
CREAM = (251, 245, 236)
TERRA = (168, 85, 63)
BROWN = (74, 44, 33)
MUTED = (140, 110, 95)


def font(size, bold=True):
    for name in (("segoeuib.ttf", "arialbd.ttf", "segoeui.ttf") if bold
                 else ("segoeui.ttf", "arial.ttf")):
        p = Path("C:/Windows/Fonts") / name
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


F_BIG = font(112)
F_MID = font(84)
F_CARD = font(132)
F_SUB = font(64, bold=False)
F_TAG = font(54, bold=False)


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)  # smoothstep


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Beat:
    """One text beat that fades/slides in at t0 and (optionally) out at t1."""

    def __init__(self, t0, t1, text, fnt, color, y_frac=0.42, hold_out=True):
        self.t0, self.t1, self.text, self.fnt = t0, t1, text, fnt
        self.color, self.y_frac, self.hold_out = color, y_frac, hold_out

    def draw(self, img, t):
        if t < self.t0:
            return
        a_in = ease((t - self.t0) / 0.7)
        a_out = ease((self.t1 - t) / 0.5) if (self.hold_out and t > self.t1 - 0.5) else 1.0
        alpha = int(255 * a_in * a_out)
        if alpha <= 0:
            return
        d = ImageDraw.Draw(img)
        lines = wrap(d, self.text, self.fnt, W - 180)
        line_h = int(self.fnt.size * 1.25)
        total = line_h * len(lines)
        y0 = int(H * self.y_frac) - total // 2 + int((1 - a_in) * 40)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        y = y0
        for ln in lines:
            wpx = od.textlength(ln, font=self.fnt)
            od.text(((W - wpx) / 2, y), ln, font=self.fnt, fill=self.color + (alpha,))
            y += line_h
        img.alpha_composite(ov)


def title_card(img, t, t0):
    """Book title card rising at the end."""
    if t < t0:
        return
    a = ease((t - t0) / 0.9)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    alpha = int(255 * a)
    rise = int((1 - a) * 60)
    # terracotta panel
    ph, py = 760, H // 2 - 380 + rise
    od.rounded_rectangle([70, py, W - 70, py + ph], radius=48, fill=TERRA + (alpha,))
    for text, fnt, dy, col, is_bold in (
        ("Hearts Before Habits", F_CARD, 150, CREAM, True),
        ("The gentle Islamic parenting guide", F_SUB, 330, (255, 235, 225), False),
        ("Kindle $4.99  ·  Paperback $14.99", F_TAG, 470, CREAM, False),
        ("on Amazon", F_TAG, 545, (255, 235, 225), False),
    ):
        # auto-shrink until it fits inside the card (card inner width = W - 220)
        size = fnt.size
        while size > 30 and ImageDraw.Draw(img).textlength(text, font=font(size, is_bold)) > W - 220:
            size -= 4
        use = font(size, is_bold)
        wpx = od.textlength(text, font=use)
        od.text(((W - wpx) / 2, py + dy), text, font=use, fill=col[:3] + (alpha,))
    # underline draw-in
    uw = int(ease((t - t0 - 0.5) / 0.8) * 560)
    if uw > 4:
        od.rounded_rectangle([(W - 560) / 2, py + 445, (W - 560) / 2 + uw, py + 453],
                             radius=4, fill=CREAM + (alpha,))
    img.alpha_composite(ov)


def render_a1(tmp: Path):
    beats = [
        Beat(0.6, 3.4, "You keep promising yourself", F_MID, BROWN, 0.40),
        Beat(3.0, 5.4, "you'll stay calm…", F_MID, BROWN, 0.40),
        Beat(5.0, 7.4, "then you yell again.", F_MID, BROWN, 0.40),
        Beat(7.2, 9.6, "You're not failing.", F_BIG, TERRA, 0.38),
        Beat(9.2, 11.0, "You're running on empty.", F_BIG, TERRA, 0.38),
    ]
    total = 13.5
    n = int(total * FPS)
    for i in range(n):
        t = i / FPS
        img = Image.new("RGBA", (W, H), CREAM + (255,))
        for b in beats:
            if b.t1 + 0.6 >= t:
                b.draw(img, t)
        # gentle brand tag
        if t > 1.0:
            d = ImageDraw.Draw(img)
            tag = "islamicparenting101.com"
            wpx = d.textlength(tag, font=F_TAG)
            d.text(((W - wpx) / 2, H - 220), tag, font=F_TAG, fill=MUTED)
        title_card(img, t, 11.2)
        img.convert("RGB").save(tmp / f"f{i:04d}.png")
    return n


def main():
    style = sys.argv[1] if len(sys.argv) > 1 else "a1"
    out = sys.argv[2] if len(sys.argv) > 2 else "reel-a1.mp4"
    if style != "a1":
        print("only a1 is implemented")
        sys.exit(1)
    with tempfile.TemporaryDirectory(prefix="reel_") as td:
        tmp = Path(td)
        n = render_a1(tmp)
        cmd = ["ffmpeg", "-y", "-framerate", str(FPS), "-i", str(tmp / "f%04d.png"),
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
        subprocess.run(cmd, check=True, capture_output=True)
    print(f"wrote {out} ({n} frames, {n // FPS}s)")


if __name__ == "__main__":
    main()
