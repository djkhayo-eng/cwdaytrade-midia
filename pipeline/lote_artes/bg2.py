"""Fundos do lote 2 (dez/2026), gerados por código, sem foto de terceiros. 1080x1350.
Uso: python3 bg2.py"""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from bg import W, H, noise2d, ridge, vgrad, glow, finish, silhouette, pine


def sea_sunrise(name="mar", seed=61):
    """nascer do sol no mar."""
    rng = np.random.default_rng(seed)
    hz = 0.64
    img = vgrad([(0, (18, 24, 54)), (0.28, (58, 54, 98)), (0.46, (168, 96, 100)), (0.57, (244, 156, 96)), (hz, (255, 212, 150)),
                 (hz + 0.001, (92, 70, 70)), (0.80, (28, 30, 46)), (1, (5, 7, 12))])
    ys = np.linspace(0, 1, H)[:, None]
    cl = noise2d(rng, W, H, 5, 3, sx=1.0, sy=3.6)
    cm = np.clip((cl - 0.50) * 3.0, 0, 1) * np.exp(-((ys - 0.36) / 0.17) ** 2)
    img += cm[..., None] * np.array((130, 62, 44), np.float32)
    sx, sy = W * 0.5, H * hz - 44
    img += glow(sx, sy, 380, (255, 186, 108), 1.25) * 0.8
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    disc = np.clip((50 - np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)) / 1.5, 0, 1) * (yy < H * hz)
    img = img * (1 - disc[..., None]) + np.array((255, 238, 196), np.float32) * 1.25 * disc[..., None]
    refl = np.zeros((H, W), np.float32)
    for _ in range(1700):
        y = int(H * hz + 4 + (rng.random() ** 1.5) * H * (1 - hz - 0.02))
        t = (y - H * hz) / (H * (1 - hz))
        half = 34 + 330 * t
        x = int(np.clip(rng.normal(sx, half * 0.55), 0, W - 1))
        ln = int(rng.uniform(8, 20 + 120 * t))
        refl[y:y + 1 + int(2 * t), max(0, x - ln):min(W, x + ln)] += rng.uniform(0.25, 1.0) * (1 - 0.5 * t)
    refl = cv2.GaussianBlur(refl, (0, 0), 1.3)
    img += np.clip(refl, 0, 1.6)[..., None] * np.array((210, 150, 92), np.float32)
    wav = noise2d(rng, W, H, 4, 6, sx=0.3, sy=6)
    img += (np.clip(wav - 0.55, 0, 1) * np.clip((ys - hz) * 3, 0, 1))[..., None] * np.array((60, 40, 34), np.float32)
    return finish(img, dark=0.80, vig=0.55, seed=seed, name=name)


