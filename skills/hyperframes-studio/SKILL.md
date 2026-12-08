---
name: hyperframes-studio
description: สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v12.0 True Cartography (แผนที่ GeoJSON 77 จังหวัดไทย + 10× Satellite Loupe + รถวิ่งตามเส้นทาง) + Animated SVG Forensic Cutaways (ผ่าตัดขยับจริง 30fps) + Real HD Motion Video B-Roll + 2.5D Depth-Mask Title + Apex Motion Collage พร้อมกฎเหล็ก 4 ขั้นตอนบังคับ (/plan → /teamwork → /create → /compact) และเช็กลิสต์ห้ามลืม 8 ข้อ Auto-Blocked ใน qa_checker.qa_pre_render() (จบคำถามปลายเปิดอย่างเดียว, ล็อกซับ bottom:355px, ซับไร้กล่อง 100% NO BOX/NO BORDER, อ้างอิงชื่อสำนักข่าว+.src-credit, ภาษาไทย 100%, ไร้ backdrop-filter/transition, กันป้ายแผนที่ตกขอบ+ซับสมดุล, รวมพื้นหลัง bg_master.mp4 1 แทร็ก) + ส่ง MP4 ขึ้นแชท Telegram + กล่อง Copy Title สั้นๆ & 5 Hashtags + เสียง 3.8 Flash TTS Puck v1beta temp=1 tempo=1.0 + Verbatim QC 10/10 ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, ส่ง /plan /teamwork /create /compact, หรือขอสร้างสารคดี/ข่าวสืบสวน
---
# HyperFrames Studio — v12.0 True Cartography + Animated SVG Cutaways + Real Video B-Roll + 2.5D Depth-Mask (Locked Rules)

กฎเหล็กถาวรสำหรับการผลิตวิดีโอสารคดีสืบสวน/ข่าวร้อน/ประวัติศาสตร์ 9:16 (30fps) ระดับสตูดิโอ **Vox / Johnny Harris / Kurzgesagt / MagnatesMedia** ที่ผสาน **4 เครื่องยนต์ใหม่ใน `v12_engine/`** เข้ากับ **6 ระบบ `v11_engine/`** และ **ลายเซ็นไวรัล EP.03** (ไฟล์กฎฉบับเต็มอยู่ที่ `references/VIDEO_PRODUCTION_RULES.md` และ `/home/antigravity/shc08032545/hyperframes-studio/VIDEO_PRODUCTION_RULES.md` • GitHub: `shc08032545/hyperframes-studio`)

---

