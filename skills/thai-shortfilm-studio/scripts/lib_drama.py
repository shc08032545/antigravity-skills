# Shared builder for 15 x 10.00s drama packs (story md + master asset prompt)
import re, sys

COLS = re.compile(r"[ก-ฮ]")
A, B, C, D = "CHAR-A", "CHAR-B", "CHAR-C", "CHAR-D"
REF = {A: "@Image1", B: "@Image2", C: "@Image5", D: "@Image6"}

def fmt(t):
    return f"{t:.2f}"

def verify(P):
    problems = 0
    for sc in P["scenes"]:
        t = 0.0
        for (a, b, cam, act, spk, line) in sc["shots"]:
            if abs(a - t) > 1e-6:
                print(f"S{sc['num']}: gap/overlap at {t} -> {a}"); problems += 1
            if b <= a:
                print(f"S{sc['num']}: bad shot {a}-{b}"); problems += 1
            t = b
            if line:
                rate = len(COLS.findall(line)) / (b - a)
                if rate > 9.0 or (b - a) < 1.2:
                    print(f"S{sc['num']}: dense/short {line} rate={rate:.1f} win={b-a:.1f}"); problems += 1
                if spk not in sc["chars"]:
                    print(f"S{sc['num']}: speaker {spk} not in cast"); problems += 1
        if abs(t - 10.0) > 1e-6:
            print(f"S{sc['num']}: total {t}"); problems += 1
        if sc["shots"][-1][4]:
            print(f"S{sc['num']}: last shot has dialogue"); problems += 1
        if sc["shots"][-1][1] - sc["shots"][-1][0] < 0.5:
            print(f"S{sc['num']}: last shot < 0.5s"); problems += 1
        # one speaker per shot is structural; check consecutive speakers differ only if shots differ (fine)
    nums = [s["num"] for s in P["scenes"]]
    if nums != list(range(1, 16)):
        print("scene numbering problem"); problems += 1
    text = repr(P)
    return problems

def file_mode(P):
    """'file' (default): REFERENCE MAP names exact project file names, for agent tools such as Google Flow.
    'image': legacy fixed @ImageN slots."""
    return P.get("ref_mode", "file") == "file"

def char_file(P, cid):
    for i, c in enumerate(P["cast"]):
        if c["id"] == cid:
            return f"{2 * i + 2:02d}_{cid}_ref"
    return cid

def char_tag(P, cid):
    for c in P["cast"]:
        if c["id"] == cid and c.get("tag"):
            return " — " + c["tag"]
    return ""

def asset_file(P, suffix):
    k = len(P["cast"]) * 2 + 2
    for (suf, _t) in P["asset_images"]:
        if suf == suffix:
            return f"{k:02d}_{suf}"
        k += 1
    return suffix

def end_file(n):
    return f"S{n:02d}_END"

def ref_map_file(sc, P):
    n = sc["num"]
    L = []
    for ch in sc["chars"]:
        tag = char_tag(P, ch).lstrip(" —")
        tail = f" ({tag})" if tag else ""
        L.append(f'- {ch} -> "{char_file(P, ch)}"{tail}')
    L.append(f'- LOCATION -> "{P["scene_loc_file"][n]}" ({sc["loc"]}, empty set, no people)')
    for e in sc.get("extra_refs", []):
        L.append(f"- {e}")
    for suf, (_ref, desc) in P.get("prop_slots", {}).items():
        if suf in P["scene_props"].get(n, ""):
            L.append(f'- PROPS -> "{asset_file(P, suf)}" (prop sheet only, no people: {desc})')
    if n > 1:
        L.append(f'- PREVIOUS FRAME -> "{end_file(n-1)}" (saved last frame of scene {n-1:02d})')
    count = len(L)
    head = [f"Select and attach ONLY these {count} pre-named assets already saved in this project (pick each asset by its exact saved name; never attach *_sheet, *_LINEUP_height, or any unlisted asset):"]
    tail = ["Before generating, confirm the attached project assets match the exact names above. Each CHAR label uses strictly its own named asset—never swap, merge or reuse a face between characters. LOCATION, PROPS and PREVIOUS FRAME never define a character's face.",
            "If the tool's reference image limit is reached, drop PROPS first, then PREVIOUS FRAME; never drop any CHAR asset or LOCATION."]
    if n > 1:
        tail.append(sc["jump"] if sc.get("jump") else "The video starts continuing directly from PREVIOUS FRAME (same pose, light, colour grade and location state).")
    return head + L + tail

