from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUT_DIR = Path("assets/standard_signs")
SIZE = 240
SCALE = 3
CANVAS = SIZE * SCALE


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size * SCALE)
    return ImageFont.load_default()


def canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGBA", (CANVAS, CANVAS), (255, 255, 255, 0))
    return image, ImageDraw.Draw(image)


def save(image: Image.Image, class_id: int) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    image = image.resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    image.save(OUT_DIR / f"{class_id:05d}.png")


def text_center(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, fill: str, size: int, bold: bool = True) -> None:
    fnt = font(size, bold)
    box = draw.textbbox((0, 0), text, font=fnt)
    x = xy[0] * SCALE - (box[2] - box[0]) / 2
    y = xy[1] * SCALE - (box[3] - box[1]) / 2
    draw.text((x, y), text, font=fnt, fill=fill)


def sc(value: int | float) -> int:
    return int(round(value * SCALE))


def pts(points: list[tuple[int | float, int | float]]) -> list[tuple[int, int]]:
    return [(sc(x), sc(y)) for x, y in points]


def circle_sign(class_id: int, inner: str = "", slash: bool = False, end_lines: bool = False) -> None:
    image, draw = canvas()
    margin = 22 * SCALE
    bbox = [margin, margin, CANVAS - margin, CANVAS - margin]
    draw.ellipse(bbox, fill="white", outline="#d62828", width=18 * SCALE)
    if inner:
        text_center(draw, (120, 116), inner, "#111111", 50 if len(inner) <= 3 else 38)
    if slash:
        draw.line((58 * SCALE, 58 * SCALE, 182 * SCALE, 182 * SCALE), fill="#d62828", width=18 * SCALE)
    if end_lines:
        for offset in (-32, 0, 32):
            draw.line(
                ((70 + offset) * SCALE, 180 * SCALE, (145 + offset) * SCALE, 55 * SCALE),
                fill="#555555",
                width=7 * SCALE,
            )
    save(image, class_id)


def circle_frame() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image, draw = canvas()
    margin = 22 * SCALE
    bbox = [margin, margin, CANVAS - margin, CANVAS - margin]
    draw.ellipse(bbox, fill="white", outline="#d62828", width=18 * SCALE)
    return image, draw


def add_slash(draw: ImageDraw.ImageDraw, color: str = "#d62828") -> None:
    draw.line((58 * SCALE, 58 * SCALE, 182 * SCALE, 182 * SCALE), fill=color, width=18 * SCALE)


def add_end_lines(draw: ImageDraw.ImageDraw) -> None:
    for offset in (-36, -10, 16, 42):
        draw.line(
            ((54 + offset) * SCALE, 190 * SCALE, (130 + offset) * SCALE, 48 * SCALE),
            fill="#555555",
            width=7 * SCALE,
        )


def draw_car(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: float = 1.0, fill: str = "#111111") -> None:
    w, h = 86 * scale, 38 * scale
    x0, y0 = cx - w / 2, cy - h / 2
    draw.rounded_rectangle([sc(x0), sc(y0 + 10 * scale), sc(x0 + w), sc(y0 + h)], radius=sc(8 * scale), fill=fill)
    draw.polygon(
        pts([
            (x0 + 18 * scale, y0 + 12 * scale),
            (x0 + 32 * scale, y0),
            (x0 + 58 * scale, y0),
            (x0 + 72 * scale, y0 + 12 * scale),
        ]),
        fill=fill,
    )
    for wx in (x0 + 22 * scale, x0 + 64 * scale):
        draw.ellipse([sc(wx - 7 * scale), sc(y0 + h - 5 * scale), sc(wx + 7 * scale), sc(y0 + h + 9 * scale)], fill="white")


def draw_truck(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: float = 1.0, fill: str = "#111111") -> None:
    x0, y0 = cx - 52 * scale, cy - 24 * scale
    draw.rectangle([sc(x0), sc(y0), sc(x0 + 64 * scale), sc(y0 + 36 * scale)], fill=fill)
    draw.rectangle([sc(x0 + 64 * scale), sc(y0 + 10 * scale), sc(x0 + 104 * scale), sc(y0 + 36 * scale)], fill=fill)
    draw.polygon(
        pts([(x0 + 74 * scale, y0 + 10 * scale), (x0 + 92 * scale, y0 + 10 * scale), (x0 + 104 * scale, y0 + 24 * scale), (x0 + 74 * scale, y0 + 24 * scale)]),
        fill="white",
    )
    for wx in (x0 + 20 * scale, x0 + 78 * scale):
        draw.ellipse([sc(wx - 8 * scale), sc(y0 + 29 * scale), sc(wx + 8 * scale), sc(y0 + 45 * scale)], fill="white")


