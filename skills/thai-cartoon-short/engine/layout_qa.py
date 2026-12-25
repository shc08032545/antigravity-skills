#!/usr/bin/env python3
"""layout_qa.py — Automated overlap & clipping QA checker (inspired by givemotion check).
Inspects character head masks vs overlay cards/badges across all shots BEFORE full video render.
Usage: PYTHONPATH=<skill>/engine:<ep> python3 layout_qa.py <episode_dir>
"""
import json, os, sys
import numpy as np, cv2

sys.path.insert(0, os.path.abspath(sys.argv[1]))
from engine import SH, OVER, clamp, load, scales, T, S, frame
import shots

HEAD_PREFIXES = ("head_",)
BG_PREFIXES = ("bg_", "vig", "brand", "sim", "body_", "front_", "mouth_", "cat_")


def render_mask(n, M, alpha, z, cx, cy, par):
    if alpha <= 0.05:
        return None
    im, ox, oy = load(n)
    zp = 1 + (z - 1) * par
    cpx = 540 + (cx - 540) * par
    cpy = 960 + (cy - 960) * par
    cam = T(540, 960) @ S(zp) @ T(-cpx, -cpy)
    A = cam @ M @ S(1 / scales()[n]) @ T(ox, oy)
    h, w = im.shape[:2]
    pts = A @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1]], float)
    x0, x1 = max(0, int(pts[0].min()) - 1), min(1080, int(pts[0].max()) + 2)
    y0, y1 = max(0, int(pts[1].min()) - 1), min(1920, int(pts[1].max()) + 2)
    if x1 <= x0 or y1 <= y0:
        return None
    B = T(-x0, -y0) @ A
    a_ch = cv2.warpAffine(im[:, :, 3], B[:2], (x1 - x0, y1 - y0), flags=cv2.INTER_NEAREST)
    mask = np.zeros((1920, 1080), np.uint8)
    mask[y0:y1, x0:x1] = (a_ch > 40).astype(np.uint8)
    return mask, (pts[0].min(), pts[1].min(), pts[0].max(), pts[1].max())


def main():
    issues = []
    for idx, (a, b, fn) in enumerate(SH, 1):
        t = a + (b - a) * 0.8
        layers, (z, cx, cy) = fn(t - a, t, b - a)
        hw, hh = 540 / z, 960 / z
        cx, cy = clamp(cx, hw, 1080 - hw), clamp(cy, hh, 1920 - hh)

        head_mask = None
        head_area = 0
        overlays = []
        for n, M, al, par in layers:
            res = render_mask(n, M, al, z, cx, cy, par)
            if res is None:
                continue
            m, bbox = res
            if n.startswith(HEAD_PREFIXES):
                head_mask = m if head_mask is None else np.maximum(head_mask, m)
                head_area = int(head_mask.sum())
                if bbox[1] < 20:
                    issues.append(f"[WARN] {fn.__name__} (t={t:.1f}s): head top near/clipped edge y={bbox[1]:.0f}")
            elif not n.startswith(BG_PREFIXES):
                overlays.append((n, m, bbox))

        if head_mask is not None and head_area > 0:
            for n, m, bbox in overlays:
                inter = int((head_mask & m).sum())
                ratio = inter / head_area
                if ratio > 0.04:
                    issues.append(
                        f"[OVERLAP] {fn.__name__} (t={t:.1f}s): '{n}' overlaps character head by {ratio*100:.1f}%"
                    )
        # Check top-left brand badge (x:36..366, y:86..170) & bottom-left sim badge (x:48..278, y:1590..1654)
        for n, m, bbox in overlays:
            brand_hit = int(m[86:170, 36:366].sum())
            if brand_hit > 600:
                issues.append(f"[BADGE] {fn.__name__} (t={t:.1f}s): '{n}' overlaps top-left brand badge")
            sim_hit = int(m[1590:1654, 48:278].sum())
            if sim_hit > 600:
                issues.append(f"[BADGE] {fn.__name__} (t={t:.1f}s): '{n}' overlaps bottom-left sim badge")

    print(f"layout_qa checked {len(SH)} shots -> {len(issues)} issue(s)")
    for line in issues:
        print(" ", line)
    sys.exit(1 if any(i.startswith("[OVERLAP]") for i in issues) else 0)


if __name__ == "__main__":
    main()
