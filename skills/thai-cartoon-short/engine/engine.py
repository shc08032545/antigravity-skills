"""engine v3 — compositor: โหลดเลเยอร์ กล้อง ท่าตัวละคร ch/ch_lip (Rhubarb) + แมวส้ม cat() + boil() + ละอองฝุ่น + Crossfade + Squash/Stretch"""
import bisect, json, math, os, pathlib, numpy as np, cv2
cv2.setNumThreads(1)
FPS = 30
ENABLE_DUST = os.environ.get("ENABLE_DUST", "1") == "1"
TRANSITION_SEC = float(os.environ.get("TRANSITION_SEC", "0.10"))  # subtle 3-frame dissolve between shots

_sc = {}
def scales():
    if not _sc: _sc.update(json.load(open("art/scales.json")))
    return _sc

_c = {}
def load(n):
    if n not in _c:
        im = cv2.imread(f"art/{n}.png", cv2.IMREAD_UNCHANGED)
        if im is None:
            raise FileNotFoundError(f"Missing asset: art/{n}.png")
        if im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
        a = im[:, :, 3]; ys, xs = np.nonzero(a)
        if len(xs) == 0:
            _c[n] = (np.zeros((1, 1, 4), np.uint8), 0, 0)
        else:
            x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
            im = im[y0:y1, x0:x1].copy()
            im[:, :, :3] = (im[:, :, :3].astype(np.uint16) * im[:, :, 3:4] // 255).astype(np.uint8)
            _c[n] = (im, x0, y0)
    return _c[n]

def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], float)
def S(x, y=None): return np.diag([x, x if y is None else y, 1.0])
def Rz(d):
    a = math.radians(d); return np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]], float)

# layer = (name, M asset->world, alpha, parallax)
def L(n, x=0, y=0, s=1, rot=0, a=1, pv=(540, 960), par=1.0):
    return (n, T(pv[0] + x, pv[1] + y) @ Rz(rot) @ S(s) @ T(-pv[0], -pv[1]), a, par)

FEET = (542, 1755); NECK = (542, 690)

# ---- Rhubarb Lip Sync support
_LIP_CUES = []
_LIP_STARTS = []
def load_lipsync(path):
    global _LIP_CUES, _LIP_STARTS
    p = pathlib.Path(path)
    if p.exists():
        _LIP_CUES = json.loads(p.read_text(encoding="utf-8")).get("mouthCues", [])
        _LIP_STARTS = [c["start"] for c in _LIP_CUES]
    return len(_LIP_CUES)

def viseme_at(t):
    if not _LIP_CUES: return None
    idx = bisect.bisect_right(_LIP_STARTS, t) - 1
    if 0 <= idx < len(_LIP_CUES) and t <= _LIP_CUES[idx]["end"]:
        return _LIP_CUES[idx]["value"]
    return "X"

def ch(pose, mood, fx, fy, s, t, tilt=0.0, a=1.0, par=1.0, bounce=True, squash=0.0):
    """ลุงแดง (standard static mouth) with breathing, gentle head nod, blink & optional squash/stretch."""
    br = 1 + 0.006 * math.sin(2 * math.pi * t / 3.0) if bounce else 1
    sx = 1.0 + squash * 0.06
    sy = br * (1.0 - squash * 0.06)
    base = T(fx, fy) @ S(s)
    body = base @ S(sx, sy) @ T(-FEET[0], -FEET[1])
    dy = (NECK[1] - FEET[1]) * (sy - 1)
    nod = 1.2 * math.sin(2 * math.pi * t / 2.6)
    blink = (t % 3.1) > 2.96 and mood != "happy"
    hd = base @ T(NECK[0] - FEET[0], NECK[1] - FEET[1] + dy) @ Rz(tilt + nod) @ T(-NECK[0], -NECK[1])
    out = [(f"body_{pose}", body, a, par), (f"head_{mood}{'_b' if blink else ''}", hd, a, par)]
    if os.path.exists(f"art/front_{pose}.png"): out.append((f"front_{pose}", body, a, par))
    return out

def ch_lip(pose, mood, fx, fy, s, t, tilt=0.0, a=1.0, par=1.0, bounce=True, speak=True, squash=0.0, prop_layer=None):
    """ลุงแดง v3 with Rhubarb Lip Sync mouth overlay + optional prop sandwiched cleanly in hold_prop!"""
    br = 1 + 0.007 * math.sin(2 * math.pi * t / 2.8) if bounce else 1
    sx = 1.0 + squash * 0.06
    sy = br * (1.0 - squash * 0.06)
    base = T(fx, fy) @ S(s)
    body = base @ S(sx, sy) @ T(-FEET[0], -FEET[1])
    dy = (NECK[1] - FEET[1]) * (sy - 1)
    nod = 1.4 * math.sin(2 * math.pi * t / 2.4)
    blink = (t % 3.1) > 2.96 and mood != "happy"
    hd = base @ T(NECK[0] - FEET[0], NECK[1] - FEET[1] + dy) @ Rz(tilt + nod) @ T(-NECK[0], -NECK[1])
    out = [(f"body_{pose}", body, a, par), (f"head_{mood}{'_b' if blink else ''}", hd, a, par)]
    if speak:
        v = viseme_at(t)
        if v and os.path.exists(f"art/mouth_{v}.png") and not (mood == "o" and v == "X"):
            out.append((f"mouth_{v}", hd, a, par))
    if prop_layer is not None:
        out.append(prop_layer)
    if os.path.exists(f"art/front_{pose}.png"):
        out.append((f"front_{pose}", body, a, par))
    return out

