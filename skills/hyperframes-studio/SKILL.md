---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v12.1 มาตรฐานเดียวกันทุกตอน (Single Source of Truth: v12_engine/episode_standard.py + True Cartography GeoJSON 77 จังหวัดไทย + 10× Satellite Loupe + Animated SVG Cutaways 30fps + Real HD Motion Video B-Roll + 2.5D Depth-Mask Title + Apex Motion Collage) พร้อมกฎเหล็ก 4 ขั้นตอนบังคับ (/plan → /teamwork → /create → /compact) และกฎเหล็กห้ามลืม 10 ข้อ Auto-Blocked ใน qa_checker.qa_pre_render() (จบคำถามปลายเปิดอย่างเดียว, ซับไร้กล่องขอบดำหนาวิ่งทีละคำ .sub-tok ล็อก bottom:355px, ไร้ Top HUD ลอย, อ้างอิงสำนักข่าว+.src-credit, ไทย 100%, ไร้ backdrop-filter/transition, ป้ายแผนที่ไม่ตกขอบ+ซับสมดุล, ตัดไว 2–3.8 วิ/ช็อต+PHash 0% ซ้ำ, รวม bg_master.mp4 1 แทร็ก) + เสียง 3.8 Flash TTS Puck v1beta temp=1 tempo=1.0 + Verbatim QC 10/10 + ส่ง MP4 เข้า Telegram + 3 กล่อง Copy ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, ส่ง /plan /teamwork /create /compact, หรือขอสร้างสารคดี/ข่าวสืบสวน'
---
# HyperFrames Studio — v12.1 Unified Broadcast Standard (Single Source of Truth: `v12_engine/episode_standard.py`)

กฎเหล็กถาวรสำหรับการผลิตวิดีโอสารคดีสืบสวน/ข่าวร้อน/ประวัติศาสตร์ 9:16 (30fps) ระดับสตูดิโอ **Vox / Johnny Harris / Kurzgesagt / MagnatesMedia** เพื่อให้ **ทุกตอนตั้งแต่ EP.21 เป็นต้นไปมีมาตรฐานภาพ เสียง ซับไตเติล และกราฟิกเหมือนกัน 100% ไม่เพี้ยนข้ามตอน** (ไฟล์กฎฉบับเต็ม: `references/VIDEO_PRODUCTION_RULES.md` และ `/home/antigravity/shc08032545/hyperframes-studio/VIDEO_PRODUCTION_RULES.md` • GitHub: `shc08032545/hyperframes-studio`)

---

## 🔒 กฎเหล็กห้ามลืม 10 ข้อ — มาตรฐานเดียวกันทุกตอน (Auto-Blocked ใน `qa_checker.qa_pre_render()`!)
> **⚠️ ห้ามเขียน CSS/JS ซับและ Collage ใหม่เองจากศูนย์!** ทุกสคริปต์ `build_epXX.py` ตั้งแต่ EP.21+ **ต้อง `import v12_engine.episode_standard`** เพื่อดึง `STANDARD_BASE_CSS`, `STANDARD_SUBTITLE_HTML`, `build_kinetic_subtitle_cues()`, `build_kinetic_subtitle_js()`, และ `STANDARD_RENDER_CONFIG` ไปใช้เหมือนกันทุกตอน!