def render(sc, P):
    n = sc["num"]
    L = [f"[SCENE {n:02d} — {sc['title']}]", "", "[OUTPUT]", P["global"], "", "[REFERENCE MAP]"]
    if file_mode(P):
        L += ref_map_file(sc, P)
    else:
        for ch in sc["chars"]:
            L.append(f"{REF[ch]} = {ch}")
        L.append(f"@Image3 = {sc['loc']}")
        for e in sc.get("extra_refs", []):
            L.append(e)
        for e in P.get("prop_lines", {}).get(n, []):
            L.append(e)
        if n > 1:
            L.append(f"@Image4 = FINAL FRAME OF SCENE {n-1:02d}")
            L.append(sc["jump"] if sc.get("jump") else "The video starts continuing directly from @Image4 (same pose, light, colour grade and location state).")
    L += ["", "[COLOUR LOCK]", f"GRADE {P['grade_name']} — " + P["grade_text"], P["colour_lock"],
          "", "[LIGHT & LENS LOCK]", sc["light"], "LENS: " + P["lens"], P["screen_fn"](sc) if "screen_fn" in P else P["screen"],
          "", "[CONTINUITY STATE]"]
    L += sc["state"]
    L += P["lock_fn"](sc) if "lock_fn" in P else P["scene_locks"]
    if P.get("prop_lines", {}).get(n):
        L.append("Props match the attached prop sheet(s) exactly: same shape, colour and count in every shot.")
    L += [f"Emotional beat: {sc['beat']}.", "", "[STARTING STATE]", sc["start"], "", "[SHOT TIMELINE]"]
    for i, (a, b, cam, act, spk, line) in enumerate(sc["shots"], 1):
        L.append(f"SHOT {i} | {fmt(a)}-{fmt(b)}s")
        L.append(f"CAMERA: {cam}")
        L.append(f"ACTION: {act}")
        if spk:
            L.append(f"SPEAKER: {spk} (only visible speaker)")
            L.append(f'DIALOGUE: "{line}"')
        L.append("")
    L.append("[DIALOGUE TIMING]")
    for (a, b, cam, act, spk, line) in sc["shots"]:
        if spk:
            L.append(f'{fmt(a)}-{fmt(b)}s  {spk}: "{line}"')
    L.append("Dialogue lock: only these Thai lines, no added words, no paraphrase, no reorder, no overlap. Natural conversational Thai, perfect lip sync, speech fits inside its window.")
    if file_mode(P):
        if n < len(P["scenes"]):
            end_line = f'Final 0.5s: camera and actors settle, faces clearly visible, minimal motion blur. After generating this scene, extract its clean last frame and save/name it in this project as "{end_file(n)}" so Scene {n+1:02d} can select it as PREVIOUS FRAME.'
        else:
            end_line = "Final 0.5s: camera and actors settle, faces clearly visible, minimal motion blur for a clean ending hold."
    else:
        end_line = "Final 0.5s: camera and actors settle, faces clearly visible, minimal motion blur, so the last frame is clean for use as the next @Image4."
    L += ["", "[ENDING FRAME]", sc["ending"], end_line,
          "", "[AUDIO]",
          f"Dialogue and natural SFX only, NO MUSIC, NO NARRATION. Layers: {sc['sfx']}. Keep ambience below the dialogue.",
          "", "[DIRECTOR'S NOTE]", sc["note"], "", "[NEGATIVE]", P["neg_fn"](sc) if "neg_fn" in P else P["negative"]]
    text = "\n".join(L)
    if file_mode(P):
        text = (text.replace("the location is @Image3", "the setting comes from the LOCATION image")
                    .replace("@Image4", "PREVIOUS FRAME").replace("@Image3", "LOCATION"))
    return text

