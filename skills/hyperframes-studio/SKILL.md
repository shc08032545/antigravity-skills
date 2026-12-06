---
name: hyperframes-studio
description: สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v11.2 Apex Motion Collage + 3D Parallax Engine พร้อมกฎเหล็กการทำคลิป 4 ขั้นตอนบังคับ (/plan → /teamwork Multi-Agent คู่ขนาน → /create เรนเดอร์+ส่ง MP4 ขึ้นแชท Telegram + กล่อง Copy Title สั้นๆ & 5 Hashtags → /compact อัปเดต PHash v2.0 & Episode Tracker) ผสานลายเซ็นไวรัล EP.03 (Polaroid แปะเทป + แฟ้มข่าว .dossier ไฮไลต์เหลือง + .boil + filmBurn / impactStrobe / camShake / Zoom Whip + rollCounter + ซับเด้ง bottom:355px) เข้ากับ 6 ระบบ v11_engine/ + ล็อกเสียง google-genai SDK gemini-3.8-flash-tts Puck v1beta temp=1 tempo=1.0 + Verbatim Audio QC 10/10 ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, ส่ง /plan /teamwork /create /compact, หรือขอสร้างสารคดี/ข่าวสืบสวน
---
# HyperFrames Studio — v11.2 Apex Motion Collage + 3D Parallax Engine (Locked Rules)

กฎเหล็กถาวรสำหรับการผลิตวิดีโอสารคดีสืบสวน/ข่าวร้อน 9:16 (30fps) ระดับสตูดิโอ **Vox / Johnny Harris / MagnatesMedia / The Standard** ที่ผสาน **ลายเซ็นไวรัล EP.03 & EP.05** เข้ากับ **6 โมดูลอัปเกรดใน `/home/antigravity/shc08032545/hyperframes-studio/v11_engine/`** (ไฟล์กฎฉบับเต็มอยู่ที่ `/home/antigravity/shc08032545/hyperframes-studio/VIDEO_PRODUCTION_RULES.md`)

---

## 🧭 กฎเหล็ก 4 ขั้นตอนบังคับ (`/plan` → `/teamwork` → `/create` → `/compact`)

### 1️⃣ `/plan` — วางแผนการผลิต & ตรวจข้อเท็จจริงชั้นต้น (Pre-Production Gate)
- ตรวจ `EPISODE_TRACKER.md` ก่อนทุกครั้ง ห้ามทำหัวข้อซ้ำตอนเก่า
- ค้นข่าวจริงล่าสุดจากอย่างน้อย 2–3 แหล่งน่าเชื่อถือและเปิดอ่านเนื้อหาจริง (ห้ามเดาตัวเลข)
- **จำกัด 3 Killer Numbers เท่านั้น** ต่อคลิป
- วางโครงสร้าง **90–105 วินาที (ห้ามเกิน `118s`)**: `0–3 วิ` Shock Hook (ผ่าน `retention_physics.score_hook_ab()`) → Act 1–2 ปูเรื่อง+แผนที่ 3D → **Mid-Video `0.34s` Beat Drop + Impact Strobe `130px`** จุดหักมุม → Act 4–5 ต้นตอ + สรุป 3 ตัวเลข + **คำถาม 2 ขั้วปิดท้าย**
- แจ้งแผนผลิตและรายชื่อทีม Agent ให้ผู้ใช้ทราบทันทีทาง Telegram

### 2️⃣ `/teamwork` — จัดหน้าที่ Multi-Agent ทำงานคู่ขนาน (Parallel Execution)
แบ่งงานชัดเจนด้วย `invoke_subagent` (`workspace: "inherit"`) ห้ามแก้ไฟล์ทับกัน:
- **🎙️ Agent #1 — Audio & Script Engineer:**
  - เขียนบทพากย์ **19 บรรทัด** (`~1,120–1,200` ตัวอักษรไทย เพื่อคุมความยาว **`88–104 วิ`**)
  - **Strict Audio Lock:** `SPOKEN_LINES` ต้องเป็นไทยล้วน 100% **ห้ามใส่เลขอารบิก / อักษรย่ออังกฤษ / เครื่องหมาย `ฯ`** (สะกดคำอ่านเต็ม เช่น `จีพีเอส`, `อาร์โอ`, `สองเท่าครึ่ง`)
  - เจนเสียง 1-Pass ด้วย **`google-genai` SDK (`v1beta`) • `gemini-3.8-flash-tts` • `Puck` • `temperature=1` • `## Transcript:\n...` • `tempo=1.0`** (ห้ามใช้ `rubberband`)
  - รัน Forced Alignment (`thai_word_align.py` + **`[ALIGN GUARD]`**) ตัดช็อตเร็ว **`1.8–3.5 วิ/ช็อต`** (`32–40` คัต)
  - มาสเตอร์ **`-14 LUFS`** พร้อม **Beat Drop `0.34 วิ`** + 12 SFX • **Verbatim Audio QC ≥ `9/10`** (`leak: false`) ทั้งเสียงดิบและมาสเตอร์
- **🖼️ Agent #2 — Visuals, 3D Maps & Parallax Engineer:**
  - ตั้งค่า `hyperframes.json` (`0.10.15`, `30fps`, `1080×1920`) และ `package.json`
  - เก็บฟุตเทจสดใหม่ 30+ ภาพ และตรวจ **PHash Registry v2.0 (`fresh_footage_engine.check_freshness`) ให้ `duplicate_count == 0`** (ห้ามซ้ำข้ามตอนและห้ามซ้ำระหว่าง `stills/` กับ `wikimedia/`)
  - คัด **10–12 ภาพเด่น 9:16** (ไร้ป้ายข้อความภาษาต่างประเทศกวนตา) แปลงเป็นวิดีโอ **3D Parallax 30fps `1080×1920`** ด้วย `v11_engine/depth_parallax_3d.py` (`Depth-Anything-V2-Small`)
  - เรนเดอร์ **แผนที่ 3D Full-Bleed 3 ชุด** (`v10_engine/map_3d_engine.py`) ใช้กรอบแนวตั้ง 9:16 ให้หมุดทุกจุดอยู่กลางจอ `26%–74%`