def cat(mood, fx, fy, s, t, a=1.0, par=1.0, flip=False):
    """เจ้าส้ม (shop cat mascot) with cozy breathing & subtle sway; paws pivot at (300, 520)."""
    br = 1.0 + 0.012 * math.sin(2 * math.pi * t / 2.3)
    sway = 1.5 * math.sin(2 * math.pi * t / 3.1) if mood != "sleep" else 0.0
    M = T(fx, fy) @ Rz(sway) @ S(-s if flip else s, s * br) @ T(-300, -520)
    return [(f"cat_{mood}", M, a, par)]

def boil(base_name, t, hz=6.0):
    """6fps hand-drawn line boil alternating between Rough.js seed 0 and seed 1."""
    return f"{base_name}_{int(t * hz) % 2}"

def face_cam(fx, fy, s): return (fx, fy - (FEET[1] - 505) * s)
def clamp(x, a=0, b=1): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x): x = clamp(x); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def pop(n, u, at, x=0, y=0, s=1, pv=(540, 960), dur=.28, par=0.0, rot=0):
    if u < at: return []
    k = (u - at) / dur
    return [L(n, x, y, s * (0.55 + 0.45 * back(k)), rot, clamp(k * 2.5), pv, par)]
def mix(a, b, k): return a + (b - a) * k

SH = []
def shot(a, b):
    def deco(f): SH.append((a, b, f)); return f
    return deco
C = (540, 960)
OVER = [L("vig", par=0), L("brand", par=0), L("sim", par=0)]

# ---- Procedural sunlit warm dust motes (lightweight, zero extra assets)
_RNG = np.random.default_rng(2488)
_DUST = [(float(_RNG.uniform(40, 1040)), float(_RNG.uniform(180, 1650)), float(_RNG.uniform(2.5, 6.5)),
          float(_RNG.uniform(8, 22)), float(_RNG.uniform(0, 6.28)), float(_RNG.uniform(0.10, 0.24))) for _ in range(22)]

def _draw_dust(img, t):
    overlay = img.copy()
    for x0, y0, r, spd, ph, op in _DUST:
        x = int((x0 + 28 * math.sin(t * 0.45 + ph)) % 1080)
        y = int((y0 - t * spd) % 1720 + 100)
        cv2.circle(overlay, (x, y), int(r), (205, 240, 255), -1, lineType=cv2.LINE_AA)
    cv2.addWeighted(overlay, 0.22, img, 0.78, 0, dst=img)

def blit(dst, n, M, alpha, z, cx, cy, par):
    if alpha <= 0.004: return
    im, ox, oy = load(n); zp = 1 + (z - 1) * par; cpx = 540 + (cx - 540) * par; cpy = 960 + (cy - 960) * par
    cam = T(540, 960) @ S(zp) @ T(-cpx, -cpy)
    A = cam @ M @ S(1 / scales()[n]) @ T(ox, oy)
    h, w = im.shape[:2]; pts = A @ np.array([[0, w, w, 0], [0, 0, h, h], [1, 1, 1, 1]], float)
    x0 = max(0, int(pts[0].min()) - 1); x1 = min(1080, int(pts[0].max()) + 2)
    y0 = max(0, int(pts[1].min()) - 1); y1 = min(1920, int(pts[1].max()) + 2)
    if x1 <= x0 or y1 <= y0: return
    B = T(-x0, -y0) @ A
    src = cv2.warpAffine(im, B[:2], (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    if alpha < .999: src = cv2.convertScaleAbs(src, alpha=alpha)
    roi = dst[y0:y1, x0:x1]
    ia = cv2.cvtColor(255 - src[:, :, 3], cv2.COLOR_GRAY2BGR)
    dst[y0:y1, x0:x1] = cv2.add(src[:, :, :3], cv2.multiply(roi, ia, scale=1 / 255))

def _render_shot(idx, t, OVER):
    a, b, f = SH[idx]
    layers, (z, cx, cy) = f(max(0.0, t - a), t, max(1e-3, b - a))
    hw, hh = 540 / z, 960 / z; cx = clamp(cx, hw, 1080 - hw); cy = clamp(cy, hh, 1920 - hh)
    out = np.zeros((1920, 1080, 3), np.uint8)
    for n, M, al, par in layers: blit(out, n, M, al, z, cx, cy, par)
    return out

def frame(t, OVER, TOTAL):
    idx = len(SH) - 1
    for i, (a, b, f) in enumerate(SH):
        if a <= t < b:
            idx = i; break
    out = _render_shot(idx, t, OVER)
    # Smooth subtle dissolve across shot cuts (first TRANSITION_SEC of each new shot)
    a_cur = SH[idx][0]
    if TRANSITION_SEC > 0 and idx > 0 and (t - a_cur) < TRANSITION_SEC:
        k = eo((t - a_cur) / TRANSITION_SEC)
        prev = _render_shot(idx - 1, a_cur - 0.001, OVER)
        cv2.addWeighted(out, k, prev, 1.0 - k, 0, dst=out)
    if ENABLE_DUST:
        _draw_dust(out, t)
    for n, M, al, par in OVER:
        blit(out, n, M, al, 1.0, 540, 960, 0.0)
    if t > TOTAL - .4:
        out = cv2.convertScaleAbs(out, alpha=max(0.0, min(1.0, (TOTAL - t) / .4 * .5 + .5)))
    return out