def master(P):
    lines = [f"[MASTER LOCK — {P['title_en']} / {P['title_th']}]",
             f"STYLE: {P['style']}",
             "CHARACTER LOCK: " + ", ".join(c["id"] for c in P["cast"]) + " match their references in every scene. No identity, face, hairstyle, wardrobe or accessory drift.",
             "COLOUR LOCK: " + P["colour_lock"].replace("\n", " "),
             f"ONE GRADE FOR ALL 15 SCENES: {P['grade_name']}. {P['grade_text']}",
             "TIME OF DAY: " + P["time_lock"],
             "LENS LOCK: " + P["lens"],
             "SCREEN DIRECTION: " + P["screen"]]
    lines += P["master_extra"]
    if P.get("prop_slots"):
        if file_mode(P):
            lines.append("PROP LOCK: prop sheets are attached only in the scenes that use them (" + "; ".join(asset_file(P, k) for k in P["prop_slots"]) + "). Props match their sheet exactly in every shot; a prop sheet never defines a character.")
        else:
            lines.append("PROP LOCK: prop sheets are attached in the scenes that use them (" + "; ".join(f"{v[0]} = {k}" for k,v in P["prop_slots"].items()) + "). Props match their sheet exactly in every shot.")
    lines += ["SOUND LOCK: " + P["sound_lock"],
              "DIALOGUE LOCK: only the written Thai lines, no added words, no paraphrase, no reorder, no overlap.",
              "SCREEN LOCK: " + P["screen_lock"],
              "NEGATIVE: " + P["negative"]]
    return "\n".join(lines)