def hills(name="colinas", seed=71):
    """colinas ao fim da tarde, luz dourada."""
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (40, 62, 92)), (0.30, (110, 124, 132)), (0.50, (226, 182, 122)), (0.58, (250, 214, 150)), (1, (40, 44, 26))])
    ys = np.linspace(0, 1, H)[:, None]
    cl = noise2d(rng, W, H, 5, 3, sx=1.0, sy=3.2)
    cm = np.clip((cl - 0.52) * 2.8, 0, 1) * np.exp(-((ys - 0.28) / 0.18) ** 2)
    img += cm[..., None] * np.array((110, 86, 60), np.float32)
    img += glow(W * 0.30, H * 0.50, 360, (255, 220, 150), 1.3) * 0.75
    img += glow(W * 0.30, H * 0.50, 60, (255, 250, 228), 2.0) * 0.9
    cols = [(150, 150, 104), (112, 126, 78), (78, 100, 56), (50, 74, 40), (28, 46, 26), (12, 22, 14)]
    bases = [0.60, 0.67, 0.74, 0.81, 0.89, 0.97]; amps = [0.08, 0.11, 0.13, 0.14, 0.13, 0.10]
    yy = np.arange(H, dtype=np.float32)[:, None]
    for i, (c, b, a) in enumerate(zip(cols, bases, amps)):
        line = (b - a * (ridge(rng, W, 0.34, 4, 2) - 0.4)) * H
        m, col = silhouette(line, c)
        img = img * (1 - m) + col * m
        lit = np.clip(1 - (yy - line[None, :]) / (H * 0.035), 0, 1) * m[..., 0]
        img += lit[..., None] * np.array((60, 48, 16), np.float32) * (1 - i / 6)
        if 1 <= i <= 3:
            lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
            for _ in range(7 - i):
                x = int(rng.uniform(40, W - 40)); h = rng.uniform(26, 44) * (0.7 + 0.35 * i)
                pine(d, x, float(line[x]) + 6, h, h * 0.42, 255, rng)
            mm = np.asarray(lay.filter(ImageFilter.GaussianBlur(1.0)), np.float32)[..., None] / 255
            img = img * (1 - mm) + np.array(c, np.float32) * 0.55 * mm
        fog = np.clip((yy - line[None, :]) / (H * 0.08), 0, 1) * m[..., 0]
        fn = noise2d(rng, W, H, 4, 3, sx=1, sy=2.5)
        img += (fog * (0.35 + 0.65 * fn) * (0.22 if i < 5 else 0.0))[..., None] * np.array((210, 180, 120), np.float32)
    return finish(img, dark=0.74, vig=0.55, seed=seed, name=name)


def light_rays(name="raios", seed=81):
    """céu fechado com uma abertura de luz e raios descendo sobre o horizonte."""
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (20, 24, 34)), (0.4, (40, 46, 60)), (0.78, (86, 84, 88)), (0.86, (150, 128, 104)), (1, (20, 18, 18))])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ys = np.linspace(0, 1, H)[:, None]
    cl = noise2d(rng, W, H, 6, 3, sx=1.0, sy=1.8)
    cl2 = noise2d(rng, W, H, 5, 6, sx=1.0, sy=2.0)
    sky = np.clip(1 - ys / 0.84, 0, 1)
    img = img * (1 - 0.55 * (np.clip((cl - 0.42) * 2.4, 0, 1) * sky)[..., None])
    img += (np.clip((cl2 - 0.55) * 3, 0, 1) * sky)[..., None] * np.array((34, 36, 44), np.float32)
    cx, cy = W * 0.52, H * 0.20
    gap = np.exp(-(((xx - cx) / 250) ** 2 + ((yy - cy) / 100) ** 2)) * np.clip((cl - 0.30) * 2.4, 0.15, 1)
    img += gap[..., None] * np.array((255, 226, 170), np.float32) * 1.1
    ang = np.arctan2(xx - cx, np.maximum(yy - cy, 1.0))
    an = noise2d(rng, W, 1, 5, 6)[0]
    idx = np.clip(((ang / 1.1 + 1) / 2 * (W - 1)), 0, W - 1).astype(int)
    beams = np.clip((an[idx] - 0.42) * 3.2, 0, 1) * np.exp(-(ang / 0.62) ** 2)
    fall = np.clip((yy - cy) / (H * 0.10), 0, 1) * np.clip(1 - (yy - cy) / (H * 0.80), 0, 1)
    rays = cv2.GaussianBlur((beams * fall).astype(np.float32), (0, 0), 9)
    img += rays[..., None] * np.array((190, 160, 110), np.float32)
    img += glow(cx, H * 0.86, 420, (190, 150, 100), 1.5) * 0.45
    for i, (c, b, a) in enumerate(zip([(46, 44, 46), (22, 22, 24), (7, 8, 9)], [0.845, 0.89, 0.95], [0.03, 0.05, 0.06])):
        line = (b - a * (ridge(rng, W, 0.5, 6, 2 + i) - 0.4)) * H
        m, col = silhouette(line, c); img = img * (1 - m) + col * m
    return finish(img, dark=0.92, vig=0.6, seed=seed, name=name)


