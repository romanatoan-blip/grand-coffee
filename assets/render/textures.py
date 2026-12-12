"""Procedural top-surface textures for drink renders (latte art, crema, cocoa, matcha).

Pure numpy; returns float32 RGBA arrays (H, W, 4) in linear-ish sRGB values 0..1.
Used by render_drinks.py inside Blender's Python.
"""
import numpy as np

N = 1024


def _grid():
    lin = np.linspace(-1.0, 1.0, N, dtype=np.float32)
    x, y = np.meshgrid(lin, -lin)
    return x, y


def fbm(seed, octaves=5, base=6):
    rng = np.random.default_rng(seed)
    out = np.zeros((N, N), np.float32)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        res = base * 2 ** o
        g = rng.random((res + 1, res + 1)).astype(np.float32)
        # bilinear upscale
        t = np.linspace(0, res, N, dtype=np.float32)
        i = np.clip(t.astype(int), 0, res - 1)
        f = t - i
        f = f * f * (3 - 2 * f)
        a = g[i][:, i]
        b = g[i][:, i + 1]
        c = g[i + 1][:, i]
        d = g[i + 1][:, i + 1]
        fx = f[None, :]
        fy = f[:, None]
        v = (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
        out += v * amp
        total += amp
        amp *= 0.5
    return out / total


def smooth(edge0, edge1, v):
    t = np.clip((v - edge0) / (edge1 - edge0), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, m):
    a = np.asarray(a, np.float32)
    b = np.asarray(b, np.float32)
    return a * (1 - m[..., None]) + b * m[..., None]


def heart_sdf(x, y, cx, cy, s):
    # classic implicit heart, scaled; negative inside
    X = (x - cx) / s
    Y = (y - cy) / s + 0.25
    return (X ** 2 + Y ** 2 - 0.6) ** 3 - X ** 2 * Y ** 3


def ellipse(x, y, cx, cy, rx, ry):
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 - 1.0


def crema_base(seed, center, edge, speck=0.06):
    x, y = _grid()
    r = np.sqrt(x * x + y * y)
    n = fbm(seed, 6, 5)
    n2 = fbm(seed + 7, 4, 40)
    m = smooth(0.15, 1.0, r + (n - 0.5) * 0.35)
    col = mix(center, edge, m)
    col = col * (1 - speck + speck * 2 * n2[..., None])
    return col, x, y, r


def foam_white(seed):
    n = fbm(seed + 3, 5, 30)
    base = np.array([0.93, 0.89, 0.82], np.float32)
    return base[None, None, :] * (0.94 + 0.08 * n[..., None])


def warp(x, y, seed, amt=0.03):
    n1 = fbm(seed + 11, 4, 4) - 0.5
    n2 = fbm(seed + 13, 4, 4) - 0.5
    return x + n1 * amt * 2, y + n2 * amt * 2


def apply_mask(col, white, mask):
    return col * (1 - mask[..., None]) + white * mask[..., None]


def latte_tulip(seed=1, darker=False):
    center = (0.62, 0.40, 0.22) if not darker else (0.50, 0.30, 0.15)
    edge = (0.42, 0.24, 0.11) if not darker else (0.33, 0.18, 0.08)
    col, x, y, r = crema_base(seed, center, edge)
    wx, wy = warp(x, y, seed, 0.02)
    mask = np.zeros_like(x)
    # stacked tulip leaves, pushed through by a stem
    for i, (cy, rx, ry) in enumerate([(-0.38, 0.42, 0.22), (-0.06, 0.36, 0.18), (0.22, 0.28, 0.15), (0.45, 0.2, 0.12)]):
        e = ellipse(wx, wy, 0, cy, rx, ry)
        # crescent: subtract a slightly shifted ellipse to create layered leaves
        inner = ellipse(wx, wy, 0, cy + ry * 0.55, rx * 0.86, ry * 0.75)
        leaf = (1 - smooth(-0.08, 0.06, e)) * smooth(-0.08, 0.1, inner)
        if i == 3:
            leaf = 1 - smooth(-0.1, 0.06, e)
        mask = np.maximum(mask, leaf)
    stem = (1 - smooth(0.006, 0.016, np.abs(wx))) * (wy > -0.62) * (wy < 0.5)
    mask = np.clip(mask * (1 - stem * 0.95), 0, 1)
    ring = smooth(0.9, 0.97, r)  # thin white foam halo at rim
    mask = np.maximum(mask, ring * 0.85)
    col = apply_mask(col, foam_white(seed), mask)
    return col


def latte_heart(seed=2, size=0.42, darker=False, ring=True):
    center = (0.60, 0.38, 0.21) if not darker else (0.45, 0.26, 0.12)
    edge = (0.40, 0.22, 0.10) if not darker else (0.30, 0.16, 0.07)
    col, x, y, r = crema_base(seed, center, edge)
    wx, wy = warp(x, y, seed, 0.025)
    h = heart_sdf(wx, wy, 0, 0.02, size)
    mask = 1 - smooth(-0.004, 0.006, h)
    stem = (1 - smooth(0.005, 0.014, np.abs(wx))) * (wy < 0.05) * (wy > -size * 1.25)
    mask = np.clip(mask * (1 - stem), 0, 1)
    if ring:
        mask = np.maximum(mask, smooth(0.9, 0.97, r) * 0.8)
    return apply_mask(col, foam_white(seed), mask)


def latte_rosetta(seed=3):
    col, x, y, r = crema_base(seed, (0.58, 0.37, 0.2), (0.38, 0.21, 0.1))
    wx, wy = warp(x, y, seed, 0.015)
    mask = np.zeros_like(x)
    n = 9
    for i in range(n):
        t = i / (n - 1)
        cy = -0.55 + t * 0.95
        w = 0.55 * (1 - t) ** 0.7 + 0.12
        # chevron leaf
        d = wy - cy - 0.22 * (np.abs(wx) / w) ** 1.6
        leaf = (1 - smooth(0.0, 0.045, np.abs(d) - 0.02)) * (np.abs(wx) < w)
        leaf *= 1 - smooth(w - 0.08, w, np.abs(wx))
        mask = np.maximum(mask, leaf)
    stem = (1 - smooth(0.006, 0.014, np.abs(wx))) * (wy > -0.65) * (wy < 0.5)
    mask = np.clip(mask * (1 - stem), 0, 1)
    head = 1 - smooth(-0.05, 0.05, ellipse(wx, wy, 0, 0.5, 0.11, 0.09))
    mask = np.maximum(mask, head)
    mask = np.maximum(mask, smooth(0.9, 0.97, r) * 0.8)
    return apply_mask(col, foam_white(seed), mask)


def cappuccino_foam(seed=4):
    # dense white foam with a brown crema ring at the rim and a small brown heart
    x, y = _grid()
    r = np.sqrt(x * x + y * y)
    white = foam_white(seed)
    brown = np.array([0.52, 0.32, 0.17], np.float32)
    n = fbm(seed, 5, 6)
    ring = smooth(0.72, 0.9, r + (n - 0.5) * 0.18)
    col = white * (1 - ring[..., None]) + brown * ring[..., None]
    h = heart_sdf(x, y, 0, 0.0, 0.2)
    hm = (1 - smooth(-0.002, 0.004, h)) * 0.0
    return col


def raf_top(seed=5):
    x, y = _grid()
    r = np.sqrt(x * x + y * y)
    n = fbm(seed, 6, 3)
    base = mix((0.93, 0.85, 0.70), (0.86, 0.73, 0.55), smooth(0.2, 1.0, r + (n - 0.5) * 0.5))
    # gentle vanilla specks
    sp = fbm(seed + 9, 2, 140)
    speck = (sp > 0.78).astype(np.float32) * 0.25
    return base * (1 - speck[..., None])


def americano_crema(seed=6):
    col, x, y, r = crema_base(seed, (0.45, 0.26, 0.11), (0.22, 0.11, 0.05), speck=0.12)
    tiger = fbm(seed + 21, 3, 60)
    col = col * (0.9 + 0.2 * tiger[..., None])
    return col


def cocoa_top(seed=7):
    x, y = _grid()
    r = np.sqrt(x * x + y * y)
    n = fbm(seed, 6, 5)
    base = mix((0.36, 0.20, 0.12), (0.24, 0.12, 0.07), smooth(0.1, 1.0, r + (n - 0.5) * 0.4))
    dust = fbm(seed + 31, 2, 200)
    base = base * (0.85 + 0.25 * dust[..., None])
    return base


def matcha_top(seed=8):
    x, y = _grid()
    r = np.sqrt(x * x + y * y)
    n = fbm(seed, 6, 4)
    base = mix((0.55, 0.68, 0.30), (0.40, 0.52, 0.20), smooth(0.0, 1.0, r * 0.7 + n * 0.5))
    bub = fbm(seed + 41, 2, 160)
    base = base * (0.92 + 0.12 * bub[..., None])
    return base


def tea_top(seed=9):
    x, y = _grid()
    return np.ones((N, N, 3), np.float32) * np.array([0.55, 0.28, 0.08], np.float32)


GENERATORS = {
    "tulip": latte_tulip,
    "heart": latte_heart,
    "heart_dark": lambda: latte_heart(12, 0.34, darker=True),
    "rosetta": latte_rosetta,
    "cappuccino": cappuccino_foam,
    "raf": raf_top,
    "americano": americano_crema,
    "cocoa": cocoa_top,
    "matcha": matcha_top,
    "tea": tea_top,
}


def make(name):
    rgb = GENERATORS[name]()
    rgb = np.clip(rgb, 0, 1).astype(np.float32)
    rgba = np.concatenate([rgb, np.ones((N, N, 1), np.float32)], axis=2)
    return rgba