def build_md(P, outpath):
    usage = (
        "วิธีใช้ (Google Flow / agent): 1) รันไฟล์ `_assets_master_prompt.txt` ให้ agent เจนรูปและตั้งชื่อ asset ทุกใบเก็บไว้ในโปรเจกต์ก่อน "
        "2) คัดลอกกล่อง scene ทีละกล่อง (1 กล่อง = 1 scene) ส่งให้ agent เลือก asset จากชื่อที่ตั้งไว้ตาม `[REFERENCE MAP]` และเซฟเฟรมสุดท้ายแต่ละ scene เป็น `S01_END`, `S02_END` …\n"
        if file_mode(P) else
        "วิธีใช้: คัดลอกทีละกล่อง (1 กล่อง = 1 scene ใช้ได้เดี่ยวๆ) แนบรูปอ้างอิงตาม REFERENCE MAP ของแต่ละ scene รูปอ้างอิงสร้างด้วยไฟล์ `_assets_master_prompt.txt` ที่มาคู่กัน\n"
    )
    out = [f"# {P['title_en']} ({P['title_th']}) — 15 scenes × 10.00s = 150 วินาที\n",
           P["intro"] + "\n",
           usage,
           "## 1. Story\n", f"**Genre:** {P['genre']}\n", f"**Logline:** {P['logline']}\n", f"**โครงเรื่อง:** {P['arc']}\n",
           "## 2. Production bible\n",
           "**ตัวละคร (ใช้สร้างรูปอ้างอิง ส่วนในกล่อง scene ไม่บรรยายลักษณะ):**\n",
           "| รหัส | บทบาท | วัยโดยประมาณ | นิสัย | " + ("ชื่อ asset ในโปรเจกต์" if file_mode(P) else "@Image") + " |", "|---|---|---|---|---|"]
    for c in P["cast"]:
        out.append(f"| {c['id']} | {c['role']} | {c['age']} | {c['trait']} | {char_file(P, c['id']) if file_mode(P) else REF[c['id']]} |")
    out += ["", "**สถานที่ (" + ("ชื่อ asset LOCATION" if file_mode(P) else "รูปอ้างอิง @Image3") + "):**\n"] + [f"- {x}" for x in P["loc_notes"]]
    out += ["", "**ตัวติดตามความต่อเนื่อง:**\n", "| Scene | สถานที่ | เวลา | ตัวละคร | อารมณ์ |", "|---|---|---|---|---|"]
    for sc in P["scenes"]:
        out.append(f"| {sc['num']:02d} | {sc['loc']} | {P['times'][sc['num']]} | {', '.join(sc['chars'])} | {sc['beat']} |")
    out += ["", "## 3. Master Lock (เก็บไว้ใช้กับทั้งโปรเจกต์)\n", "```", master(P), "```\n",
            "## 4. Dialogue sheet\n", "| Scene | ผู้พูด | เวลา | บทพูด |", "|---|---|---|---|"]
    for sc in P["scenes"]:
        for (a, b, cam, act, spk, line) in sc["shots"]:
            if spk:
                out.append(f"| {sc['num']:02d} | {spk} | {fmt(a)}-{fmt(b)}s | {line} |")
    if file_mode(P):
        out += ["", "## 5. ตาราง Asset → Scene (เลือกจาก asset ที่ตั้งชื่อไว้ในโปรเจกต์)\n", "| Scene | ตัวละคร | LOCATION | PROPS | PREVIOUS FRAME |", "|---|---|---|---|---|"]
        for sc in P["scenes"]:
            n = sc["num"]
            props = ", ".join(asset_file(P, k) for k in P.get("prop_slots", {}) if k in P["scene_props"].get(n, "")) or "—"
            out.append(f"| {n:02d} | {', '.join(char_file(P, c) for c in sc['chars'])} | {P['scene_loc_file'][n]} | {props} | {end_file(n-1) if n > 1 else '—'} |")
        out += ["", "หมายเหตุ (Google Flow / agent): ไฟล์ `_assets_master_prompt.txt` จะสั่งให้ agent ตั้งชื่อ asset ทุกใบไว้ในโปรเจกต์ทันทีหลังเจนเสร็จ (เช่น `02_CHAR-A_ref`, `10_LOC-1_GATE_NIGHT`) จากนั้นกล่อง scene จะสั่งให้ agent เลือกเฉพาะ asset ที่ตั้งชื่อไว้ตามตารางนี้ และเซฟเฟรมสุดท้ายแต่ละ scene เป็น `S01_END`, `S02_END` … ถ้าเครื่องมือจำกัดจำนวนรูป ให้ตัด PROPS ก่อน แล้วค่อยตัด PREVIOUS FRAME ห้ามตัดตัวละครหรือ LOCATION\n",
                "## 6. Scenes\n"]
    else:
        out += ["", "## 5. ตาราง Asset → Scene\n", "| Scene | ตัวละคร | @Image3 (ไฟล์ Location) | Prop sheet ที่แนบ (อยู่ใน REFERENCE MAP แล้ว) |", "|---|---|---|---|"]
        for sc in P["scenes"]:
            n = sc["num"]
            out.append(f"| {n:02d} | {', '.join(REF[c] + ' ' + c for c in sc['chars'])} | {P['scene_loc_file'][n]} | {P['scene_props'].get(n, '—')} |")
        out += ["", "หมายเหตุ: เครื่องมือวิดีโอจำกัดจำนวนรูปอ้างอิง ให้ใช้ตัวละครและ location เป็นหลัก ส่วน prop sheet มีบรรทัด @Image ระบุในกล่อง scene ที่ใช้ prop นั้นแล้ว ให้แนบรูป prop sheet ตามเลข @Image ที่เขียนไว้\n",
            "## 6. Scenes\n"]
    for sc in P["scenes"]:
        out += [f"### Scene {sc['num']:02d} — {sc['title']}\n", "```", render(sc, P), "```\n"]
    out += ["## 7. Checklist ตรวจทุก scene\n"] + [f"- {x}" for x in P["checklist"]] + [
            "- ปากตรงกับบทพูดไทย พูดทีละคน อยู่ในช่วงเวลา ไม่มีคำเกิน",
            ("- เฟรมสุดท้ายนิ่งและสะอาด ให้ agent แยกและตั้งชื่อเป็น SXX_END ใช้เป็น PREVIOUS FRAME ของ scene ถัดไป" if file_mode(P) else "- เฟรมสุดท้ายนิ่งและสะอาด ใช้เป็น @Image4 ของ scene ถัดไปได้"), "",
            "## 8. เคล็ดลับการทำงาน\n",
            ("- รัน `_assets_master_prompt.txt` ให้ agent เจนและตั้งชื่อ asset ครบทุกใบก่อน จากนั้นทำเรียง scene 01 → 15 ให้ agent เลือก asset ตามชื่อใน `[REFERENCE MAP]` และเซฟเฟรมสุดท้ายเป็น `S01_END`, `S02_END` …" if file_mode(P) else "- ทำเรียง 01 → 15 แล้วจับเฟรมสุดท้ายที่นิ่งเป็น @Image4 ทุกครั้ง scene ที่เปลี่ยนสถานที่/เวลา กล่องจะบอกให้ใช้ @Image4 เฉพาะหน้าตาและอารมณ์"),
            "- ถ้าโปรแกรมจำกัดความยาว prompt ให้ใส่ Master Lock เป็นคำสั่งโปรเจกต์ แล้วใช้เฉพาะ SHOT TIMELINE, DIALOGUE TIMING และ ENDING FRAME ในแต่ละ scene",
            "- ตอนตัดต่อ ใช้เกรดสี/LUT ค่าเดียวครอบทั้ง 15 คลิป",
            "- เสียงรอบข้างเป็นเสียงธรรมชาติจากคลิป ไม่ใส่เพลง", "",
            "## 9. จุดที่ผมเลือกเอง (แก้ได้)\n"] + [f"- {x}" for x in P["choices"]]
    open(outpath, "w", encoding="utf-8").write("\n".join(out) + "\n")