1. **จบด้วยคำถามปลายเปิดอย่างเดียว:** ห้ามพูดหรือขึ้นป้าย `"คอมเมนต์มาเลยครับ"`, `"พิมพ์ใต้คลิป"`, `"กดไลก์กดติดตาม"` เด็ดขาด (บล็อกทั้งใน `retention_physics.py` และ `qa_checker.py`)
2. **ซับไตเติลไร้กล่อง 100% + ขอบดำหนา + ไฮไลต์วิ่งทีละคำ (`.sub-tok`):** ห้ามใส่ `background` หรือ `border` รอบซับเด็ดขาด! ใช้ตัวอักษรลอย `56px Prompt ExtraBold` ขอบดำหนา `-webkit-text-stroke: 11px` + `paint-order: stroke fill` + ไฮไลต์สว่างทีละคำ (`.sub-tok.on` + คำสำคัญสีทอง `.sub-tok.acc`) จาก `episode_standard.py`
3. **ล็อกตำแหน่งซับ `bottom: 355px` คงที่ 100% ทุกเฟรม (ZERO JUMP):** ห้ามเขียน JS `.style.bottom`/`.style.top` เลื่อนซับลงล่าง ทุกแผนที่ GeoJSON และ SVG ผ่าตัดต้องจบสูงกว่า `y <= 1400px`
4. **ห้ามมี Top HUD Bar ลอยด้านบน + อ้างอิงชื่อสำนักข่าวบน `.dossier` และ `.src-credit` ทุกจุด:** บล็อก `#scene-credit-pill` / `#top-hud` ด้านบนจอ — แสดงชื่อสำนักข่าว+วันที่บนหัวแฟ้ม `.dossier` และติด `.src-credit` ตรงมุม `.polaroid`/แผนที่/SVG (`y <= 1385px`)
5. **100% ภาษาไทยบนหน้าจอ (`stray_english: []`):** ห้ามหลุดคำอังกฤษหรืออักษรย่อบนจอ/HUD (`SATELLITE INTEL`, `CORRIDOR DISTANCE`, `vs`, `EEC`, `E-Waste`) — ใช้ไทยล้วน 100%
6. **ห้ามใช้ CSS ต้องห้าม:** ห้ามมี `backdrop-filter:`, `transition:` (แม้แต่ `transition: none;`), หรือ `z-index` ติดลบ
7. **ป้ายแผนที่หันเข้ากลางจอห่างขอบ `>= 88px` + แบ่งซับสมดุล `3–6` คำ/จอ:** ห้ามข้อความแผนที่ตกขอบตอนกล้อง 3D ซูม และห้ามตัดซับทิ้งเศษ 1 คำสั้นโดดๆ (`<= 5` ตัวอักษร)
8. **ตัดภาพไวตามคำพูด (`1.8–3.8 วิ/ช็อต`, ห้ามแช่เกิน `4.0 วิ`) + ไร้ภาพซ้ำข้ามตอน (`PHash v2.0 == 0`):** คลิปพื้นหลัง `bg_master.mp4` ต้องตัดเปลี่ยนจังหวะ `26–38` ช็อตตลอดเรื่อง (3D Parallax + Real HD B-Roll + ภาพข่าวสด Ken Burns) + มีครบทั้งแผนที่ 77 จังหวัด, ผ่าตัด SVG 30fps, 2.5D Depth-Mask, และกราฟ/ตัวเลขวิ่ง
9. **บังคับผ่าน `qa_checker.qa_pre_render()` (`ok: true`, `issues: []`) + รวมพื้นหลังเป็น 1 แทร็ก `bg_master.mp4` (`<= 2 <video>`):** หั่นพื้นหลังช่วงละ `11.75 วิ` (`-f 30 -w 1 -q draft --video-frame-format=jpg --low-memory-mode --experimental-fast-capture=false`) ก่อนเกรดสี `investigative_dark` (`-preset veryfast -crf 23`, `< 45 MB`, ฝังปก A `attached_pic=1`)
10. **เสียงและส่งมอบมาตรฐานเดียวทุกตอน:** `3.8 Flash TTS Puck` (`v1beta`, `temp=1`, `tempo=1.0`, NO rubberband) • `-14 LUFS` • Beat Drop `0.34 วิ` • Verbatim Audio QC ≥ `9/10` ทั้ง Raw / Master / Final MP4 • ปก A/B ฟอนต์ `Prompt-ExtraBold` อยู่ในกรอบ `3:4 Safe Zone` • ส่ง MP4 เข้าแชท Telegram + Drive + **3 กล่อง Copy (Title สั้น + 5 Hashtags)**!

---

## 🧭 โครงสร้าง 4 ขั้นตอนบังคับ (`/plan` → `/teamwork` → `/create` → `/compact`)

### 1️⃣ `/plan` — วางแผน & ตรวจข้อเท็จจริงชั้นต้น
- ตรวจ `EPISODE_TRACKER.md` ห้ามซ้ำตอนเก่า • อ่านข่าวจริงชั้นต้นอย่างน้อย 2–3 แหล่ง • ล็อก **3 Killer Numbers** • โครงสร้าง **90–105 วิ (ไม่เกิน 118s)** • ผ่าน `retention_physics.score_hook_ab()` + `simulate_retention_curve()` (`has_open_question_ending == True`, `has_banned_outro_cta == False`)