## 🔒 เช็กลิสต์กฎเหล็กห้ามลืม 8 ข้อ (Auto-Blocked by `qa_checker.qa_pre_render()` — ต้องผ่าน `ok: true` ก่อนเรนเดอร์ทุกตอน!)
1. **จบด้วยคำถามปลายเปิดอย่างเดียว:** ห้ามพูดหรือขึ้นป้าย `"คอมเมนต์มาเลยครับ"`, `"พิมพ์ใต้คลิป"`, `"กดไลก์กดติดตาม"` เด็ดขาด (บล็อกอัตโนมัติทั้งใน `retention_physics.py` และ `qa_checker.py`)
2. **ล็อกซับ `bottom: 355px` คงที่ 100% ทุกเฟรม (ZERO JUMP):** ห้ามเขียน JS `.style.bottom`/`.style.top` เลื่อนซับลงล่าง ทุกแผนที่ GeoJSON และ SVG ผ่าตัดต้องจบสูงกว่า `y <= 1400px`
3. **อ้างอิงชื่อสำนักข่าวบน `.dossier` + ป้าย `.src-credit` ที่มาภาพทุกจุด:** ต้องระบุชื่อสำนักข่าว/หน่วยงานต้นทาง + วันที่จริงบนหัวแฟ้มข่าว (`📰 แหล่งข่าว: ข่าวสด • 5 ธ.ค. 2569`, `ที่มา: ไทยพีบีเอส`, `ภาพ: วิกิมีเดีย`) ห้ามใส่แค่คำกว้างๆ ลอยๆ
4. **100% ภาษาไทยบนหน้าจอ:** ห้ามหลุดคำอังกฤษ/อักษรย่อบนหน้าจอหรือ HUD (เช่น `SATELLITE INTEL`, `CORRIDOR DISTANCE`, `SAT ZOOM`, `V12 CUTAWAY`, `E-Waste`, `EEC`) — ใช้ภาษาไทยล้วน (`อีเวสต์`, `อีอีซี`, `ขยายดาวเทียม 10 เท่า`, `ระยะทางเส้นทาง`)
5. **ห้ามใช้ CSS ต้องห้าม:** ห้ามมี `backdrop-filter:` และ `transition:` (แม้แต่ `transition: none;`) ใน HTML/CSS — ใช้ GSAP timeline คุมทุกแอนิเมชันเท่านั้น
6. **ห้ามป้ายแผนที่ตกขอบ + ห้ามซับค้างคำเดียวโดดๆ:** ป้ายหมุดแผนที่ต้องหันเข้ากลางจอและเว้นขอบ `>= 88px` (กันโดนกล้อง 3D ซูมตัดขอบ) และแบ่งซับสมดุล `3–6` คำ/จอ ห้ามตัดทิ้งเศษ `1–2` คำโดดๆ
7. **บังคับผ่าน `qa_checker.qa_pre_render()` (`ok: true`, `issues: []`) + รวมพื้นหลังเป็น 1 แทร็ก `bg_master.mp4` (`<= 2 <video>`):** ห้ามเรนเดอร์ถ้ายังมี `issues` และห้ามใส่ `<video>` หลายตัวพร้อมกัน (แก้ encode ช้า 12× ชน timeout)
8. **ซับไตเติลไร้กล่อง 100% (NO BOX / NO BORDER / NO PILL — ล็อกถาวร EP.21+!):** ห้ามใส่พื้นหลังกล่อง (`background`) หรือกรอบ (`border`) รอบซับไตเติลเด็ดขาด — ใช้ตัวอักษรลอยคมๆ ขอบดำหนา (`-webkit-text-stroke` + `text-shadow` เงาดำชัด) สไตล์ลายเซ็นช่องเท่านั้น! (Auto-Blocked ใน `qa_checker.py`)

---

## 🚀 4 เครื่องยนต์ใหม่ใน `v12_engine/` (บังคับใช้ในทุกตอน EP.19+)
1. **🗺️ True Cartography 77 จังหวัดไทย (`v12_engine/cartography_pro.py` + `v12_engine/data/thailand_provinces.geojson`):**
   - ขอบเขต **77 จังหวัดไทยจริง (GeoJSON)** ซ้อนภาพดาวเทียม Esri ArcGIS ไร้ลายน้ำ (`World_Imagery` + `World_Dark_Gray_Base` + `World_Transportation`)
   - แว่นขยายดาวเทียม **ขยายดาวเทียม 10 เท่า (Z14)** + **รถ/หมุดวิ่งตามเส้นทางจริง (`getPointAtLength`)** + มิเตอร์ระยะทางสด (`top: 1310px`) + สเกลบาร์ (`y: 1365px`) + เข็มทิศ + กล้อง 3D แพน 3 จังหวะ (100% ภาษาไทย ไร้ `backdrop-filter` ป้ายหมุดเว้นขอบ `>= 88px` และทุก HUD จบสูงกว่า `y <= 1400px`)
2. **⚙️ Animated SVG Forensic Cutaways (`v12_engine/svg_explainer_engine.py`):**
   - แผนภาพผ่าตัดกลไกวิศวกรรม/ธรณีวิทยา **ขยับจริง 30fps** ภาษาไทย 100% (ทุกกล่องด้านล่างจบสูงกว่า `y <= 1400px` ไม่ชนซับล็อก `bottom: 355px`)
