"""Packaging helpers: T2 thumbnail prompt, title/hashtag file, asset QA checklist, pronoun lint."""
import re

TH_REF = {"CHAR-A": 1, "CHAR-B": 2, "CHAR-C": 5, "CHAR-D": 6}

def thumbnail(P):
    t = P["thumb"]
    return f'''You are the poster artist for a short film "{P["title_en"]}". Create 1 photorealistic vertical thumbnail image. Before the image write its file name on its own line as plain text.

REFERENCES (select and attach ONLY these pre-named assets already saved in this project): {t["refs"]}
Keep identity, face, hairstyle and wardrobe identical to the selected named references. Use the named location asset for the setting.

STYLE
Cinematic movie-poster still, photorealistic, shallow depth of field, strong focal point, faces clearly readable even at small size. {t["grade_line"]} No cartoon, illustration or 3D-render look.

TITLE TEXT (the only text allowed in the image)
Main title, exactly these Thai characters, spelled exactly, nothing added: "{P["title_th"]}"
Small subtitle under it, exactly: "{P["title_en"]}"
Title style: very large, bold, clean Thai display lettering with a thin dark outline and soft shadow, high contrast, placed inside the safe area (keep 8% margin from every edge), never covering faces. No other text, no numbers, no logos, no watermark, no signage.

IMAGE
T2_9x16_title: 9:16 cover for TikTok / Reels / Shorts. {t["composition"]} Title in the upper third, subtitle small beneath it. Keep the bottom 20% free of important content (app interface zone).

NEGATIVE: no extra text, no misspelled or garbled letters, no extra fingers, no face morphing, no brand marks, no watermark, {t["neg_extra"]}.

If the Thai title comes out misspelled, tell me. Mood line (not to be written in the image): {t["mood_th"]}
'''

def post(P):
    p = P["post"]
    o = [f"# {P['title_th']} ({P['title_en']}) — ชื่อคลิป แคปชั่น แฮชแท็ก\n", "## ชื่อคลิป (เลือก 1)"]
    o += [f"{i}. {x}" for i, x in enumerate(p["titles"], 1)]
    o += ["", "## แคปชั่น"] + ["> " + x for x in p["caption"]]
    o += ["", "## แฮชแท็ก (ชุดเต็ม)", p["hashtags_full"], "", "## ชุดสั้นสำหรับ TikTok (5 ตัว)", p["hashtags_short"], "",
          "## ข้อควรระวังตอนโพสต์"] + [f"- {x}" for x in p["cautions"]] + ["- กดติดป้ายเนื้อหาที่สร้างด้วย AI ในหน้าอัปโหลดของแพลตฟอร์ม"]
    return "\n".join(o) + "\n"