### 2️⃣ `/teamwork` — 2 Subagents ทำงานคู่ขนาน (`workspace: "inherit"`)
- **🎙️ Agent #1 (Audio & Script):** 19 บรรทัดไทยล้วน (ไร้เลขอารบิก/อังกฤษ/`ฯ` ใน `SPOKEN_LINES`) • จบคำถามปลายเปิดอย่างเดียว • `3.8 Flash TTS Puck` (`tempo=1.0`) • Forced Alignment ซับสมดุล `3–6` คำ (`0` orphans) • `-14 LUFS` + Beat Drop `0.34 วิ` + 12 SFX • Verbatim Audio QC ≥ `9/10` (Raw + Master)
- **🗺️ Agent #2 (Cartography, Cutaway & B-Roll):** แผนที่ GeoJSON 77 จังหวัด + ขยายดาวเทียม 10 เท่า (`cartography_pro.py`, ไทย 100%, ป้ายห่างขอบ `>= 88px`, `y <= 1365px`) • ผ่าตัด SVG 30fps (`y <= 1380px`, ไทย 100%) • Real HD Video B-Roll 4+ คลิป (ตรวจ Contact Strip ด้วยตาจริง 0 ป้ายอังกฤษ) + ภาพข่าวสด 20+ ภาพ (`PHash v2.0 == 0` ซ้ำ)
- **🎬 Lead Producer (Main Agent):** เจนภาพซีนีมา 8 ช็อตไร้ตัวหนังสือ → 3D Parallax 30fps + 2.5D Depth-Mask + Cover A/B (`Prompt-ExtraBold`, 3:4 Safe Zone ตรวจด้วย `view_file`) → รวม `bg_master.mp4` (`26–38` ช็อต, `<= 4.0s`/ช็อต) → ประกอบ `index.html` จาก **`v12_engine/episode_standard.py`**

### 3️⃣ `/create` — ผ่าน 10 กฎ QA Gate → ตรวจตาจริง → เรนเดอร์ปลอดภัย → ส่งมอบครบชุด
- รัน **`qa_checker.qa_pre_render()`** ต้องผ่าน **`ok: true`, `issues: []`, `warnings: []`, `lint_errors: 0`** ครบทั้ง 10 ข้อ!
- ถ่าย **Contact Sheet 8 เฟรม** ตรวจด้วย `view_file` (เช็กซับไร้กล่องวิ่งทีละคำที่ `bottom: 355px`, ไร้ Top HUD ลอย, แผนที่/SVG 100% ไทย, แฟ้มข่าวมีสำนักข่าว+วันที่, ไร้คำซ้อน)
- เรนเดอร์ทีละ Chunk (`~11.75 วิ`, `-w 1 -q draft --video-frame-format=jpg --low-memory-mode`) → ต่อไฟล์ + สลับเสียง `master_epXX.wav` → เกรดสี `investigative_dark` (`-preset veryfast -crf 23`, ฝังปก A `attached_pic=1`, `< 45 MB`)
- ผ่าน **`qa_checker.qa_post_render()`** (`decode_errors: 0`, `attached_pic: true`) + **Final MP4 Verbatim Audio QC ≥ `9/10`** + แตกภาพ 4 เฟรมตรวจด้วย `view_file`
- อัปโหลด Drive + URL Artifacts + **ส่ง MP4 เข้า Telegram (`--video`)** + **3 กล่อง Copy (Title สั้น + 5 Hashtags)** + เตือนป้าย **AI-generated content**

### 4️⃣ `/compact` — ปิดจ็อบ & อัปเดตฐานข้อมูล
- อัปเดต **PHash Registry v2.0** (`fresh_footage_engine.rebuild_registry_v2()`) + `EPISODE_TRACKER.md` + Push GitHub `shc08032545/hyperframes-studio`
- เปิด **Telegram Direct Relay** รอคำสั่งถัดไป (2 รอบ × 10 นาที หยุดอัตโนมัติเมื่อครบ 20 นาที)