def build_assets(P, outpath):
    cast = P["cast"]
    fm = file_mode(P)
    T = []
    n_total = len(cast) * 2 + 1 + len(P["asset_images"])
    T.append(f'You are the art department for a short film called "{P["title_en"]}". Create the complete asset pack below: {n_total} photorealistic images, in the exact order listed.\n')
    if fm:
        T.append(
            "OUTPUT & NAMING RULES (IMPORTANT FOR GOOGLE FLOW / PROJECT LIBRARY)\n"
            "- Before each image, write its exact asset name on its own line as plain text (for example: 01_CHAR-A_sheet). Never put any text inside an image.\n"
            "- IMMEDIATELY after generating each image, save/rename that asset in this project using its EXACT asset name (e.g., 02_CHAR-A_ref, 10_LOC-1_GATE_NIGHT, 16_PROP-A_CAMP) with no extra words, prefixes or suffixes, so later video scenes can select it directly by name.\n"
            "- Aspect ratios: sheets 16:9, portraits and locations 9:16, prop sheets 16:9.\n"
            "- If you can only create a few images per reply, create and name them in order in batches and stop; continue when I reply \"ต่อ\". Never skip or reorder.\n"
            "- Where an image says USE REF, select and attach the named earlier project asset as the exact reference, keeping identity, layout and wardrobe identical.\n"
        )
    else:
        T.append("OUTPUT RULES\n- Before each image, write its file name on its own line as plain text (for example: 01_CHAR-A_sheet). Never put any text inside an image.\n- Aspect ratios: sheets 16:9, portraits and locations 9:16, prop sheets 16:9.\n- If you can only create a few images per reply, create them in order in batches and stop; continue when I reply \"ต่อ\". Never skip or reorder.\n- Where an image says USE REF, use the named earlier image as the exact reference, keeping identity, layout and wardrobe identical.\n")
    T.append("GLOBAL STYLE\nPhotorealistic, natural skin and material texture, realistic proportions, sharp focus. Film colour feel: " + P["asset_colour"] + "\nNEGATIVE (all images): no text, letters, numbers, signage, labels, logos, brand marks, watermarks, captions; no extra fingers or distorted hands; no face morphing; no cartoon, illustration or 3D-render look.\n")
    T.append("CAST (fixed identity and wardrobe for the whole film)")
    for c in cast:
        T.append(f"{c['id'][-1]}: {c['asset']}")
    T.append("")
    T.append("CHARACTER IMAGES\nSheet template: 16:9 turnaround sheet on a plain light-grey seamless background, even soft studio light. Top row four full-body views (front, three-quarter, side, back). Bottom row three head-and-shoulders portraits with three expressions. Identical face, hair, build and wardrobe in all views.\nRef template: 9:16 full-body portrait, standing relaxed facing the camera, arms at sides, neutral expression, plain light-grey seamless background, soft even light, 85mm look, full body from head to feet in frame.")
    k = 1
    refnums = {}
    num_to_name = {}
    sheet_names = []
    ref_names = []
    for c in cast:
        L = c["id"][-1]
        sname = f"{k:02d}_{c['id']}_sheet"
        rname = f"{k+1:02d}_{c['id']}_ref"
        num_to_name[f"{k:02d}"] = sname
        num_to_name[f"{k+1:02d}"] = rname
        sheet_names.append(sname)
        ref_names.append((rname, c["id"]))
        T.append(f"{sname}: sheet template for {L}. Expressions: {c['expr']}.")
        T.append(f"{rname}: ref template for {L}. USE REF {sname if fm else f'{k:02d}'}.")
        refnums[c["id"]] = k + 1
        k += 2
    lineup_name = f"{k:02d}_LINEUP_height"
    num_to_name[f"{k:02d}"] = lineup_name
    sheet_names.append(lineup_name)
    ref_list = ", ".join(rname for rname, _ in ref_names) if fm else ", ".join(f"{refnums[c['id']]:02d}" for c in cast)
    T.append(f"{lineup_name}: USE REF {ref_list}. 16:9 group line-up of {', '.join(c['id'][-1] for c in cast)} side by side facing the camera on a plain light-grey background, full bodies visible, plain unmarked height backdrop, relative heights exactly as in CAST ({P['lineup_heights']}).")
    k += 1
    T.append("")
    T.append("LOCATIONS AND PROPS")
    for blk in P["asset_blocks"]:
        T.append(blk)
    # asset_images: list of (name_suffix, text); numbering continues
    loc_names = []
    prop_names = []
    extra_ref_names = []
    for (suffix, text) in P["asset_images"]:
        aname = f"{k:02d}_{suffix}"
        num_to_name[f"{k:02d}"] = aname
        if suffix.startswith("PROP"):
            prop_names.append(aname)
        elif suffix.endswith("_ref"):
            extra_ref_names.append(aname)
        else:
            loc_names.append(aname)
        if fm:
            text = re.sub(r"USE REF (\d{2})\b", lambda m: f"USE REF {num_to_name.get(m.group(1), m.group(1))}", text)
        T.append(f"{aname}: {text}")
        k += 1
    total = k - 1
    T.append("")
    finals = ", ".join(f"{refnums[c['id']]:02d} = {c['id']}" for c in cast)
    extra = ""
    if P.get("prop_slots"):
        nums = {}
        kk = len(cast) * 2 + 2
        for (suffix, text) in P["asset_images"]:
            nums[suffix] = kk
            kk += 1
        extra = " Prop sheets: " + ", ".join(f"{nums[k]:02d} = {v[0]} ({k})" for k, v in P["prop_slots"].items() if k in nums) + "."
    if fm:
        char_map = ", ".join(f'"{rname}" (= {cid})' for rname, cid in ref_names)
        if extra_ref_names:
            char_map += "; extra looks: " + ", ".join(f'"{x}"' for x in extra_ref_names)
        T.append(
            f"POST-GENERATION NAMING & REGISTRATION (REQUIRED BEFORE VIDEO SCENES)\n"
            f"Once all {total} images are generated, make sure EVERY asset is saved and named in this project with its EXACT name above, then output a confirmation table listing all {total} saved project asset names:\n"
            f"- Character reference portraits (select ONLY these for video scenes): {char_map}.\n"
            f"- Turnaround & lineup sheets (QA only — DO NOT attach to video scenes): {', '.join(sheet_names)}.\n"
            f"- Locations: {', '.join(loc_names)}.\n"
            + (f"- Prop sheets: {', '.join(prop_names)}.\n" if prop_names else "")
            + "Next, I will send Scene 01 to Scene 15 one by one. For each scene, select and attach ONLY the exact pre-named assets listed in that scene's [REFERENCE MAP]."
        )
    else:
        T.append(f"When finished, output a numbered list of the {total} file names and mark the final @Image references: {finals}.{extra}")
    text = "\n".join(T) + "\n"
    open(outpath, "w", encoding="utf-8").write(text)
    return total


def attach_props(P, slots):
    """slots: {suffix: (@ImageN, short English item list)}; builds P['prop_lines'] from P['scene_props']."""
    P["prop_slots"] = slots
    P["prop_lines"] = {}
    for n, val in P["scene_props"].items():
        ls = []
        for suf, (ref, desc) in slots.items():
            if suf in val:
                ls.append(f"{ref} = PROP SHEET {suf} ({desc})")
        if ls:
            P["prop_lines"][n] = sorted(ls, key=lambda x: x[:9])