GENERIC = """# ด่านตรวจรูปอ้างอิง (Asset QA Gate) — {title}

เจนรูปตาม `_assets_master_prompt.txt` ให้ครบ แล้วไล่ตรวจก่อนเจนวิดีโอ scene แรก ถ้าไม่ผ่านให้เจนรูปนั้นใหม่

## เกณฑ์ผ่าน/ไม่ผ่าน
| ชนิดรูป | ต้องผ่านทุกข้อ |
|---|---|
| sheet (16:9) | 4 มุมเต็มตัว + 3 สีหน้า, ใบหน้าเดียวกันทุกช่อง, เสื้อผ้าและทรงผมเหมือนกัน, มือ 5 นิ้วปกติ, ไม่มีตัวหนังสือ |
| ref (9:16) | เต็มตัวหัวจรดเท้า ไม่ถูกตัด, ยืนหันหน้าตรง, พื้นหลังเทาเรียบ, หน้าตรงกับ sheet |
| lineup | ทุกคนเต็มตัว, สัดส่วนความสูงตามตาราง cast |
| location (9:16) | ไม่มีคน, ไม่มีตัวหนังสืออ่านออก, ของในฉากครบ, ภาพ variant มุมกล้องเหมือนต้นแบบ |
| prop sheet (16:9) | ของแต่ละชิ้นแยกกัน จำนวนครบ, ไม่มีแบรนด์/ตัวหนังสือ, ขนาดสมจริง |

## คำแก้เมื่อไม่ผ่าน (วางต่อท้ายคำสั่งเจนซ้ำ)
| อาการ | คำที่เพิ่ม |
|---|---|
| หน้าไม่ตรงกับ sheet | `Keep the face, hairstyle and wardrobe identical to the reference image. Do not change the identity.` |
| มีตัวหนังสือโผล่ | `Remove every letter, number, sign and logo. Replace any text area with plain blank surface.` |
| ภาพถูกตัด | `Full body from head to feet, with space above the head and below the feet.` |
| นิ้วหรือแขนผิดปกติ | `Natural hands with five fingers each, relaxed arms at the sides.` |
| ฉากมีคนโผล่ | `Empty location, no people, no figures, no reflections of people.` |
| มุมกล้อง variant เปลี่ยน | `Same camera position, same lens and same layout as the reference image; only the light and the stated details change.` |
| สไตล์เหมือนภาพวาด/3D | `Photorealistic photograph, natural skin texture, no illustration, no 3D-render look.` |

## ก่อนปล่อยไปเจนวิดีโอ
- [ ] รูปทุกใบในรายการด้านล่างผ่านครบ
- [ ] ตรวจว่า agent ตั้งชื่อและบันทึก asset ทุกใบในโปรเจกต์ตรงกับรายการด้านล่างทุกตัวอักษรแล้ว (เช่น `02_CHAR-A_ref`)
- [ ] หลังเจนแต่ละ scene ให้ agent แยกเฟรมสุดท้ายและตั้งชื่อในโปรเจกต์เป็น `S01_END`, `S02_END` … ไว้ให้ scene ถัดไปเลือกใช้
- [ ] เจนทดสอบ scene 01 ก่อน 1 ครั้ง ตรวจว่า agent เลือก asset ตรงตาม `[REFERENCE MAP]` ทุกใบ ถ้าเพี้ยนให้ตรวจชื่อ asset ก่อนแก้ prompt

"""

def qa(P):
    o = [GENERIC.format(title=f"{P['title_th']} ({P['title_en']})")]
    o += ["## ตัวละคร: จุดที่ต้องตรง", "| ตัวละคร | บทบาท | ความสูง | จุดสังเกตหลัก |", "|---|---|---|---|"]
    for c in P["cast"]:
        o.append(f"| {c['id']} | {c['role']} | {c['height']} cm | {c['asset']} |")
    o += ["", "## รายการตรวจทีละรูป", ""]
    k = 1
    for c in P["cast"]:
        o.append(f"- [ ] {k:02d}_{c['id']}_sheet — 4 มุม + 3 สีหน้า ({c['expr']})")
        o.append(f"- [ ] {k+1:02d}_{c['id']}_ref — เต็มตัว หน้าตรง ตรงกับ sheet → ใช้แนบเป็น {c['id']}")
        k += 2
    o.append(f"- [ ] {k:02d}_LINEUP_height — {P['lineup_heights']}"); k += 1
    for suf, text in P["asset_images"]:
        kind = "prop" if suf.startswith("PROP") else ("ref" if suf.endswith("_ref") else "location")
        if kind == "prop":
            short = "; ".join(text.split("scale):")[-1].split(";")[:3]).strip()[:170]
        else:
            short = text.split(".")[0][:160]
        slot = ""
        if P.get("prop_slots") and suf in P["prop_slots"]:
            slot = " → PROPS"
        o.append(f"- [ ] {k:02d}_{suf}{slot} — {kind}: {short}")
        k += 1
    return "\n".join(o) + "\n"