def lake(name="lago", seed=91):
    """lago parado ao entardecer, montanhas refletidas."""
    rng = np.random.default_rng(seed)
    hz = 0.60; hy = int(H * hz)
    img = vgrad([(0, (10, 14, 38)), (0.22, (34, 36, 78)), (0.42, (104, 74, 116)), (0.54, (214, 132, 120)), (hz, (250, 190, 150)), (1, (250, 190, 150))])
    ys = np.linspace(0, 1, H)[:, None]
    cl = noise2d(rng, W, H, 5, 3, sx=1.0, sy=3.4)
    cm = np.clip((cl - 0.52) * 3.0, 0, 1) * np.exp(-((ys - 0.34) / 0.14) ** 2)
    img += cm[..., None] * np.array((120, 60, 70), np.float32)
    st = np.zeros((H, W), np.float32)
    n = 500; xs = rng.integers(0, W, n); ysn = (rng.random(n) ** 2 * H * 0.30).astype(int)
    st[ysn, xs] = rng.random(n) ** 2 * 230
    img += (st + cv2.GaussianBlur(st, (0, 0), 1.0) * 2)[..., None]
    img += glow(W * 0.62, H * hz, 330, (255, 190, 130), 1.3) * 0.55
    for i, (c, b, a) in enumerate(zip([(92, 70, 110), (54, 46, 84), (22, 22, 44)], [0.555, 0.575, 0.598], [0.11, 0.13, 0.10])):
        line = (b - a * (ridge(rng, W, 0.52, 7, 2 + i) - 0.30)) * H
        line = np.minimum(line, hy + 2)
        m, col = silhouette(line, c); img = img * (1 - m) + col * m
    top = img[:hy].copy()
    refl = top[::-1][: H - hy]
    refl = cv2.GaussianBlur(refl, (0, 0), sigmaX=5, sigmaY=1.2) * 0.62
    rip = noise2d(rng, W, H - hy, 4, 8, sx=0.25, sy=7)
    depth = np.linspace(0, 1, H - hy)[:, None]
    refl = refl * (1 - 0.55 * depth[..., None]) + (np.clip(rip - 0.5, 0, 1) * (0.3 + depth))[..., None] * np.array((60, 46, 60), np.float32)
    img[hy:] = refl
    img[hy - 1:hy + 2] *= 0.75
    return finish(img, dark=0.86, vig=0.55, seed=seed, name=name)