3. **🎥 Real HD Motion Video B-Roll (`v12_engine/video_broll_engine.py`):**
   - ดึงคลิปวิดีโอเคลื่อนไหว HD จริงจาก Wikimedia Commons Video (ฟรี ไร้ API Key) + ตรวจ Contact Strip ด้วยตาจริงกันคลิปมีป้ายภาษาอังกฤษ แปลงเป็น 9:16 30fps (`-g 15`) + PHash v2.0 `0%` ซ้ำ (รวมคลิปพื้นหลังทั้งหมดเป็น 1 แทร็ก `bg_master.mp4` ก่อนเรนเดอร์เพื่อ encode เร็วขึ้น 12×!)
4. **🎬 2.5D Depth-Mask Title (`v12_engine/depth_text_mask.py`):**
   - ใช้ `Depth-Anything-V2-Small` + OpenCV Guided Filter แยกฉากหน้าอัตโนมัติ ให้พาดหัวยักษ์ซ้อน **หลังวัตถุจริง** (ปล่องควัน, ตึก, คน, ภูเขา)

---

## 🧭 กฎเหล็ก 4 ขั้นตอนบังคับ (`/plan` → `/teamwork` → `/create` → `/compact`)

### 1️⃣ `/plan` — วางแผนการผลิต & ตรวจข้อเท็จจริงชั้นต้น (Pre-Production Gate)
- ตรวจ `EPISODE_TRACKER.md` ก่อนทุกครั้ง ห้ามทำหัวข้อซ้ำตอนเก่า
- ค้นข่าวจริงล่าสุดจากอย่างน้อย 2–3 แหล่งน่าเชื่อถือและเปิดอ่านเนื้อหาจริง (ห้ามเดาตัวเลข)
- **จำกัด 3 Killer Numbers เท่านั้น** ต่อคลิป
- วางโครงสร้าง **90–105 วินาที (ห้ามเกิน `118s`)**: `0–3 วิ` Shock Hook + **2.5D Depth-Mask Title** (ผ่าน `retention_physics.score_hook_ab()`) → Act 1–2 ปูเรื่อง + **แผนที่ GeoJSON 77 จังหวัด + แว่นขยาย 10 เท่า** → **Mid-Video `0.34s` Beat Drop + Impact Strobe `130px`** + **Animated SVG Cutaway** → Act 4–5 **Real HD Video B-Roll** + ต้นตอ + สรุป 3 ตัวเลข + **คำถามปลายเปิดชวนคิดอย่างเดียว**
- **🔒 กฎเหล็กตอนจบ (Pure Open-Ended Question Only):** ห้ามพูดหรือขึ้นป้าย `"คอมเมนต์มาเลยครับ"`, `"พิมพ์ใต้คลิป"`, `"กดไลก์กดติดตาม"` เด็ดขาด! (ผ่าน `retention_physics.simulate_retention_curve()` → `has_banned_outro_cta == False`)
- แจ้งแผนผลิตและรายชื่อทีม Agent ให้ผู้ใช้ทราบทันทีทาง Telegram

### 2️⃣ `/teamwork` — จัดหน้าที่ Multi-Agent ทำงานคู่ขนาน (Parallel Execution)
แบ่งงานชัดเจนด้วย `invoke_subagent` (`workspace: "inherit"`) ห้ามแก้ไฟล์ทับกัน:
- **🎙️ Agent #1 — Audio & Script Engineer:**
  - เขียนบทพากย์ **19 บรรทัด** (`~1,120–1,200` ตัวอักษรไทย เพื่อคุมความยาว **`88–104 วิ`**)
  - **Strict Audio Lock:** `SPOKEN_LINES` ต้องเป็นไทยล้วน 100% **ห้ามใส่เลขอารบิก / อักษรย่ออังกฤษ / เครื่องหมาย `ฯ`** (สะกดคำอ่านเต็ม เช่น `จีพีเอส`, `อาร์โอ`, `สองเท่าครึ่ง`)
  - **Pure Open-Ended Outro Lock:** บรรทัดสุดท้ายต้องเป็น **คำถามปลายเปิดอย่างเดียว** ห้ามพูด `"คอมเมนต์มาเลยครับ"` หรือคำชวนกดไลก์/กดติดตามเด็ดขาด!
  - เจนเสียง 1-Pass ด้วย **`google-genai` SDK (`v1beta`) • `gemini-3.8-flash-tts` • `Puck` • `temperature=1` • `## Transcript:\n...` • `tempo=1.0`** (ห้ามใช้ `rubberband`)
  - รัน Forced Alignment (`thai_word_align.py` + **`[ALIGN GUARD]`**) แบ่งซับสมดุล `3–6` คำ/จอ (ไม่มีเศษ 1 คำโดดๆ) ตัดช็อตเร็ว **`1.8–3.5 วิ/ช็อต`** (`32–40` คัต)
  - มาสเตอร์ **`-14 LUFS`** พร้อม **Beat Drop `0.34 วิ`** ก่อนจุดหักมุม + 12 SFX • **Verbatim Audio QC ≥ `9/10`** (`leak: false`) ทั้งเสียงดิบและมาสเตอร์
