"""cat.py — "เจ้าส้ม" แมวส้มประจำร้านชำลุงแดง (Easter Egg mascot • 4 moods: sit, curious, shock, sleep)
Canvas: 600x600, base/paws at (300, 520). Matches lung.py warm storybook ink palette.
"""
from lung import P, S, F, L, lg, clipped

CAT_DEFS = (
    '<defs>'
    + lg("fur", [(0, "#F5B05A"), (.6, "#E38B3A"), (1, "#C46A24")])
    + lg("fur_d", [(0, "#C46A24"), (1, "#9A4A18")])
    + '<radialGradient id="c_cheek"><stop offset="0" stop-color="#E4675A" stop-opacity=".42"/><stop offset="1" stop-color="#E4675A" stop-opacity="0"/></radialGradient>'
    + '</defs>'
)

CAT_MOODS = ["sit", "curious", "shock", "sleep"]


def _ears(perked=False):
    dy = -12 if perked else 0
    el = P(f"M208 {215+dy} L172 {120+dy} L256 {168+dy}Z", "url(#fur)", 5) + P(f"M206 {196+dy} L188 {144+dy} L240 {174+dy}Z", "#F6B5A8", 0)
    er = P(f"M392 {215+dy} L428 {120+dy} L344 {168+dy}Z", "url(#fur)", 5) + P(f"M394 {196+dy} L412 {144+dy} L360 {174+dy}Z", "#F6B5A8", 0)
    return el + er


def _head(mood="sit"):
    perked = mood in ("shock", "curious")
    rot = -8 if mood == "curious" else (0 if mood != "sleep" else 6)
    cy = 248 if mood != "sleep" else 365
    cx = 300 if mood != "sleep" else 225
    o = f'<g transform="translate({cx-300} {cy-248}) rotate({rot} 300 248)">'
    o += _ears(perked)
    # head oval
    o += P("M192 248 C192 174 238 148 300 148 C362 148 408 174 408 248 C408 310 364 336 300 336 C236 336 192 310 192 248Z", "url(#fur)", 5)
    # forehead tabby M stripes
    for d in ("M286 154 L290 194", "M300 150 L300 198", "M314 154 L310 194",
              "M198 228 L230 236", "M196 254 L228 256", "M402 228 L370 236", "M404 254 L372 256"):
        o += S(d, "#A64F1B", 6, .8)
    # cream muzzle & cheeks
    o += '<ellipse cx="300" cy="284" rx="52" ry="34" fill="#FFF4DC"/>'
    o += '<ellipse cx="234" cy="276" rx="22" ry="14" fill="url(#c_cheek)"/><ellipse cx="366" cy="276" rx="22" ry="14" fill="url(#c_cheek)"/>'
    # eyes
    if mood == "sleep":
        o += S("M238 248 Q256 262 274 248", L, 6) + S("M326 248 Q344 262 362 248", L, 6)
    elif mood == "shock":
        for ex in (254, 346):
            o += f'<circle cx="{ex}" cy="242" r="24" fill="#FFFDF6" stroke="{L}" stroke-width="5"/>'
            o += f'<circle cx="{ex}" cy="242" r="9" fill="#2A140A"/><circle cx="{ex-4}" cy="236" r="4" fill="#fff"/>'
    elif mood == "curious":
        for ex in (254, 346):
            o += f'<circle cx="{ex}" cy="242" r="21" fill="#FFFDF6" stroke="{L}" stroke-width="5"/>'
            o += f'<circle cx="{ex}" cy="233" r="11" fill="#3D2212"/><circle cx="{ex-4}" cy="228" r="4.5" fill="#fff"/>'
    else:  # sit
        for ex in (256, 344):
            o += f'<circle cx="{ex}" cy="244" r="18" fill="#3D2212"/><circle cx="{ex-5}" cy="238" r="6" fill="#fff"/><circle cx="{ex+4}" cy="248" r="2.5" fill="#fff"/>'
    # nose & mouth
    o += P("M291 272 L309 272 L300 284Z", "#D96A62", 2.5)
    if mood == "shock":
        o += '<ellipse cx="300" cy="302" rx="13" ry="15" fill="#6E251C" stroke="#4A2A1C" stroke-width="3.5"/>'
    else:
        o += S("M282 296 Q291 308 300 294 Q309 308 318 296", L, 4.5)
    # whiskers
    for y in (274, 288):
        o += S(f"M228 {y} L176 {y-6}", L, 3.2, .75) + S(f"M372 {y} L424 {y-6}", L, 3.2, .75)
    return o + '</g>'


def cat_svg(mood="sit"):
    o = '<ellipse cx="300" cy="524" rx="145" ry="24" fill="#2A160C" opacity=".32"/>'
    if mood == "sleep":
        # curled sleeping ginger loaf
        o += P("M170 480 C150 380 230 330 330 340 C430 350 470 420 440 492 C410 530 200 532 170 480Z", "url(#fur)", 5)
        for d in ("M300 345 C315 390 310 430 295 460", "M350 352 C368 395 362 435 346 468", "M396 376 C410 412 404 446 388 475"):
            o += S(d, "#A64F1B", 8, .75)
        # curled tail wrapping around
        o += P("M434 470 C470 490 450 528 370 526 C320 524 295 508 310 494 C330 480 390 498 418 478Z", "url(#fur_d)", 5)
        o += _head("sleep")
        return CAT_DEFS + o

    # tail behind body (puffed up when shocked!)
    if mood == "shock":
        o += P("M388 468 C465 445 495 360 468 295 C454 265 426 276 436 308 C452 355 432 414 380 436Z", "url(#fur)", 5)
    else:
        o += P("M382 478 C456 472 480 410 450 368 C436 348 412 362 426 384 C442 408 424 444 378 450Z", "url(#fur)", 5)

    # sitting body
    o += P("M212 330 C186 410 190 498 228 518 L372 518 C410 498 414 410 388 330 C358 312 242 312 212 330Z", "url(#fur)", 5)
    # cream chest patch
    o += P("M258 338 C246 400 250 472 276 502 L324 502 C350 472 354 400 342 338Z", "#FFF4DC", 0)
    # side stripes
    for d in ("M204 400 L238 408", "M200 442 L236 446", "M396 400 L362 408", "M400 442 L364 446"):
        o += S(d, "#A64F1B", 7, .75)
    # front paws
    for px in (264, 336):
        o += P(f"M{px-28} 516 C{px-32} 486 {px+32} 486 {px+28} 516 C{px+20} 526 {px-20} 526 {px-28} 516Z", "#FFF4DC", 4.5)
        o += S(f"M{px-8} 508 V520 M{px+8} 508 V520", L, 3, .7)
    # red collar & brass bell
    o += P("M238 324 Q300 350 362 324 L366 344 Q300 370 234 344Z", "#B52E22", 4)
    o += f'<circle cx="300" cy="358" r="14" fill="#E3A63B" stroke="{L}" stroke-width="3.5"/><circle cx="300" cy="362" r="3.5" fill="{L}"/>'
    o += _head(mood)
    return CAT_DEFS + o