def city(name="cidade", seed=101):
    """cidade à noite, janelas acesas e reflexo."""
    rng = np.random.default_rng(seed)
    hz = 0.80; hy = int(H * hz)
    img = vgrad([(0, (4, 7, 18)), (0.40, (10, 20, 44)), (0.66, (36, 48, 78)), (hz, (120, 86, 84)), (1, (120, 86, 84))])
    ys = np.linspace(0, 1, H)[:, None]
    cl = noise2d(rng, W, H, 5, 3, sx=1.0, sy=3.0)
    img += (np.clip((cl - 0.5) * 2.4, 0, 1) * np.exp(-((ys - 0.52) / 0.2) ** 2))[..., None] * np.array((36, 30, 44), np.float32)
    st = np.zeros((H, W), np.float32)
    n = 420; xs = rng.integers(0, W, n); ysn = (rng.random(n) ** 1.6 * H * 0.45).astype(int)
    st[ysn, xs] = rng.random(n) ** 2 * 200
    img += (st + cv2.GaussianBlur(st, (0, 0), 0.9) * 2)[..., None]
    img += glow(W * 0.5, H * hz, 520, (190, 120, 90), 1.5) * 0.45
    layers = [((30, 40, 66), (120, 300), 0.10, 0.0), ((16, 22, 40), (160, 420), 0.22, 0.5), ((5, 8, 16), (120, 360), 0.34, 1.0)]
    for col, hr, dens, lit in layers:
        lay = Image.new("RGB", (W, H), (0, 0, 0)); msk = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(lay); dm = ImageDraw.Draw(msk)
        x = -20
        while x < W:
            bw = int(rng.uniform(46, 130)); bh = int(rng.uniform(*hr))
            if rng.random() < 0.12: bh = int(bh * 1.5)
            top = hy - bh
            dm.rectangle([x, top, x + bw, hy], fill=255); d.rectangle([x, top, x + bw, hy], fill=col)
            if rng.random() < 0.3:
                dm.rectangle([x + bw // 2 - 2, top - 40, x + bw // 2 + 2, top], fill=255); d.rectangle([x + bw // 2 - 2, top - 40, x + bw // 2 + 2, top], fill=col)
            if lit:
                for wy in range(top + 12, hy - 8, 17):
                    for wx in range(x + 8, x + bw - 10, 14):
                        if rng.random() < dens:
                            k = rng.uniform(0.45, 1.0) * lit
                            wc = (255, 206, 120) if rng.random() < 0.8 else (170, 210, 255)
                            d.rectangle([wx, wy, wx + 6, wy + 8], fill=tuple(int(v * k) for v in wc))
            x += bw + int(rng.uniform(-6, 10))
        m = np.asarray(msk, np.float32)[..., None] / 255
        img = img * (1 - m) + np.asarray(lay, np.float32) * m
        img += cv2.GaussianBlur(np.asarray(lay, np.float32) * (np.asarray(lay, np.float32).max(2, keepdims=True) > 90), (0, 0), 5) * 0.5
    top = img[:hy].copy()
    refl = top[::-1][: H - hy]
    refl = cv2.GaussianBlur(refl, (0, 0), sigmaX=2.5, sigmaY=14) * 0.55
    depth = np.linspace(0, 1, H - hy)[:, None]
    rip = noise2d(rng, W, H - hy, 4, 8, sx=0.25, sy=6)
    img[hy:] = refl * (1 - 0.6 * depth[..., None]) * (0.75 + 0.5 * rip[..., None])
    img[hy - 1:hy + 2] *= 0.6
    return finish(img, dark=0.95, vig=0.5, seed=seed, name=name)


def dunes(name="dunas", seed=111):
    """dunas antes do sol nascer."""
    rng = np.random.default_rng(seed)
    img = vgrad([(0, (16, 16, 44)), (0.26, (48, 36, 84)), (0.46, (150, 74, 100)), (0.58, (238, 136, 96)), (0.66, (255, 196, 140)), (1, (60, 30, 30))])
    ys = np.linspace(0, 1, H)[:, None]
    st = np.zeros((H, W), np.float32)
    n = 380; xs = rng.integers(0, W, n); ysn = (rng.random(n) ** 2 * H * 0.30).astype(int)
    st[ysn, xs] = rng.random(n) ** 2 * 210
    img += (st + cv2.GaussianBlur(st, (0, 0), 1.0) * 2)[..., None]
    img += glow(W * 0.66, H * 0.665, 340, (255, 190, 120), 1.3) * 0.6
    cols = [(196, 110, 84), (150, 76, 68), (104, 50, 56), (64, 32, 44), (34, 18, 28), (14, 8, 14)]
    bases = [0.67, 0.73, 0.79, 0.85, 0.91, 0.98]; amps = [0.09, 0.14, 0.16, 0.17, 0.16, 0.12]
    yy = np.arange(H, dtype=np.float32)[:, None]
    for i, (c, b, a) in enumerate(zip(cols, bases, amps)):
        line = (b - a * (ridge(rng, W, 0.36, 5, 2) - 0.4)) * H
        m, col = silhouette(line, c)
        img = img * (1 - m) + col * m
        lit = np.clip(1 - (yy - line[None, :]) / (H * 0.02), 0, 1) * m[..., 0]
        img += lit[..., None] * np.array((90, 50, 26), np.float32) * (1 - i / 6)
        shade = np.clip((yy - line[None, :]) / (H * 0.12), 0, 1) * m[..., 0]
        img *= (1 - 0.30 * shade)[..., None]
    return finish(img, dark=0.84, vig=0.5, seed=seed, name=name)


if __name__ == "__main__":
    for f in (sea_sunrise, hills, light_rays, lake, city, dunes):
        print(f())
