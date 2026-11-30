"""Fundos cinematográficos gerados por código (sem foto de terceiros). 1080x1350."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFilter
W, H = 1080, 1350
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bg")
os.makedirs(OUT, exist_ok=True)


def noise2d(rng, w, h, octaves=5, base=4, sx=1.0, sy=1.0):
    acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        gw = max(2, int(base * (2 ** o) * sx)); gh = max(2, int(base * (2 ** o) * sy))
        g = rng.random((gh, gw)).astype(np.float32)
        acc += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); tot += amp; amp *= 0.5
    return np.clip(acc / tot, 0, 1)


def ridge(rng, w, rough=0.55, octaves=7, base=3):
    x = np.zeros(w, np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        n = base * (2 ** o) + 1
        pts = rng.random(n).astype(np.float32)
        x += amp * np.interp(np.linspace(0, n - 1, w), np.arange(n), pts); tot += amp; amp *= rough
    return x / tot


def vgrad(stops):
    """stops: [(pos0-1, (r,g,b)), ...] -> HxWx3 float"""
    ys = np.linspace(0, 1, H)
    pos = [s[0] for s in stops]
    out = np.stack([np.interp(ys, pos, [s[1][c] for s in stops]) for c in range(3)], 1)
    return np.repeat(out[:, None, :], W, 1).astype(np.float32)


def glow(cx, cy, r, color, power=2.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    a = np.exp(-(d ** power))
    return a[..., None] * np.array(color, np.float32)


def finish(img, dark=1.0, vig=0.55, grain=5.0, seed=1, name="x"):
    img = img * dark
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - vig * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1) ** 1.3
    img = img * v[..., None]
    img += np.random.default_rng(seed).normal(0, grain, (H, W, 1)).astype(np.float32)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    p = os.path.join(OUT, name + ".jpg"); im.save(p, quality=93); return p


def silhouette(y_line, color):
    """mask HxW (1 abaixo da linha)"""
    yy = np.arange(H, dtype=np.float32)[:, None]
    m = np.clip((yy - y_line[None, :]) / 1.5, 0, 1)
    return m[..., None], np.array(color, np.float32)


def mountains(name="montanhas", seed=7):
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (14, 18, 40)), (0.30, (44, 44, 84)), (0.50, (150, 88, 96)), (0.62, (246, 160, 92)), (0.70, (255, 206, 140)), (1, (60, 40, 50))])
    cl = noise2d(rng, W, H, 5, 3, sx=1.0, sy=3.0)
    cl = np.clip((cl - 0.5) * 3.2, 0, 1)
    band = np.exp(-((np.linspace(0, 1, H) - 0.36) / 0.20) ** 2)[:, None]
    img += (cl * band)[..., None] * np.array((120, 60, 50), np.float32)
    img += glow(W * 0.56, H * 0.665, 330, (255, 190, 110), 1.3) * 0.75
    img += glow(W * 0.56, H * 0.665, 70, (255, 245, 220), 2.0) * 0.9
    cols = [(120, 96, 128), (88, 72, 108), (58, 52, 86), (36, 34, 60), (20, 20, 36), (8, 9, 16)]
    bases = [0.63, 0.69, 0.75, 0.81, 0.88, 0.95]; amps = [0.10, 0.11, 0.10, 0.10, 0.09, 0.08]
    for i, (c, b, a) in enumerate(zip(cols, bases, amps)):
        line = (b - a * (ridge(rng, W, 0.52, 7, 2 + i) - 0.35)) * H
        m, col = silhouette(line, c)
        img = img * (1 - m) + col * m
        # neblina entre as camadas
        yy = np.arange(H, dtype=np.float32)[:, None]
        fog = np.clip((yy - line[None, :]) / (H * 0.10), 0, 1) * m[..., 0]
        fn = noise2d(rng, W, H, 4, 3, sx=1, sy=2.5)
        img += (fog * (0.35 + 0.65 * fn) * (0.30 if i < 5 else 0.0))[..., None] * np.array((190, 140, 130), np.float32)
    return finish(img, dark=0.80, seed=seed, name=name)


def pine(d, x, base, h, w, color, rng):
    n = int(8 + h / 28)
    d.rectangle([x - max(1, w * 0.04), base - h * 0.2, x + max(1, w * 0.04), base], fill=color)
    for k in range(n):
        t = k / (n - 1)
        yy = base - h * 0.12 - (h * 0.88) * t
        ww = w * (1 - t) ** 0.85 * (0.85 + 0.3 * rng.random()) + 2
        hh = h / n * 1.9
        droop = hh * 0.35
        d.polygon([(x, yy - hh), (x - ww / 2, yy + droop * rng.random()), (x - ww * 0.18, yy - hh * 0.15), (x, yy + hh * 0.1),
                   (x + ww * 0.18, yy - hh * 0.15), (x + ww / 2, yy + droop * rng.random())], fill=color)


def forest(name="floresta", seed=11):
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (96, 110, 98)), (0.35, (120, 132, 112)), (0.7, (56, 68, 60)), (1, (10, 16, 14))])
    img += glow(W * 0.5, H * 0.22, 520, (120, 110, 70), 1.6) * 0.8
    layers = [  # (n, base_y, h_range, w_ratio, color, blur, fog, center_gap)
        (38, 0.74, (260, 480), 0.30, (92, 106, 94), 5, 0.55, 0.0),
        (26, 0.82, (420, 700), 0.30, (60, 76, 66), 3, 0.45, 0.10),
        (16, 0.92, (650, 1000), 0.30, (30, 42, 36), 1.6, 0.35, 0.26),
        (9, 1.02, (950, 1350), 0.30, (8, 13, 11), 0.8, 0.0, 0.44),
    ]
    for n, by, hr, wr, col, bl, fg, gap in layers:
        lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
        for _ in range(n):
            x = rng.uniform(-60, W + 60)
            if abs(x - W / 2) < W * gap: continue
            h = rng.uniform(*hr); pine(d, x, by * H + rng.uniform(-20, 20), h, h * wr, 255, rng)
        m = np.asarray(lay.filter(ImageFilter.GaussianBlur(bl)), np.float32)[..., None] / 255
        img = img * (1 - m) + np.array(col, np.float32) * m
        if fg:
            fn = noise2d(rng, W, H, 5, 3, sx=1, sy=2)
            ys = np.linspace(0, 1, H)[:, None]
            a = np.clip((ys - 0.25) / 0.6, 0, 1) * np.clip((1.02 - ys) / 0.3, 0, 1)
            img = img * (1 - (fg * a * (0.4 + 0.6 * fn))[..., None]) + np.array((150, 162, 146), np.float32) * (fg * a * (0.4 + 0.6 * fn))[..., None]
    # raios de luz
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = (xx - W * 0.5) / (yy + 400)
    rays = (np.sin(ang * 13 + 0.7) * 0.5 + 0.5) ** 2 * np.clip(1 - yy / (H * 0.75), 0, 1)
    rays = cv2.GaussianBlur(rays, (0, 0), 30)
    img += rays[..., None] * np.array((34, 34, 20), np.float32)
    return finish(img, dark=0.72, seed=seed, name=name)


def stars(name="estrelas", seed=21):
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (3, 5, 16)), (0.45, (10, 22, 48)), (0.74, (26, 56, 84)), (0.84, (96, 92, 96)), (1, (30, 24, 30))])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # via láctea em diagonal
    t = (xx * 0.62 - (yy - H * 0.05) * 0.78) / W
    band = np.exp(-((t - 0.02) / 0.16) ** 2)
    nz = noise2d(rng, W, H, 6, 4)
    mw = band * np.clip((nz - 0.32) * 2.2, 0, 1) * np.clip(1 - yy / (H * 0.8), 0, 1)
    img += mw[..., None] * np.array((92, 100, 150), np.float32)
    img += (band * np.clip((nz - 0.55) * 4, 0, 1) * np.clip(1 - yy / (H * 0.75), 0, 1))[..., None] * np.array((90, 60, 70), np.float32)
    st = np.zeros((H, W), np.float32)
    n = 2600
    xs = rng.integers(0, W, n); ysn = (rng.random(n) ** 1.25 * H * 0.82).astype(int)
    st[ysn, xs] = rng.random(n) ** 3 * 255
    big = np.zeros((H, W), np.float32)
    for _ in range(46):
        big[int(rng.random() ** 1.2 * H * 0.72), rng.integers(0, W)] = rng.uniform(600, 1500)
    st = st + cv2.GaussianBlur(st, (0, 0), 0.8) * 2 + cv2.GaussianBlur(big, (0, 0), 2.2) * 6 + cv2.GaussianBlur(big, (0, 0), 7) * 14
    img += np.clip(st, 0, 255)[..., None] * np.array((1.0, 1.0, 1.05), np.float32)
    img += glow(W * 0.42, H * 0.86, 520, (150, 110, 80), 1.6) * 0.5
    for i, (c, b, a) in enumerate(zip([(16, 26, 42), (8, 13, 22), (3, 5, 9)], [0.80, 0.86, 0.93], [0.10, 0.10, 0.08])):
        line = (b - a * (ridge(rng, W, 0.55, 7, 2 + i) - 0.35)) * H
        m, col = silhouette(line, c); img = img * (1 - m) + col * m
    return finish(img, dark=0.95, vig=0.45, seed=seed, name=name)


def moonsea(name="lua", seed=31):
    rng = np.random.default_rng(seed)
    hz = 0.60
    img = vgrad([(0, (6, 10, 24)), (0.35, (16, 28, 54)), (hz, (44, 62, 92)), (hz + 0.001, (10, 18, 34)), (1, (2, 4, 9))])
    mx, my, mr = W * 0.70, H * 0.20, 62
    img += glow(mx, my, 420, (70, 86, 120), 1.2) * 0.9
    cl = noise2d(rng, W, H, 5, 3, sx=1, sy=3.2)
    ys = np.linspace(0, 1, H)[:, None]
    cmask = np.clip((cl - 0.52) * 3.0, 0, 1) * np.clip((hz - ys) / 0.25, 0, 1) * np.clip(ys / 0.1, 0, 1)
    img = img * (1 - 0.55 * cmask[..., None]) + np.array((40, 52, 80), np.float32) * 0.55 * cmask[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - mx) ** 2 + (yy - my) ** 2)
    moon = np.clip((mr - d) / 1.5, 0, 1)
    tex = 0.86 + 0.14 * noise2d(rng, W, H, 4, 30)
    img = img * (1 - moon[..., None]) + (np.array((236, 238, 228), np.float32) * tex[..., None]) * moon[..., None]
    img += glow(mx, my, 120, (200, 210, 230), 1.6) * 0.35 * (1 - moon[..., None])
    # reflexo na água
    refl = np.zeros((H, W), np.float32)
    for _ in range(1500):
        y = int(H * hz + 6 + (rng.random() ** 1.5) * H * (1 - hz - 0.02))
        t = (y - H * hz) / (H * (1 - hz))
        half = 30 + 300 * t
        x = int(np.clip(rng.normal(mx, half * 0.55), 0, W - 1))
        L = int(rng.uniform(8, 20 + 110 * t))
        refl[y:y + 1 + int(2 * t), max(0, x - L):min(W, x + L)] += rng.uniform(0.25, 1.0) * (1 - 0.55 * t)
    refl = cv2.GaussianBlur(refl, (0, 0), 1.3)
    img += np.clip(refl, 0, 1.6)[..., None] * np.array((150, 164, 190), np.float32)
    wav = noise2d(rng, W, H, 4, 6, sx=0.3, sy=6)
    img += (np.clip(wav - 0.55, 0, 1) * np.clip((ys - hz) * 3, 0, 1))[..., None] * np.array((30, 40, 60), np.float32)
    return finish(img, dark=0.9, vig=0.5, seed=seed, name=name)


def bokeh(name="bokeh", seed=41):
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (6, 7, 12)), (0.5, (12, 12, 20)), (1, (5, 5, 8))])
    pal = [(255, 170, 70), (255, 120, 50), (255, 210, 140), (70, 190, 200), (255, 255, 240), (230, 80, 60), (90, 140, 255)]
    for blur, n, rr, alpha in [(26, 34, (40, 110), 0.34), (12, 46, (22, 64), 0.42), (5, 40, (8, 26), 0.6)]:
        lay = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(lay)
        for _ in range(n):
            x = rng.uniform(-40, W + 40)
            y = np.clip(rng.normal(H * 0.70, H * 0.17), 0, H) if rng.random() < 0.72 else rng.uniform(0, H * 0.3)
            r = rng.uniform(*rr); c = pal[rng.integers(0, len(pal))]; k = rng.uniform(0.35, 1)
            d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(v * k) for v in c))
        a = np.asarray(lay.filter(ImageFilter.GaussianBlur(blur)), np.float32)
        img = img + a * alpha
    # chão molhado
    ys = np.linspace(0, 1, H)[:, None]
    streak = cv2.GaussianBlur(img, (1, 0), sigmaX=0.1, sigmaY=40)
    k = np.clip((ys - 0.84) / 0.1, 0, 1)[..., None]
    img = img * (1 - k) + streak * 0.8 * k
    return finish(img, dark=0.78, vig=0.6, seed=seed, name=name)


def dawn_road(name="estrada", seed=51):
    """campo aberto ao amanhecer com neblina baixa (tons frios -> dourado)."""
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (20, 30, 52)), (0.34, (62, 78, 104)), (0.56, (190, 150, 120)), (0.64, (236, 196, 150)), (0.66, (70, 66, 60)), (1, (10, 12, 12))])
    cl = noise2d(rng, W, H, 5, 3, sx=1, sy=3.5)
    ys = np.linspace(0, 1, H)[:, None]
    cm = np.clip((cl - 0.48) * 2.6, 0, 1) * np.clip((0.6 - ys) / 0.3, 0, 1)
    img = img * (1 - 0.5 * cm[..., None]) + np.array((216, 170, 150), np.float32) * 0.5 * cm[..., None]
    img += glow(W * 0.38, H * 0.645, 300, (255, 214, 150), 1.3) * 0.7
    line = (0.655 - 0.03 * (ridge(rng, W, 0.5, 6, 3) - 0.4)) * H
    m, col = silhouette(line, (34, 40, 42)); img = img * (1 - m) + col * m
    lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    for _ in range(26):
        x = rng.uniform(0, W); h = rng.uniform(40, 120)
        pine(d, x, H * 0.665 + rng.uniform(-4, 6), h, h * 0.36, 255, rng)
    mm = np.asarray(lay.filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255
    img = img * (1 - mm) + np.array((22, 28, 30), np.float32) * mm
    # estrada em perspectiva
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip((yy - H * 0.67) / (H * 0.33), 0, 1)
    cxr = W * 0.5 + (W * 0.04) * (1 - t)
    half = 10 + t ** 1.25 * W * 0.44
    road = np.clip((half - np.abs(xx - cxr)) / 2, 0, 1) * (yy > H * 0.67)
    img = img * (1 - road[..., None]) + (np.array((30, 32, 36), np.float32) * (0.6 + 0.9 * (1 - t))[..., None]) * road[..., None]
    dash = ((np.sin(60 / (t + 0.06)) > 0.2) * np.clip((3 + 9 * t - np.abs(xx - cxr)) / 1.5, 0, 1) * (yy > H * 0.67))
    img += dash[..., None] * np.array((150, 140, 110), np.float32) * (1 - t * 0.5)[..., None]
    fn = noise2d(rng, W, H, 5, 3, sx=1, sy=4)
    fogm = np.exp(-((ys - 0.675) / 0.045) ** 2) * (0.35 + 0.65 * fn) * 0.75
    img = img * (1 - fogm[..., None]) + np.array((226, 196, 164), np.float32) * fogm[..., None]
    return finish(img, dark=0.74, vig=0.55, seed=seed, name=name)


if __name__ == "__main__":
    for f in (mountains, forest, stars, moonsea, bokeh, dawn_road):
        print(f())