PRON = re.compile(r"\b(his|her|him|she|he|hers|himself|herself)\b", re.I)
def pronoun_lint(md_text):
    body = md_text[md_text.index("[SCENE 01"):] if "[SCENE 01" in md_text else md_text
    return [body[max(0, m.start()-45):m.end()+25].replace("\n", " ") for m in PRON.finditer(body)]


_TH_CONS = re.compile(r"[ก-ฮ]")

def hook_check(P):
    """Analyze 3-second TikTok/Reels hook and overall short-form pacing across all 15 scenes."""
    scenes = P["scenes"]
    s1 = scenes[0]
    s1_shots = s1["shots"]
    first_cut = s1_shots[0][1]
    first_cam = s1_shots[0][2].lower()

    first_dlg_at = None
    first_dlg_line = None
    first_dlg_spk = None
    for (a, b, cam, act, spk, line) in s1_shots:
        if spk and line:
            first_dlg_at = a
            first_dlg_line = line
            first_dlg_spk = spk
            break

    warnings = []
    tips = []
    score = 100

    # 1. First-3-seconds spoken hook
    if first_dlg_at is None:
        score -= 25
        warnings.append(("high", "Scene 01 ไม่มีบทพูดเลย — เสี่ยงคนไถฟีดผ่านใน 3 วิแรก"))
        tips.append("ใส่ประโยคเปิดปม/ความขัดแย้งใน Scene 01 ภายใน 1.50 วินาทีแรก")
    elif first_dlg_at > 2.20:
        score -= 18
        warnings.append(("high", f"Scene 01 ช็อตเปิดเงียบนาน {first_dlg_at:.2f}s (เกิน 2.20s) — เสี่ยงหลุดฟีดก่อนได้ยินบทพูดแรก"))
        tips.append(f"บีบช็อต 1 ของ Scene 01 ให้เหลือ ~1.20–1.50s เพื่อให้ประโยค \"{first_dlg_line}\" ดังขึ้นทันช่วง 3 วิแรก")
    elif first_dlg_at > 1.50:
        score -= 10
        warnings.append(("medium", f"Scene 01 บทพูดแรกเริ่มที่ {first_dlg_at:.2f}s (ช้ากว่าเป้า 1.50s สำหรับ TikTok/Reels)"))
        tips.append(f"ถ้าอยากดึงคนดูอยู่หมัด ลองย่นช็อตเปิดจาก {first_cut:.2f}s เหลือ ~1.20–1.50s ให้บทพูดแรกเข้าเร็วขึ้น")

    # 2. First shot visual pacing
    if first_cut > 2.20:
        score -= 8
        warnings.append(("medium", f"Scene 01 ช็อต 1 ยาว {first_cut:.2f}s — แนะนำตัดช็อตแรกให้ไม่เกิน 2.00s"))
    if ("wide" in first_cam) and (first_dlg_at is None or first_dlg_at >= 1.80):
        score -= 5
        warnings.append(("low", f"Scene 01 เปิดด้วย Wide shot แบบเงียบ {first_cut:.2f}s — บนจอมือถือ 9:16 ใบหน้าอาจเล็กไปในวิแรก"))
        tips.append("พิจารณาเปิดด้วย Close-up สีหน้า/เหตุการณ์ หรือให้บทพูดเริ่มคลอตั้งแต่ 1.20s")

    # 3. Across all scenes: pacing, speaking rate margin, long shots, silent scenes
    all_durs = []
    longest_shot = (0.0, 0, 0)
    max_rate = (0.0, 0, "")
    per_scene = []
    long_openings = []
    silent_scenes = []

    for sc in scenes:
        n = sc["num"]
        shots = sc["shots"]
        sc_first_dlg = None
        sc_max_rate = 0.0
        sc_longest = 0.0
        sc_dlg_count = 0
        for idx, (a, b, cam, act, spk, line) in enumerate(shots, 1):
            dur = b - a
            all_durs.append(dur)
            if dur > sc_longest:
                sc_longest = dur
            if dur > longest_shot[0]:
                longest_shot = (dur, n, idx)
            if spk and line:
                sc_dlg_count += 1
                if sc_first_dlg is None:
                    sc_first_dlg = a
                rate = len(_TH_CONS.findall(line)) / dur
                if rate > sc_max_rate:
                    sc_max_rate = rate
                if rate > max_rate[0]:
                    max_rate = (rate, n, line)
        if sc_dlg_count == 0:
            silent_scenes.append(n)
        if sc_first_dlg is not None and sc_first_dlg > 2.80 and n != 1:
            long_openings.append((n, sc_first_dlg))
        per_scene.append(dict(
            num=n,
            title=sc["title"],
            shots=len(shots),
            dlg_count=sc_dlg_count,
            first_dlg=sc_first_dlg,
            longest_shot=round(sc_longest, 2),
            max_rate=round(sc_max_rate, 1),
            beat=sc["beat"],
        ))

    avg_shot = sum(all_durs) / len(all_durs) if all_durs else 0.0
    if longest_shot[0] > 3.80:
        score -= 6
        warnings.append(("medium", f"Scene {longest_shot[1]:02d} ช็อต {longest_shot[2]} ยาว {longest_shot[0]:.2f}s (เกิน 3.80s) — เสี่ยงจังหวะเนือย"))
    if max_rate[0] > 8.5:
        score -= 5
        warnings.append(("low", f"Scene {max_rate[1]:02d} ความเร็วพูด {max_rate[0]:.1f} พยัญชนะ/วิ (ใกล้เพดาน 9.0): \"{max_rate[2]}\""))
        tips.append(f"เผื่อจังหวะลิปซิงก์ใน Scene {max_rate[1]:02d} โดยตัดคำฟุ่มเฟือย 1–2 คำ หรือขยายหน้าต่างช็อต +0.2s")
    if silent_scenes:
        warnings.append(("low", f"ฉากที่ไม่มีบทพูดเลย: {', '.join(f'S{x:02d}' for x in silent_scenes)} (เช็กว่าจงใจใช้ภาพเล่าเรื่อง)"))
    if long_openings:
        detail = ", ".join(f"S{n:02d} ({t:.2f}s)" for n, t in long_openings)
        warnings.append(("low", f"ฉากที่เปิดเงียบเกิน 2.80s: {detail} — ตรวจว่าจังหวะอารมณ์รับได้"))

    score = max(0, min(100, score))
    grade = "A" if score >= 90 else ("B" if score >= 75 else "C")
    return dict(
        score=score,
        grade=grade,
        first_cut=round(first_cut, 2),
        first_dlg_at=round(first_dlg_at, 2) if first_dlg_at is not None else None,
        first_dlg_spk=first_dlg_spk,
        first_dlg_line=first_dlg_line,
        avg_shot=round(avg_shot, 2),
        longest_shot=dict(dur=round(longest_shot[0], 2), scene=longest_shot[1], shot=longest_shot[2]),
        max_rate=dict(rate=round(max_rate[0], 1), scene=max_rate[1], line=max_rate[2]),
        warnings=warnings,
        tips=tips,
        per_scene=per_scene,
    )

def format_hook_cli(res):
    lines = [
        f"hook & retention: {res['score']}/100 (Grade {res['grade']}) | S01 first_cut={res['first_cut']:.2f}s, first_dialogue={res['first_dlg_at'] if res['first_dlg_at'] is not None else 'none'}s | avg_shot={res['avg_shot']:.2f}s | max_rate={res['max_rate']['rate']:.1f}/s (S{res['max_rate']['scene']:02d})"
    ]
    for sev, msg in res["warnings"]:
        tag = {"high": "!", "medium": "~", "low": "-"}[sev]
        lines.append(f"  [{tag}] {msg}")
    return "\n".join(lines)

