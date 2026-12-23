#!/usr/bin/env python3
"""Generate TWRP-lettered splash slices replacing the YARP ones.

Usage: gen_twrp_splash.py <splash_src_dir> <out_dir>

Reads yarp_y.png / yarp_a.png slice sizes from the source dir, renders
bold T and W letters (DejaVu Sans Bold, white on black, grayscale PNG)
at the same slice sizes/rotations, renders a curved "Team Win" bottom
arc matching yarp_bottom.png geometry, and stitches a full preview.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fit_font(draw, text, max_w, max_h):
    best = None
    for size in range(40, 601):
        font = ImageFont.truetype(FONT, size)
        bbox = draw.textbbox((0, 0), text, font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        if w <= max_w and h <= max_h:
            best = (font, bbox)
        elif best is not None and w > max_w:
            break
    return best


def render_letter(text, canvas_size, target_w, target_h, rotate_deg, out_path):
    W, H = canvas_size
    scratch = Image.new("L", (W * 3, H * 3), 0)
    d = ImageDraw.Draw(scratch)
    font, bbox = fit_font(d, text, target_w, target_h)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tile = Image.new("L", (tw + 40, th + 40), 0)
    td = ImageDraw.Draw(tile)
    td.text((20 - bbox[0], 20 - bbox[1]), text, font=font, fill=255)
    if rotate_deg:
        tile = tile.rotate(rotate_deg, expand=True, fillcolor=0)
    canvas = Image.new("L", (W, H), 0)
    canvas.paste(tile, ((W - tile.width) // 2, (H - tile.height) // 2))
    canvas.save(out_path)
    print(f"{out_path.name}: {text} font={font.size} rotate={rotate_deg}")


def bezier_point(p0, p1, p2, t):
    x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
    y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
    return x, y


def render_arc_text(text, canvas_size, p0, p1, p2, font_size, gray, out_path):
    W, H = canvas_size
    img = Image.new("L", (W, H), 0)
    font = ImageFont.truetype(FONT, font_size)
    widths = []
    for ch in text:
        bbox = ImageDraw.Draw(img).textbbox((0, 0), ch, font=font)
        widths.append(bbox[2] - bbox[0])
    total = sum(widths) + (len(text) - 1) * (font_size * 0.18)
    # advance along the curve by arc length (approximate with many samples)
    samples = [bezier_point(p0, p1, p2, i / 400) for i in range(401)]
    seglen = [0]
    for i in range(1, len(samples)):
        dx = samples[i][0] - samples[i - 1][0]
        dy = samples[i][1] - samples[i - 1][1]
        seglen.append(seglen[-1] + (dx * dx + dy * dy) ** 0.5)
    curve_len = seglen[-1]
    start = max(0.0, (curve_len - total) / 2)

    def at(dist):
        # binary search sample index by accumulated length
        lo, hi = 0, len(seglen) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if seglen[mid] < dist:
                lo = mid + 1
            else:
                hi = mid
        i = max(1, lo)
        frac = 0 if seglen[i] == seglen[i - 1] else (dist - seglen[i - 1]) / (seglen[i] - seglen[i - 1])
        x = samples[i - 1][0] + (samples[i][0] - samples[i - 1][0]) * frac
        y = samples[i - 1][1] + (samples[i][1] - samples[i - 1][1]) * frac
        ang = -__import__("math").degrees(
            __import__("math").atan2(samples[i][1] - samples[i - 1][1], samples[i][0] - samples[i - 1][0]))
        return x, y, ang

    dist = start
    for ch, w in zip(text, widths):
        if ch != " ":
            cx, cy, ang = at(dist + w / 2)
            bbox = ImageDraw.Draw(img).textbbox((0, 0), ch, font=font)
            tile = Image.new("L", (bbox[2] - bbox[0] + 8, bbox[3] - bbox[1] + 8), 0)
            ImageDraw.Draw(tile).text((4 - bbox[0], 4 - bbox[1]), ch, font=font, fill=gray)
            tile = tile.rotate(ang, expand=True, fillcolor=0)
            img.paste(tile, (round(cx - tile.width / 2), round(cy - tile.height / 2)))
        dist += w + font_size * 0.18
    img.save(out_path)
    print(f"{out_path.name}: arc text {text!r} size={font_size}")


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)

    y_size = Image.open(src / "yarp_y.png").size      # 336x350
    a_size = Image.open(src / "yarp_a.png").size      # 260x246
    b_size = Image.open(src / "yarp_bottom.png").size  # 460x304

    render_letter("T", y_size, int(y_size[0] * 0.94), int(y_size[1] * 0.92), 8, out / "twrp_t.png")
    # W is much wider than A, so give it a larger slice than yarp_a.png had
    # and centre it on the same design point (layout override below).
    render_letter("W", (340, 300), 325, 285, -7, out / "twrp_w.png")

    # Bottom arc: "Yet another" curve in the original slice (460x304).
    # Quadratic bezier approximating the original text path.
    render_arc_text(
        "Team Win", b_size,
        p0=(46, 78), p1=(58, 298), p2=(428, 232),
        font_size=64, gray=185, out_path=out / "twrp_bottom.png",
    )

    # Credit caption where "Based on TWRP" used to be (straight text).
    caption = "Build for darwin by HieuDuongIT"
    cap_img = Image.new("L", (760, 80), 0)
    cap_draw = ImageDraw.Draw(cap_img)
    font, bbox = fit_font(cap_draw, caption, 740, 64)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    cap_draw.text(((760 - tw) // 2 - bbox[0], (80 - th) // 2 - bbox[1]),
                  caption, font=font, fill=185)
    cap_img.save(out / "twrp_caption.png")
    print(f"twrp_caption.png: {caption!r} font={font.size}")

    # Stitch preview at design size using layout.txt positions.
    layout = {}
    for line in (src / "layout.txt").read_text().splitlines():
        parts = line.split("#")[0].split()
        if len(parts) == 3:
            layout[parts[0]] = (int(parts[1]), int(parts[2]))
    # The W slice is larger than the A slice it replaces; keep its centre
    # at the A position's centre (350+130, 428+123) = (480, 551).
    layout["a"] = (480 - 340 // 2, 551 - 300 // 2)
    canvas = Image.new("L", (1187, 1031), 0)
    mapping = {
        "top": src / "yarp_top.png",
        "bottom": out / "twrp_bottom.png",
        "y": out / "twrp_t.png",
        "a": out / "twrp_w.png",
        "r": src / "yarp_r.png",
        "p": src / "yarp_p.png",
        "arrow": src / "yarp_arrow.png",
        "based": out / "twrp_caption.png",
    }
    # Caption slice is wider than the original "based" slice; centre it
    # on the design canvas (x=593).
    layout["based"] = (593 - 760 // 2, 888)
    for name, path in mapping.items():
        part = Image.open(path).convert("L")
        canvas.paste(part, layout[name], None)
    canvas.save(out / "preview.png")
    print("preview.png stitched")


if __name__ == "__main__":
    main()