- **🎬 Lead Producer (Main Agent):**
  - ประกอบ v11.1 Apex Motion Collage, ตรวจ Contact Sheet 8 เฟรม & ปก A/B ด้วยตาจริง, เรนเดอร์ 30fps, Cinema Color Grading, Final QA และส่งมอบงาน

### 3️⃣ `/create` — ประกอบงาน เรนเดอร์ ตรวจ QA และส่งมอบครบชุด
1. **🔥 กฎเหล็ก Motion & FX (ห้ามทำภาพนิ่งลอยๆ เรียบๆ เด็ดขาด!):**
   - **✂️ Cutout Collage:** แฟ้มข่าว `.dossier` + ไฮไลต์เหลือง `.hl-bar` (`scaleX: 0 -> 1`, ≥ 4 จุด) + โพลาลอยด์แปะเทป `.polaroid` + `.tape` + `.boil` (`0.16s`, ≥ 8 ใบ รวมคู่ซ้าย–ขวา) + แถบสแกน `.xray-bar` (≥ 2 จุด)
   - **⚡ Dynamic Impact FX:** `filmBurn()` (5–7 ครั้ง) + `impactStrobe()` พาดหัวยักษ์ `130px` 2 ครั้ง (รวมจุด Beat Drop) + `camShake()` + Zoom-Whip Transitions
   - **🔤 Kinetic Text Motion:** `rollCounter()` 3 จุด + กราฟแท่งเปรียบเทียบ + `.stamp-red` กระแทก + การ์ดสรุป 3 ตัวเลขเด้งทีละใบ + การ์ดถกเถียง 2 ฝ่าย + CTA เต้น + **ซับไทยเด้งคำต่อคำ (`bottom: 355px`, `margin: 0 9px`, ภาษาไทย 100%, ไม่มีแถบ HUD บน)**
   - **Lint Gate:** ทุก `<img src>` ห้ามซ้ำ + Google Fonts `Noto Sans Thai` + บีบ CSS 1 บรรทัด → **`hyperframes lint: 0 errors, 0 warnings`**
2. **👁️ Visual QA Gate (ก่อนเรนเดอร์):**
   - สร้าง Cover A/B + ตรวจกรอบ `3:4 Safe Zone` ด้วย `view_file`
   - ถ่าย **Contact Sheet 8 เฟรม** (`hyperframes snapshot --at ... --no-end`) เปิดตรวจด้วย `view_file` เก็บแก้จุดซ้อน/ป้ายต่างประเทศก่อนเรนเดอร์
3. **🎞️ Safe Chunk Render & Cinema Grade:**
   - เรนเดอร์ 30fps **ทีละ 1 Chunk (`22–23 วิ/คำสั่ง`)** ด้วย `-f 30 -w 1 -q standard --low-memory-mode --experimental-fast-capture=false` เพื่อไม่ติด timeout 10 นาที → ต่อไฟล์ + สลับเสียง `master_epXX.wav`
   - `cinema_color_grade.grade_final_master(..., preset="investigative_dark"|"breaking_news"|"historical_sepia"|"natural_doc", cover_jpg=cover_A)` → บีบ **`< 45 MB`** + ฝังปก A (`attached_pic=1`)
   - ผ่าน **`qa_checker.qa_post_render()` (`ok: true`, `decode_errors: 0`)** + **Final MP4 Verbatim Audio QC ≥ `9/10`** + แตกภาพ 3 เฟรมจาก MP4 ตัวจริงตรวจด้วย `view_file`
4. **📦 กฎเหล็กการส่งมอบ (Mandatory Delivery Format):**
   - อัปโหลด MP4 + ปก A ขึ้น **Google Drive** (`gdrive mutate upload --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) + สร้าง URL Artifacts
   - **ส่งไฟล์วิดีโอ MP4 ขึ้นแชท Telegram โดยตรงด้วย `--video <final_mp4>` ทุกตอน!**
   - **ส่งกล่อง Copy สำเร็จรูป (` ``` `)** ที่มี **Title สั้นๆ กระชับ** + **Hashtags 5 ตัวเป๊ะ** (แยกให้ครบ 3 กล่อง: กล่องรวม Title+5 Hashtags, กล่อง Title อย่างเดียว, กล่อง 5 Hashtags อย่างเดียว)
   - แนบเตือนเปิดป้าย **AI-generated content**

### 4️⃣ `/compact` — ปิดจ็อบ อัปเดตฐานข้อมูล และเคลียร์ความจำ
- รัน `fresh_footage_engine.rebuild_registry_v2()` อัปเดต **PHash Registry v2.0**
- อัปเดต [EPISODE_TRACKER.md](/home/antigravity/shc08032545/hyperframes-studio/EPISODE_TRACKER.md)
- สรุปรายงานแบบกระชับ (ตัวเลข QA + ลิงก์ไฟล์หลัก) เพื่อประหยัดบริบท
- เปิด **Telegram Direct Relay** รอคำสั่งถัดไป (2 รอบ × 10 นาที หยุดอัตโนมัติเมื่อครบ 20 นาทีไม่มีข้อความ)