def draw_person(draw: ImageDraw.ImageDraw, cx: int, cy: int, scale: float = 1.0, fill: str = "#111111") -> None:
    draw.ellipse([sc(cx - 11 * scale), sc(cy - 52 * scale), sc(cx + 11 * scale), sc(cy - 30 * scale)], fill=fill)
    draw.line((sc(cx), sc(cy - 28 * scale), sc(cx - 6 * scale), sc(cy + 12 * scale)), fill=fill, width=sc(12 * scale))
    draw.line((sc(cx - 2 * scale), sc(cy - 16 * scale), sc(cx - 30 * scale), sc(cy + 4 * scale)), fill=fill, width=sc(9 * scale))
    draw.line((sc(cx - 2 * scale), sc(cy - 10 * scale), sc(cx + 28 * scale), sc(cy + 10 * scale)), fill=fill, width=sc(9 * scale))
    draw.line((sc(cx - 6 * scale), sc(cy + 10 * scale), sc(cx - 34 * scale), sc(cy + 48 * scale)), fill=fill, width=sc(11 * scale))
    draw.line((sc(cx - 4 * scale), sc(cy + 10 * scale), sc(cx + 28 * scale), sc(cy + 48 * scale)), fill=fill, width=sc(11 * scale))


def no_passing_sign(class_id: int, truck: bool = False, end: bool = False) -> None:
    image, draw = circle_frame()
    draw_car(draw, 92, 122, 0.78, "#d62828")
    if truck:
        draw_truck(draw, 144, 122, 0.68, "#111111")
    else:
        draw_car(draw, 148, 122, 0.78, "#111111")
    if end:
        add_end_lines(draw)
    save(image, class_id)


def no_vehicle_sign(class_id: int, truck: bool = False) -> None:
    image, draw = circle_frame()
    if truck:
        draw_truck(draw, 120, 120, 0.9, "#111111")
    else:
        draw_car(draw, 120, 108, 0.9, "#111111")
        draw.ellipse([sc(82), sc(142), sc(116), sc(176)], outline="#111111", width=sc(7))
        draw.ellipse([sc(126), sc(142), sc(160), sc(176)], outline="#111111", width=sc(7))
        draw.line((sc(100), sc(142), sc(126), sc(166)), fill="#111111", width=sc(6))
        draw.line((sc(112), sc(166), sc(138), sc(142)), fill="#111111", width=sc(6))
    add_slash(draw)
    save(image, class_id)


def triangle_warning(class_id: int, symbol: str) -> None:
    image, draw = canvas()
    points = [(120 * SCALE, 24 * SCALE), (218 * SCALE, 204 * SCALE), (22 * SCALE, 204 * SCALE)]
    draw.polygon(points, fill="white", outline="#d62828")
    draw.line(points + [points[0]], fill="#d62828", width=16 * SCALE, joint="curve")
    text_center(draw, (120, 132), symbol, "#111111", 56)
    save(image, class_id)


def warning_frame() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image, draw = canvas()
    points = [(120 * SCALE, 24 * SCALE), (218 * SCALE, 204 * SCALE), (22 * SCALE, 204 * SCALE)]
    draw.polygon(points, fill="white", outline="#d62828")
    draw.line(points + [points[0]], fill="#d62828", width=16 * SCALE, joint="curve")
    return image, draw


def road_narrows_right(class_id: int) -> None:
    image, draw = warning_frame()
    draw.line((sc(86), sc(178), sc(86), sc(82)), fill="#111111", width=sc(12))
    draw.line((sc(154), sc(178), sc(132), sc(86)), fill="#111111", width=sc(12))
    draw.polygon(pts([(78, 86), (86, 62), (94, 86)]), fill="#111111")
    draw.polygon(pts([(124, 90), (130, 64), (140, 86)]), fill="#111111")
    save(image, class_id)


def traffic_signal_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw.rounded_rectangle([sc(91), sc(72), sc(149), sc(172)], radius=sc(10), fill="#111111")
    for cy, color in [(92, "#d62828"), (122, "#f6c945"), (152, "#2f9e44")]:
        draw.ellipse([sc(105), sc(cy - 11), sc(135), sc(cy + 11)], fill=color)
    save(image, class_id)


def pedestrian_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw_person(draw, 124, 124, 1.0)
    save(image, class_id)


