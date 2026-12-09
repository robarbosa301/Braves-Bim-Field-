"""Renderizador ortografico com z-buffer (numpy + PIL): sólidos sombreados, sem erros de profundidade."""
import math
import numpy as np
from PIL import Image

def _hex(c):
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) / 255.0

def render(items, azim=-55, elev=35, px=1400, ss=2, margin=0.04, luz=(0.45, -0.55, 0.7)):
    """items: lista de (face[(x,y,z)...], cor_hex). Retorna imagem PIL."""
    az, el = math.radians(azim), math.radians(elev)
    c = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])   # cena -> camera
    r = np.cross([0, 0, 1], c); r /= np.linalg.norm(r)
    u = np.cross(c, r)
    L = np.array(luz, float); L /= np.linalg.norm(L)
    tris, cols = [], []
    for face, cor in items:
        v = np.array(face, float)
        col = _hex(cor)
        for i in range(1, len(v) - 1):
            tris.append((v[0], v[i], v[i + 1])); cols.append(col)
    T = np.array(tris)                       # N,3,3
    C = np.array(cols)
    P = np.stack([T @ r, T @ u, T @ c], axis=-1)  # x,y,depth (larger = closer)
    xmin, xmax = P[..., 0].min(), P[..., 0].max(); ymin, ymax = P[..., 1].min(), P[..., 1].max()
    span = max(xmax - xmin, ymax - ymin)
    W = int(px * ss); Hh = int(W * (ymax - ymin) / (xmax - xmin) + 2 * margin * W)
    scale = W * (1 - 2 * margin) / (xmax - xmin)
    sx = (P[..., 0] - xmin) * scale + margin * W
    sy = Hh - ((P[..., 1] - ymin) * scale + margin * W)
    N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    ln = np.linalg.norm(N, axis=1); ln[ln == 0] = 1
    N = N / ln[:, None]
    facing = (N @ c)
    N = np.where(facing[:, None] < 0, -N, N)
    k = 0.52 + 0.48 * np.clip(np.abs(N @ L), 0, 1) * 1.0 + 0.08 * np.clip(N @ c, 0, 1)
    shade = np.clip(C * k[:, None], 0, 1)
    zbuf = np.full((Hh, W), -1e9); img = np.ones((Hh, W, 3))
    for i in range(len(T)):
        xs, ys, zs = sx[i], sy[i], P[i, :, 2]
        x0, x1 = int(max(0, math.floor(xs.min()))), int(min(W - 1, math.ceil(xs.max())))
        y0, y1 = int(max(0, math.floor(ys.min()))), int(min(Hh - 1, math.ceil(ys.max())))
        if x1 < x0 or y1 < y0: continue
        den = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
        if abs(den) < 1e-9: continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
        a = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / den
        b = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / den
        g = 1 - a - b
        m = (a >= -1e-6) & (b >= -1e-6) & (g >= -1e-6)
        if not m.any(): continue
        z = a * zs[0] + b * zs[1] + g * zs[2]
        sub = zbuf[y0:y1 + 1, x0:x1 + 1]
        upd = m & (z > sub)
        sub[upd] = z[upd]
        img[y0:y1 + 1, x0:x1 + 1][upd] = shade[i]
    # contorno: saltos de profundidade
    zb = zbuf.copy(); zb[zb < -1e8] = np.nan
    edge = np.zeros_like(zb, bool)
    dz = 0.04
    for ax_ in (0, 1):
        d = np.abs(np.diff(zb, axis=ax_))
        big = (d > dz) | (np.isnan(np.diff(zb, axis=ax_)) & False)
        if ax_ == 0: edge[:-1] |= big
        else: edge[:, :-1] |= big
    bg = (zbuf < -1e8)
    nb = np.zeros_like(bg)
    nb[:-1] |= bg[1:] != bg[:-1]; nb[:, :-1] |= bg[:, 1:] != bg[:, :-1]
    edge |= nb & ~bg
    img[edge] = img[edge] * 0.35
    out = Image.fromarray((img * 255).astype(np.uint8))
    return out.resize((W // ss, Hh // ss), Image.LANCZOS)
