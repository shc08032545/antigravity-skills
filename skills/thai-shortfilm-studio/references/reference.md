# Format spec

## กล่อง scene (ตัวสร้างทำให้เอง)
[OUTPUT] [REFERENCE MAP] [COLOUR LOCK] [LIGHT & LENS LOCK] [CONTINUITY STATE] [STARTING STATE] [SHOT TIMELINE] [DIALOGUE TIMING] [ENDING FRAME] (0.5s สุดท้ายนิ่ง) [AUDIO] [DIRECTOR'S NOTE] [NEGATIVE]

## REFERENCE MAP แบบชื่อ asset ในโปรเจกต์ (ค่าเริ่มต้น `ref_mode="file"` สำหรับ Google Flow / agent)
เวิร์กโฟลว์ 2 ขั้นเพื่อไม่ให้ agent แนบตัวละครผิด:
1. ใน `_assets_master_prompt.txt`: สั่งให้ agent เจนรูปแล้ว **ตั้งชื่อและบันทึกในโปรเจกต์ทันที** ด้วยชื่อตรงตามรายการ (เช่น `02_CHAR-A_ref`, `10_LOC-1_GATE_NIGHT`, `16_PROP-A_CAMP`) และแยกหมวดชัดเจนว่าห้ามเอา `*_sheet` หรือ `09_LINEUP_height` มาแนบในวิดีโอ
2. ในกล่อง scene (`[REFERENCE MAP]`): สั่งให้ agent **เลือกจาก asset ที่ตั้งชื่อไว้ในโปรเจกต์** ตามชื่อเป๊ะๆ:
   - CHAR-A -> `"02_CHAR-A_ref"`, CHAR-B -> `"04_CHAR-B_ref"`, CHAR-C -> `"06_CHAR-C_ref"`, CHAR-D -> `"08_CHAR-D_ref"` (ต่อท้ายด้วย `cast[].tag` สั้นๆ: เพศ วัย บทบาท ห้ามใส่ชุด/ทรงผม)
   - LOCATION -> ชื่อ asset จาก `scene_loc_file`, PROPS -> ชื่อ prop sheet จาก `scene_props`, PREVIOUS FRAME -> `"S(n-1)_END"` (หลังเจนแต่ละ scene ให้ agent แยกเฟรมสุดท้ายแล้วตั้งชื่อในโปรเจกต์เป็น `S01_END`, `S02_END` …)
   - บรรทัดหัวสั่งให้เลือกเฉพาะจำนวนรูปที่ระบุ + ห้ามแนบ `*_sheet`/`*_LINEUP_height` บรรทัดท้ายห้ามสลับหน้า และลำดับการตัดเมื่อเกินลิมิต: PROPS → PREVIOUS FRAME (ห้ามตัดตัวละคร/LOCATION)
   - jump text เขียน @Image3/@Image4 ได้ตามเดิม ตัวสร้างแปลงเป็น LOCATION / PREVIOUS FRAME ให้เอง

## เลข @Image (โหมดเดิม ตั้ง `P["ref_mode"]="image"` เมื่อใช้เครื่องมือที่แนบตามลำดับรูป)
@Image1=CHAR-A, @Image2=CHAR-B, @Image5=CHAR-C, @Image6=CHAR-D, @Image3=สถานที่ของ scene, @Image4=เฟรมสุดท้ายของ scene ก่อนหน้า (ถ้าสถานที่/เวลาเปลี่ยนใช้ jump text: ใช้ @Image4 เฉพาะอารมณ์และแสง)
@Image7 = ลุคที่สองของตัวละคร (extra_refs) หรือ prop sheet แรก ตาม `attach_props` (ถ้ามี extra_refs ให้เลื่อน prop ไป @Image8, 9)
รูปอ้างอิงสูงสุดต่อ scene ควรไม่เกิน 7 รูป

## กฎตัวตรวจ (verify + hook_check)
- ทุก scene 10.00 วินาที ช็อตต่อเนื่องไม่มีช่องว่าง
- ผู้พูดต้องอยู่ใน chars ของ scene พูดทีละคนต่อช็อต
- หน้าต่างบทพูด ≥ 1.2 วินาที และ ≤ 9 พยัญชนะไทย/วินาที (นับ [ก-ฮ])
- ช็อตสุดท้ายเงียบและยาว ≥ 0.5 วินาที
- เลข scene 1–15
- `hook_check` (TikTok/Reels Retention): แจ้งเตือนเมื่อ Scene 01 บทพูดแรกเริ่มช้ากว่า 1.50s (หรือช็อตแรกเงียบ/wide ยาว > 2.20s), ช็อตใดช็อตหนึ่งยาว > 3.80s, หรืออัตราพูด > 8.5 พยัญชนะ/วิ
- `make_dashboard.py`: สร้าง `<prefix>_dashboard.html` อัตโนมัติ รวมปุ่ม Copy ทีละฉาก, เช็กลิสต์ติ๊กสถานะ, และกราฟไทม์ไลน์ Hook 3 วิแรก

## คีย์ของไฟล์เรื่อง (P)
title_en, title_th, genre, intro, logline, arc, style, cast[{id,role,tag,age,trait,asset,expr,height}], ref_mode ("file" ค่าเริ่มต้น | "image"), lineup_heights, loc_notes[], times{n:str}, grade_name, grade_text, colour_lock, time_lock, lens, screen, master_extra[], scene_locks[], sound_lock, screen_lock, negative, global (หลังแปลงจาก global_), scene_loc_file{n:ไฟล์สถานที่}, scene_props{n:ไฟล์ prop}, checklist[], choices[], asset_colour, asset_blocks[] (SET-n), asset_images[(suffix,text)] (เลขเริ่มที่ 10), scenes (จาก scene(...)), และเพิ่ม screen_fn/lock_fn/neg_fn, attach_props(P, {suffix:(@ImageN, รายการของ)}), thumb{refs,grade_line,composition,neg_extra,mood_th}, post{titles,caption,hashtags_full,hashtags_short,cautions}

## scene(...) ฟิลด์
num, title, loc, chars[A..D], start, shots[(เริ่ม,จบ,camera,action,speaker|None,line|None)], ending, sfx, note, light, state[], beat, jump, extra_refs[]

## เลขรูปใน assets prompt
01–08 = ตัวละคร (sheet+ref ต่อคน) 09 = lineup 10+ = P["asset_images"] ตามลำดับ (ref ใช้เป็น @Image: 02=A 04=B 06=C 08=D)


# บทเรียนจากเรื่องที่ทำแล้ว
- **เจนเพี้ยนทั้งฉาก** มักเกิดจาก: lock ของฉากอื่นปนในกล่อง (ช่าง/รถ/ป้ายไฟในครัว) → ใช้ lock_fn/screen_fn/neg_fn กรองตามสถานที่ และตรวจรูป ref ก่อน (ใช้ asset QA checklist)
- **prop ไม่อยู่ใน reference map** → ใช้ attach_props ทุกเรื่อง
- **สรรพนามหลุด** ใน action เช่น "CHAR-C waves him" → แก้เป็นชื่อตัวละคร และรัน pronoun lint
- **บทพูดเร็วเกิน** → ขยายหน้าต่างหรือย่อประโยค ช็อตสุดท้ายต้องเหลือ ≥ 0.5 วินาที
- **จุดเฉพาะเรื่องที่ต้องล็อก**: ไฟ/พลังงานเปิด-ปิดตามลำดับ, ตะปู/ของที่ปรากฏทีหลังห้ามโผล่ก่อน, ลุคที่สองของตัวละคร (ตัวปลอมตัว) เป็น extra ref, รองเท้า/ของเล็กๆ ที่เป็นปมต้องเห็นทุกฉาก
- **เรื่องอ่อนไหว**: ปลาในภาพต้องปกติ ไม่แสดงผลตรวจ ไม่ชี้ผู้ร้าย; เรื่องคนเสียชีวิตจริงทำเป็นแรงบันดาลใจ
- **ตัวหนังสือไทยบน thumbnail** โมเดลมักสะกดเพี้ยน ให้ผู้ใช้ปรึกษากลับ ถ้าผิดเสนอใส่ title เองในแอปตัดต่อ
- **Suno** (ถ้าขอเพลง): Style ≤1000 ตัวอักษร, Exclude styles, structure tags, Variety 0, Weirdness 35–45, Style Influence 70–80