def children_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw_person(draw, 104, 132, 0.78)
    draw_person(draw, 138, 126, 0.68)
    draw.line((sc(106), sc(112), sc(132), sc(112)), fill="#111111", width=sc(7))
    save(image, class_id)


def bicycle_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw.ellipse([sc(62), sc(136), sc(104), sc(178)], outline="#111111", width=sc(7))
    draw.ellipse([sc(136), sc(136), sc(178), sc(178)], outline="#111111", width=sc(7))
    draw.line((sc(84), sc(158), sc(116), sc(116), sc(144), sc(158), sc(104), sc(158), sc(116), sc(116)), fill="#111111", width=sc(6))
    draw.line((sc(116), sc(116), sc(128), sc(96)), fill="#111111", width=sc(6))
    draw.line((sc(128), sc(96), sc(146), sc(96)), fill="#111111", width=sc(6))
    draw.ellipse([sc(112), sc(60), sc(136), sc(84)], fill="#111111")
    draw.line((sc(124), sc(84), sc(116), sc(118)), fill="#111111", width=sc(9))
    draw.line((sc(120), sc(104), sc(148), sc(128)), fill="#111111", width=sc(8))
    save(image, class_id)


def snow_sign(class_id: int) -> None:
    image, draw = warning_frame()
    cx, cy = 120, 126
    for angle_points in [
        [(cx, cy - 54), (cx, cy + 54)],
        [(cx - 46, cy - 28), (cx + 46, cy + 28)],
        [(cx - 46, cy + 28), (cx + 46, cy - 28)],
    ]:
        draw.line((sc(angle_points[0][0]), sc(angle_points[0][1]), sc(angle_points[1][0]), sc(angle_points[1][1])), fill="#111111", width=sc(8))
    for x, y in [(120, 72), (120, 180), (74, 98), (166, 154), (74, 154), (166, 98)]:
        draw.ellipse([sc(x - 6), sc(y - 6), sc(x + 6), sc(y + 6)], fill="#111111")
    save(image, class_id)


def animal_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw.ellipse([sc(74), sc(120), sc(138), sc(150)], fill="#111111")
    draw.polygon(pts([(130, 122), (144, 100), (154, 110), (146, 130)]), fill="#111111")
    draw.ellipse([sc(138), sc(92), sc(158), sc(112)], fill="#111111")
    draw.line((sc(148), sc(94), sc(151), sc(82)), fill="#111111", width=sc(4))
    draw.line((sc(148), sc(94), sc(140), sc(82)), fill="#111111", width=sc(4))
    draw.line((sc(88), sc(144), sc(78), sc(178)), fill="#111111", width=sc(8))
    draw.line((sc(108), sc(146), sc(102), sc(178)), fill="#111111", width=sc(8))
    draw.line((sc(126), sc(144), sc(132), sc(178)), fill="#111111", width=sc(8))
    draw.line((sc(76), sc(128), sc(70), sc(116)), fill="#111111", width=sc(6))
    save(image, class_id)


def slippery_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw_car(draw, 116, 102, 0.72)
    draw.arc([sc(66), sc(126), sc(132), sc(178)], 10, 150, fill="#111111", width=sc(7))
    draw.arc([sc(112), sc(126), sc(178), sc(178)], 30, 170, fill="#111111", width=sc(7))
    save(image, class_id)


def bumpy_road_sign(class_id: int) -> None:
    image, draw = warning_frame()
    draw.line((sc(58), sc(158), sc(90), sc(158)), fill="#111111", width=sc(9))
    draw.arc([sc(88), sc(100), sc(152), sc(164)], 180, 360, fill="#111111", width=sc(9))
    draw.line((sc(150), sc(158), sc(182), sc(158)), fill="#111111", width=sc(9))
    save(image, class_id)


def curve_warning(class_id: int, direction: str) -> None:
    image, draw = warning_frame()
    if direction == "left":
        draw.arc([sc(78), sc(72), sc(164), sc(170)], 90, 265, fill="#111111", width=sc(12))
        draw.polygon(pts([(76, 78), (112, 68), (98, 104)]), fill="#111111")
    elif direction == "right":
        draw.arc([sc(76), sc(72), sc(162), sc(170)], -85, 90, fill="#111111", width=sc(12))
        draw.polygon(pts([(164, 78), (128, 68), (142, 104)]), fill="#111111")
    else:
        draw.arc([sc(70), sc(68), sc(142), sc(142)], 260, 85, fill="#111111", width=sc(10))
        draw.arc([sc(98), sc(106), sc(170), sc(180)], 80, 265, fill="#111111", width=sc(10))
        draw.polygon(pts([(78, 76), (108, 68), (96, 98)]), fill="#111111")
    save(image, class_id)


