import random
from datetime import datetime
from PIL import Image, ImageDraw

WIDTH, HEIGHT = 1200, 700


# ---------- ΒΟΗΘΗΤΙΚΑ ----------

def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in range(0, 6, 2))


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_color(c1, c2, t: float):
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))


def draw_vertical_gradient(draw: ImageDraw.ImageDraw, top_color: str, bottom_color: str):
    c1 = hex_to_rgb(top_color)
    c2 = hex_to_rgb(bottom_color)
    for y in range(HEIGHT):
        t = y / HEIGHT
        color = lerp_color(c1, c2, t)
        draw.line((0, y, WIDTH, y), fill=color)


def add_fog(draw: ImageDraw.ImageDraw, top=False, bottom=True, intensity: int = 90):
    fog_color = (255, 255, 255, intensity)
    if bottom:
        draw.rectangle((0, HEIGHT // 2, WIDTH, HEIGHT), fill=fog_color)
    if top:
        draw.rectangle((0, 0, WIDTH, HEIGHT // 3), fill=fog_color)


def add_stars(draw: ImageDraw.ImageDraw, amount: int = 120):
    for _ in range(amount):
        x = random.randint(0, WIDTH)
        y = random.randint(0, int(HEIGHT * 0.7))
        r = random.randint(1, 2)
        brightness = random.randint(180, 255)
        color = (brightness, brightness, brightness, 255)
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)


def add_moon_or_sun(draw: ImageDraw.ImageDraw, warm=True):
    if random.random() > 0.9:
        return
    r = random.randint(25, 45)
    x = random.randint(int(WIDTH * 0.2), int(WIDTH * 0.8))
    y = random.randint(int(HEIGHT * 0.1), int(HEIGHT * 0.35))
    if warm:
        col = (255, 240, 210, 220)
    else:
        col = (230, 235, 255, 210)
    draw.ellipse((x - r, y - r, x + r, y + r), fill=col)


# ---------- SCENES ----------

def scene_mountains(draw: ImageDraw.ImageDraw):
    # ουρανός
    draw_vertical_gradient(draw, "#0b132b", "#1c2541")
    add_stars(draw, amount=random.randint(80, 180))
    add_moon_or_sun(draw, warm=False)

    # βουνά σε layers
    colors = ["#141b3f", "#1f2a56", "#27376b", "#31447f", "#3c5594"]
    random.shuffle(colors)
    num_layers = random.randint(3, 5)

    for i in range(num_layers):
        color = colors[i % len(colors)]
        base_height = 60 + i * 50
        variation = 50 + i * 15
        offset_y = 220 + i * 30
        alpha = 120 + i * 35

        num_points = random.randint(150, 230)
        step = WIDTH / (num_points - 1)

        heights = []
        value = base_height
        for _ in range(num_points):
            value += random.uniform(-variation, variation)
            value = lerp(value, base_height, 0.08)
            heights.append(value)

        points = []
        for j, h in enumerate(heights):
            x = int(j * step + random.uniform(-3, 3))
            y = int(offset_y + h)
            points.append((x, y))

        points.append((WIDTH, HEIGHT))
        points.append((0, HEIGHT))

        r, g, b = hex_to_rgb(color)
        draw.polygon(points, fill=(r, g, b, alpha))

    add_fog(draw, bottom=True, intensity=random.randint(60, 110))


def scene_lake(draw: ImageDraw.ImageDraw):
    # ουρανός
    draw_vertical_gradient(draw, "#1f1c2c", "#928dab")
    add_moon_or_sun(draw, warm=True)

    horizon = int(HEIGHT * 0.45)

    # μακρινά βουνά
    color = "#313f6b"
    num_points = 160
    step = WIDTH / (num_points - 1)
    base_height = 40
    variation = 60
    heights = []
    value = base_height
    for _ in range(num_points):
        value += random.uniform(-variation, variation)
        value = lerp(value, base_height, 0.12)
        heights.append(value)

    points = []
    for i, h in enumerate(heights):
        x = int(i * step)
        y = int(horizon + h)
        points.append((x, y))
    points.append((WIDTH, HEIGHT))
    points.append((0, HEIGHT))
    r, g, b = hex_to_rgb(color)
    draw.polygon(points, fill=(r, g, b, 255))

    # λίμνη (αντανακλάσεις)
    water_top = horizon + 10
    draw.rectangle((0, water_top, WIDTH, HEIGHT), fill=(10, 20, 40, 255))

    for _ in range(120):
        length = random.randint(40, 200)
        x1 = random.randint(0, WIDTH - length)
        y = random.randint(water_top, HEIGHT - 10)
        x2 = x1 + length
        alpha = random.randint(40, 140)
        col = (200, 220, 255, alpha)
        draw.line((x1, y, x2, y), fill=col, width=random.randint(1, 3))

    add_fog(draw, bottom=True, intensity=random.randint(80, 140))


def scene_sea(draw: ImageDraw.ImageDraw):
    # ουρανός
    draw_vertical_gradient(draw, "#020b2e", "#234f9b")
    add_moon_or_sun(draw, warm=False)

    horizon = int(HEIGHT * 0.4)

    # θάλασσα
    sea_color = hex_to_rgb("#073b78")
    draw.rectangle((0, horizon, WIDTH, HEIGHT), fill=sea_color)

    # κύματα
    for _ in range(90):
        y = random.randint(horizon + 10, HEIGHT - 10)
        amplitude = random.uniform(5, 20)
        wavelength = random.uniform(40, 120)
        length = random.randint(200, 600)
        start_x = random.randint(-50, WIDTH - 150)
        points = []
        for i in range(length):
            x = start_x + i
            if x < 0 or x > WIDTH:
                continue
            t = i / wavelength
            dy = amplitude * (0.5 + 0.5 * random.random()) * (0.5 * (1 + random.random()))
            yy = y + dy * random.choice([-1, 1])
            points.append((x, yy))
        if len(points) > 1:
            alpha = random.randint(60, 160)
            col = (220, 240, 255, alpha)
            draw.line(points, fill=col, width=2)

    add_fog(draw, bottom=True, intensity=random.randint(40, 90))


def scene_city(draw: ImageDraw.ImageDraw):
    # ουρανός πόλης
    draw_vertical_gradient(draw, "#120c24", "#2c3250")
    add_moon_or_sun(draw, warm=False)

    ground = int(HEIGHT * 0.75)

    # buildings
    num_buildings = random.randint(12, 20)
    building_colors = ["#1b1f3b", "#222744", "#292f50", "#181b2e"]
    window_color = (255, 230, 140, 255)

    for _ in range(num_buildings):
        w = random.randint(40, 120)
        h = random.randint(120, 320)
        x = random.randint(-20, WIDTH - 20)
        y = ground - h
        col = hex_to_rgb(random.choice(building_colors))
        draw.rectangle((x, y, x + w, ground), fill=col)

        # παράθυρα
        rows = random.randint(3, 8)
        cols = random.randint(2, 5)
        pad_x = 6
        pad_y = 10
        cell_w = (w - 2 * pad_x) / max(cols, 1)
        cell_h = (h - 2 * pad_y) / max(rows, 1)

        for r in range(rows):
            for c in range(cols):
                if random.random() < 0.6:
                    wx1 = x + pad_x + c * cell_w + 2
                    wy1 = y + pad_y + r * cell_h + 2
                    wx2 = wx1 + cell_w - 4
                    wy2 = wy1 + cell_h - 4
                    alpha = random.randint(120, 255)
                    col_win = (*window_color[:3], alpha)
                    draw.rectangle((wx1, wy1, wx2, wy2), fill=col_win)

    # δρόμος
    road_top = ground
    road_bottom = HEIGHT
    road_color = (20, 20, 30, 255)
    draw.rectangle((0, road_top, WIDTH, road_bottom), fill=road_color)

    # φωτεινές ραβδώσεις σαν φώτα αυτοκινήτων
    for _ in range(25):
        y = random.randint(ground + 10, HEIGHT - 20)
        x1 = random.randint(-50, WIDTH - 50)
        x2 = x1 + random.randint(80, 280)
        col = random.choice([(250, 200, 130, 180), (130, 200, 255, 180)])
        draw.line((x1, y, x2, y), fill=col, width=random.randint(2, 4))

    add_fog(draw, bottom=True, intensity=random.randint(60, 110))


def scene_students(draw: ImageDraw.ImageDraw):
    # σουρεαλ αίθουσα / αμφιθέατρο
    draw_vertical_gradient(draw, "#1b1029", "#352f4f")

    # “δάπεδο”
    floor_y = int(HEIGHT * 0.65)
    draw.rectangle((0, floor_y, WIDTH, HEIGHT), fill=(15, 10, 25, 255))

    # σειρές φοιτητών
    rows = random.randint(2, 4)
    people_per_row = random.randint(6, 12)

    for row in range(rows):
        y_base = floor_y - row * 70 - 40
        for i in range(people_per_row):
            x_center = int((i + 0.5) * WIDTH / people_per_row + random.randint(-10, 10))
            # σώμα
            body_w = 26
            body_h = 40
            body_x1 = x_center - body_w // 2
            body_y1 = y_base
            body_x2 = body_x1 + body_w
            body_y2 = body_y1 + body_h

            body_color = random.choice(
                [(90, 110, 180, 255), (140, 130, 200, 255), (110, 160, 190, 255)]
            )
            draw.rectangle((body_x1, body_y1, body_x2, body_y2), fill=body_color)

            # κεφάλι
            head_r = 11
            head_y = body_y1 - head_r
            head_color = (230, 210, 220, 255)
            draw.ellipse(
                (x_center - head_r, head_y - head_r, x_center + head_r, head_y + head_r),
                fill=head_color,
            )

            # τάμπλετ (ορθογώνιο μπροστά τους)
            tab_w = 28
            tab_h = 20
            tab_x1 = x_center - tab_w // 2
            tab_y1 = body_y1 + 5
            tab_x2 = tab_x1 + tab_w
            tab_y2 = tab_y1 + tab_h
            tab_color = (15, 20, 40, 255)
            border = (180, 200, 255, 180)
            draw.rectangle((tab_x1, tab_y1, tab_x2, tab_y2), fill=tab_color, outline=border)

            # λάμψη από την οθόνη
            glow_alpha = random.randint(40, 100)
            glow_color = (150, 190, 255, glow_alpha)
            draw.ellipse(
                (tab_x1 - 10, tab_y1 - 10, tab_x2 + 10, tab_y2 + 20),
                fill=glow_color,
            )

    # ομίχλη/καπνός πάνω
    add_fog(draw, top=True, bottom=False, intensity=random.randint(60, 120))
    add_fog(draw, bottom=True, intensity=random.randint(40, 80))
    add_moon_or_sun(draw, warm=True)


# ---------- MAIN ----------

SCENES = [
    ("mountains", scene_mountains),
    ("lake", scene_lake),
    ("sea", scene_sea),
    ("city", scene_city),
    ("students", scene_students),
]


def main():
    scene_name, scene_fn = random.choice(SCENES)

    img = Image.new("RGBA", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(img, "RGBA")

    scene_fn(draw)

    filename = f"dream_field_{scene_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    img.save(filename)
    print(f"Saved: {filename}  (scene={scene_name})")


if __name__ == "__main__":
    main()