- **🗺️ Agent #2 — Cartography, Cutaway & B-Roll Engineer:**
  - ตั้งค่า `hyperframes.json` (`0.10.15`, `30fps`, `1080×1920`) และ `package.json`
  - สร้างแผนที่ **True Cartography GeoJSON 77 จังหวัด + ขยายดาวเทียม 10 เท่า** (`v12_engine/cartography_pro.py` — ไทย 100%, ไร้ `backdrop-filter`, ป้ายหมุดเว้นขอบ `>= 88px`)
  - สร้าง **Animated SVG Forensic Cutaway** 1–2 ฉาก (`v12_engine/svg_explainer_engine.py`, ไทย 100%, จบสูงกว่า `y <= 1400px`)
  - ดึง **Real HD Video B-Roll** 3–5 คลิป (`v12_engine/video_broll_engine.py`) + ตรวจ Contact Strip ด้วย `view_file` + ภาพข่าว/สถานที่จริงสดใหม่ 25+ ภาพ ตรวจ **PHash v2.0 (`duplicate_count == 0`)**
  - สร้าง **2.5D Depth-Mask Title** (`v12_engine/depth_text_mask.py`) + **3D Parallax 30fps** 8–10 ช็อต (`v11_engine/depth_parallax_3d.py`) ไร้ป้ายต่างประเทศกวนตา
- **🎬 Lead Producer (Main Agent):**
  - ประกอบ v12.0 Motion Collage, รวมคลิปพื้นหลังเป็น 1 แทร็ก `bg_master.mp4`, **ซับไตเติลไร้กล่องลอยขอบดำหนาที่ `bottom: 355px`**, **บังคับรัน `qa_checker.qa_pre_render()` ผ่าน `ok: true` (`issues: []`) ครบ 8 ข้อ**, ตรวจ Contact Sheet 8 เฟรม & ปก A/B ด้วยตาจริง, เรนเดอร์ 30fps, Cinema Color Grading, Final QA และส่งมอบงาน

### 3️⃣ `/create` — ประกอบงาน เรนเดอร์ ตรวจ QA และส่งมอบครบชุด
1. **🔥 กฎเหล็ก Motion & FX (ห้ามทำภาพนิ่งลอยๆ เรียบๆ เด็ดขาด!):**
   - **🗺️ v12.0 Core Visuals:** แผนที่ GeoJSON 77 จังหวัด + ขยายดาวเทียม 10 เท่า (≥ 1 ฉาก), Animated SVG Cutaway ขยับจริง (≥ 1 ฉาก), Real HD Video B-Roll เคลื่อนไหวจริง (≥ 2 ช็อต), 2.5D Depth-Mask Title (≥ 1 ฉาก)
   - **✂️ Cutout Collage:** แฟ้มข่าว `.dossier` (ระบุชื่อสำนักข่าว+วันที่จริง) + ไฮไลต์เหลือง `.hl-bar` (≥ 4 จุด) + โพลาลอยด์แปะเทป `.polaroid` + `.tape` + `.boil` (`0.16s`, ≥ 6 ใบ) + ป้ายที่มา `.src-credit` ทุกจุด + แถบสแกน `.xray-bar` (≥ 2 จุด)
   - **⚡ Dynamic Impact FX:** `filmBurn()` (5–7 ครั้ง) + `impactStrobe()` พาดหัวยักษ์ `130px` 2 ครั้ง (รวม Beat Drop) + `camShake()` + Zoom-Whip Transitions
   - **🔤 Kinetic Text Motion:** `rollCounter()` 3 จุด + กราฟแท่งเปรียบเทียบ + `.stamp-red` + การ์ดสรุป 3 ตัวเลข + **ฉากจบการ์ด 2 มุมมอง + แถบคำถามปลายเปิด (ห้ามใส่ปุ่ม CTA "คอมเมนต์มาเลย!" เด็ดขาด!)**
   - **🛡️ Blocking Pre-Render QA Gate (8 ข้อครบ 100%):** ต้องผ่าน **`qa_checker.qa_pre_render()` (`ok: true`, `issues: []`)** + **`hyperframes lint: 0 errors, 0 warnings`** รวมกฎ **ซับไร้กล่อง 100% (NO BOX / NO BORDER)** ก่อนเรนเดอร์!