def blue_circle(class_id: int, symbol: str) -> None:
    image, draw = canvas()
    margin = 22 * SCALE
    draw.ellipse([margin, margin, CANVAS - margin, CANVAS - margin], fill="#1d5fbf")
    text_center(draw, (120, 120), symbol, "white", 62)
    save(image, class_id)


def diamond(class_id: int, symbol: str = "") -> None:
    image, draw = canvas()
    points = [(120 * SCALE, 16 * SCALE), (224 * SCALE, 120 * SCALE), (120 * SCALE, 224 * SCALE), (16 * SCALE, 120 * SCALE)]
    draw.polygon(points, fill="#ffd233", outline="white")
    draw.line(points + [points[0]], fill="white", width=12 * SCALE)
    if symbol:
        text_center(draw, (120, 120), symbol, "#111111", 44)
    save(image, class_id)


def yield_sign(class_id: int) -> None:
    image, draw = canvas()
    outer = [(120 * SCALE, 214 * SCALE), (218 * SCALE, 38 * SCALE), (22 * SCALE, 38 * SCALE)]
    inner = [(120 * SCALE, 178 * SCALE), (184 * SCALE, 64 * SCALE), (56 * SCALE, 64 * SCALE)]
    draw.polygon(outer, fill="#d62828")
    draw.polygon(inner, fill="white")
    save(image, class_id)


def stop_sign(class_id: int) -> None:
    image, draw = canvas()
    pts = []
    for x, y in [(84, 24), (156, 24), (216, 84), (216, 156), (156, 216), (84, 216), (24, 156), (24, 84)]:
        pts.append((x * SCALE, y * SCALE))
    draw.polygon(pts, fill="#d62828", outline="white")
    draw.line(pts + [pts[0]], fill="white", width=8 * SCALE)
    text_center(draw, (120, 121), "STOP", "white", 42)
    save(image, class_id)


def no_entry(class_id: int) -> None:
    image, draw = canvas()
    margin = 24 * SCALE
    draw.ellipse([margin, margin, CANVAS - margin, CANVAS - margin], fill="#d62828")
    draw.rounded_rectangle([58 * SCALE, 104 * SCALE, 182 * SCALE, 136 * SCALE], radius=10 * SCALE, fill="white")
    save(image, class_id)


def arrow(class_id: int, direction: str, blue: bool = True) -> None:
    image, draw = canvas()
    if blue:
        draw.ellipse([22 * SCALE, 22 * SCALE, 218 * SCALE, 218 * SCALE], fill="#1d5fbf")
        fill = "white"
    else:
        fill = "#111111"

    if direction == "up":
        pts = [(120, 42), (172, 104), (142, 104), (142, 190), (98, 190), (98, 104), (68, 104)]
    elif direction == "right":
        pts = [(198, 120), (136, 172), (136, 142), (50, 142), (50, 98), (136, 98), (136, 68)]
    elif direction == "left":
        pts = [(42, 120), (104, 68), (104, 98), (190, 98), (190, 142), (104, 142), (104, 172)]
    elif direction == "up_right":
        pts = [(170, 54), (180, 136), (154, 112), (96, 170), (70, 144), (128, 86), (104, 60)]
    elif direction == "up_left":
        pts = [(70, 54), (136, 60), (112, 86), (170, 144), (144, 170), (86, 112), (60, 136)]
    else:
        pts = [(120, 42), (172, 104), (142, 104), (142, 190), (98, 190), (98, 104), (68, 104)]
    draw.polygon([(x * SCALE, y * SCALE) for x, y in pts], fill=fill)
    save(image, class_id)


def two_arrows(class_id: int, directions: tuple[str, str]) -> None:
    image, draw = canvas()
    draw.ellipse([22 * SCALE, 22 * SCALE, 218 * SCALE, 218 * SCALE], fill="#1d5fbf")
    draw.line((120 * SCALE, 182 * SCALE, 120 * SCALE, 70 * SCALE), fill="white", width=24 * SCALE)
    draw.polygon([(120 * SCALE, 44 * SCALE), (90 * SCALE, 86 * SCALE), (150 * SCALE, 86 * SCALE)], fill="white")
    if "right" in directions:
        draw.line((118 * SCALE, 120 * SCALE, 176 * SCALE, 120 * SCALE), fill="white", width=22 * SCALE)
        draw.polygon([(196 * SCALE, 120 * SCALE), (160 * SCALE, 92 * SCALE), (160 * SCALE, 148 * SCALE)], fill="white")
    if "left" in directions:
        draw.line((122 * SCALE, 120 * SCALE, 64 * SCALE, 120 * SCALE), fill="white", width=22 * SCALE)
        draw.polygon([(44 * SCALE, 120 * SCALE), (80 * SCALE, 92 * SCALE), (80 * SCALE, 148 * SCALE)], fill="white")
    save(image, class_id)


def keep_side(class_id: int, side: str) -> None:
    image, draw = canvas()
    draw.ellipse([22 * SCALE, 22 * SCALE, 218 * SCALE, 218 * SCALE], fill="#1d5fbf")
    x = 88 if side == "right" else 152
    draw.polygon(
        [(x * SCALE, 44 * SCALE), ((x + 38) * SCALE, 95 * SCALE), ((x + 16) * SCALE, 95 * SCALE), ((x + 16) * SCALE, 188 * SCALE), ((x - 16) * SCALE, 188 * SCALE), ((x - 16) * SCALE, 95 * SCALE), ((x - 38) * SCALE, 95 * SCALE)],
        fill="white",
    )
    draw.polygon([(120 * SCALE, 82 * SCALE), (146 * SCALE, 120 * SCALE), (120 * SCALE, 158 * SCALE), (94 * SCALE, 120 * SCALE)], fill="white")
    save(image, class_id)


def roundabout(class_id: int) -> None:
    image, draw = canvas()
    draw.ellipse([22 * SCALE, 22 * SCALE, 218 * SCALE, 218 * SCALE], fill="#1d5fbf")
    draw.arc([66 * SCALE, 62 * SCALE, 174 * SCALE, 170 * SCALE], 20, 315, fill="white", width=17 * SCALE)
    draw.polygon([(168 * SCALE, 62 * SCALE), (174 * SCALE, 108 * SCALE), (132 * SCALE, 86 * SCALE)], fill="white")
    save(image, class_id)


def road_work(class_id: int) -> None:
    image, draw = warning_frame()
    draw.ellipse([sc(106), sc(68), sc(130), sc(92)], fill="#111111")
    draw.line((sc(118), sc(94), sc(108), sc(132)), fill="#111111", width=sc(10))
    draw.line((sc(110), sc(108), sc(86), sc(122)), fill="#111111", width=sc(8))
    draw.line((sc(112), sc(130), sc(92), sc(164)), fill="#111111", width=sc(9))
    draw.line((sc(114), sc(132), sc(142), sc(164)), fill="#111111", width=sc(9))
    draw.line((sc(82), sc(76), sc(156), sc(176)), fill="#111111", width=sc(6))
    draw.polygon(pts([(156, 176), (174, 166), (164, 190)]), fill="#111111")
    draw.polygon(pts([(66, 178), (176, 178), (158, 150), (88, 150)]), fill="#111111")
    save(image, class_id)


def generate() -> None:
    speed_limits = {0: "20", 1: "30", 2: "50", 3: "60", 4: "70", 5: "80", 7: "100", 8: "120"}
    for class_id, number in speed_limits.items():
        circle_sign(class_id, number)
    circle_sign(6, "80", end_lines=True)
    no_passing_sign(9)
    no_passing_sign(10, truck=True)
    triangle_warning(11, "+")
    diamond(12)
    yield_sign(13)
    stop_sign(14)
    no_vehicle_sign(15)
    no_vehicle_sign(16, truck=True)
    no_entry(17)
    triangle_warning(18, "!")
    curve_warning(19, "left")
    curve_warning(20, "right")
    curve_warning(21, "double")
    bumpy_road_sign(22)
    slippery_sign(23)
    road_narrows_right(24)
    road_work(25)
    traffic_signal_sign(26)
    pedestrian_sign(27)
    children_sign(28)
    bicycle_sign(29)
    snow_sign(30)
    animal_sign(31)
    circle_sign(32, "", end_lines=True)
    arrow(33, "right")
    arrow(34, "left")
    arrow(35, "up")
    two_arrows(36, ("right",))
    two_arrows(37, ("left",))
    keep_side(38, "right")
    keep_side(39, "left")
    roundabout(40)
    no_passing_sign(41, end=True)
    no_passing_sign(42, truck=True, end=True)


if __name__ == "__main__":
    generate()
    print(f"generated {len(list(OUT_DIR.glob('*.png')))} icons in {OUT_DIR}")