2. **👁️ Visual QA Gate (ก่อนเรนเดอร์):**
   - สร้าง Cover A/B + ตรวจกรอบ `3:4 Safe Zone` ด้วย `view_file`
   - ถ่าย **Contact Sheet 8 เฟรม** (`hyperframes snapshot --at ... --no-end`) เปิดตรวจด้วย `view_file` เก็บแก้จุดซ้อน/รูป Loupe/คำอังกฤษ/ป้ายแผนที่ตกขอบ/ซับไร้กล่องล็อก `bottom: 355px`/ป้ายอ้างอิงสำนักข่าวทุกเฟรมก่อนเรนเดอร์
3. **🎞️ Safe Chunk Render & Cinema Grade:**
   - หั่น `bg_master.mp4` เป็นช่วงย่อย (`~11.75 วิ`, `352` เฟรม/ช่วง) เรนเดอร์ทีละ 1 Chunk ด้วย `-f 30 -w 1 -q draft --video-frame-format=jpg --low-memory-mode --experimental-fast-capture=false` → ต่อไฟล์ + สลับเสียง `master_epXX.wav`
   - เกรดสี `investigative_dark` (`-preset veryfast -crf 23`, ฝังปก A `attached_pic=1`) → บีบ **`< 45 MB`**
   - ผ่าน **`qa_checker.qa_post_render()` (`ok: true`, `decode_errors: 0`)** + **Final MP4 Verbatim Audio QC ≥ `9/10`** + แตกภาพ 4 เฟรมตรวจด้วย `view_file`
4. **📦 กฎเหล็กการส่งมอบ (Mandatory Delivery Format):**
   - อัปโหลด MP4 + ปก A ขึ้น **Google Drive** (`gdrive mutate upload --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) + สร้าง URL Artifacts
   - **ส่งไฟล์วิดีโอ MP4 ขึ้นแชท Telegram โดยตรงด้วย `--video <final_mp4>` ทุกตอน!**
   - **ส่งกล่อง Copy สำเร็จรูป (` ``` `)** ที่มี **Title สั้นๆ กระชับ** + **Hashtags 5 ตัวเป๊ะ** (แยกให้ครบ 3 กล่อง: กล่องรวม Title+5 Hashtags, กล่อง Title อย่างเดียว, กล่อง 5 Hashtags อย่างเดียว)
   - แนบเตือนเปิดป้าย **AI-generated content**

### 4️⃣ `/compact` — ปิดจ็อบ อัปเดตฐานข้อมูล และเคลียร์ความจำ
- รัน `fresh_footage_engine.rebuild_registry_v2()` อัปเดต **PHash Registry v2.0**
- อัปเดต [EPISODE_TRACKER.md](/home/antigravity/shc08032545/hyperframes-studio/EPISODE_TRACKER.md) + Push GitHub `shc08032545/hyperframes-studio`
- สรุปรายงานแบบกระชับ (ตัวเลข QA + ลิงก์ไฟล์หลัก) เพื่อประหยัดบริบท
- เปิด **Telegram Direct Relay** รอคำสั่งถัดไป (2 รอบ × 10 นาที หยุดอัตโนมัติเมื่อครบ 20 นาทีไม่มีข้อความ)