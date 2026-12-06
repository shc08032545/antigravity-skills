# 🎬 HyperFrames Studio — กฎเหล็กการทำคลิป v11.2 (`/plan` → `/teamwork` → `/create` → `/compact`)

เอกสารกติกาถาวรสำหรับการผลิตสารคดีสืบสวน/ข่าวร้อน 9:16 (30fps) ด้วย **HyperFrames Studio v11.2 Apex Motion Collage + 3D Parallax** ที่ล็อกมาตรฐานไว้สำหรับทุกตอนและทุก Agent

---

## 🧭 โครงสร้าง 4 ขั้นตอนบังคับ (`/plan` → `/teamwork` → `/create` → `/compact`)

### 1. `/plan` — วางแผนการผลิต & ตรวจข้อเท็จจริงชั้นต้น (Pre-Production Gate)
1. **เช็กไม่ซ้ำ:** ตรวจ [EPISODE_TRACKER.md](./EPISODE_TRACKER.md) ก่อนทุกครั้ง ห้ามทำหัวข้อซ้ำตอนเก่า
2. **ข้อเท็จจริงชั้นต้น 100%:** ค้นข่าวจริงวันนี้/ล่าสุดจากแหล่งน่าเชื่อถืออย่างน้อย 2–3 แหล่ง (Thai PBS / The Active / NationTV / กรมโรงงานฯ / กรมควบคุมโรค ฯลฯ) และเปิดอ่านเนื้อหาจริงก่อนเขียนบท ห้ามเดาตัวเลข
3. **ล็อก 3 Killer Numbers เท่านั้น:** จำกัดตัวเลขหลักให้จำง่ายสูงสุด 3 ตัวเลขต่อคลิป (เช่น `2.5 เท่า`, `125 คน`, `94 ราย`)
4. **วางโครงสร้างเล่าเรื่อง 90–105 วินาที (ห้ามเกิน `118s`):**
   - `0–3 วิ` **Shock Hook** (ผ่าน `retention_physics.score_hook_ab()` ชนะชัดเจน)
   - **Act 1–2:** ปูเหตุการณ์ + หลักฐาน + แผนที่ 3D
   - **Mid-Video (`~45–55 วิ`):** **0.34s Beat Drop + Impact Strobe 130px** เฉลยจุดหักมุมใหญ่ที่สุด
   - **Act 4–5:** ต้นตอ + สรุป 3 ตัวเลข + **คำถาม 2 ขั้วปิดท้าย** กระตุ้นคอมเมนต์
5. **แจ้งแผนให้ผู้ใช้เห็นก่อนลุย** (สรุปหัวข้อ, 3 ตัวเลข, และรายชื่อทีม Agent)

---

### 2. `/teamwork` — จัดหน้าที่ Multi-Agent ทำงานคู่ขนาน (Parallel Execution)
แบ่งงานออกเป็น 3 บทบาทชัดเจน (ห้ามแก้ไขไฟล์ทับกันเด็ดขาด):
- **🎙️ Agent #1 — Audio & Script Engineer (`invoke_subagent`, `workspace: inherit`):**
  - เขียนบทพากย์ **19 บรรทัด** (`~1,120–1,200` ตัวอักษรไทย เพื่อคุมความยาว **`88–104 วิ`**)
  - **กฎเหล็กบทพากย์ (Strict Audio Lock):** ไทยล้วน 100%, **ห้ามใส่เลขอารบิก / อักษรย่ออังกฤษ / เครื่องหมาย `ฯ`** ใน `SPOKEN_LINES` (สะกดคำอ่านเต็ม เช่น `จีพีเอส`, `อาร์โอ`, `สองเท่าครึ่ง`)
  - เจนเสียง 1-Pass ด้วย **`google-genai` SDK (`v1beta`) • `gemini-3.8-flash-tts` • `Puck` • `temperature=1` • `tempo=1.0`** (ห้ามใช้ `rubberband`)
  - รัน Forced Alignment (`thai_word_align.py` + **`[ALIGN GUARD]`**) ตัดช็อตเร็ว **`1.8–3.5 วิ/ช็อต`** (`32–40` คัต)
  - มาสเตอร์เสียง **`-14 LUFS`** พร้อม **Beat Drop `0.34 วิ`** ก่อนจุดหักมุม + 12 SFX
  - **บังคับ Verbatim Audio QC ≥ `9/10`** (`prompt_leak_detected: false`) ทั้งเสียงดิบและเสียงมาสเตอร์
- **🖼️ Agent #2 — Visuals, 3D Maps & Parallax Engineer (`invoke_subagent`, `workspace: inherit`):**
  - ตั้งค่า `hyperframes.json` (`0.10.15`, `30fps`, `1080×1920`) และ `package.json`
  - เก็บฟุตเทจข่าว/สถานที่จริงสดใหม่ 30+ ภาพ และตรวจ **PHash Registry v2.0 (`fresh_footage_engine.check_freshness`) ให้ `duplicate_count == 0` ห้ามซ้ำข้ามตอนเด็ดขาด!**
  - คัด **10–12 ภาพเด่น** (จาก `generate_image` หรือภาพข่าวความละเอียดสูง 9:16 ที่ไม่มีป้ายข้อความต่างประเทศกวนตา) แยกโฟลเดอร์ `assets/stills/` ไม่ให้ซ้ำกับ `assets/wikimedia/`
  - แปลงทั้ง 10–12 ภาพเป็นวิดีโอ **3D Parallax 30fps `1080×1920`** ด้วย `v11_engine/depth_parallax_3d.py` (`Depth-Anything-V2-Small`, รันออฟไลน์ไร้โควต้า)
  - เรนเดอร์ **แผนที่ 3D Full-Bleed 3 ชุด** (`v10_engine/map_3d_engine.py`) ใช้ขอบเขตแนวตั้ง 9:16 ให้หมุดทุกจุดอยู่กลางจอ `26%–74%` ไม่ชนขอบ
- **🎬 Lead Producer (Main Agent — ผู้กำกับหลัก):**
  - คุมศิลป์ **v11.1 Apex Motion Collage**, ตรวจ Contact Sheet & ปก A/B ด้วยตาจริง, เรนเดอร์, เกรดสี, รัน Final QA และส่งมอบงาน

---

### 3. `/create` — ประกอบงาน เรนเดอร์ ตรวจ QA และส่งมอบครบชุด
1. **ประกอบ `index.html` แบบ v11.1 Apex Motion Collage (ห้ามทำภาพนิ่งลอยๆ เรียบๆ เด็ดขาด!):**
   - **✂️ Cutout Collage:** แฟ้มข่าวกระดาษ `.dossier` + ไฮไลต์เหลืองปาดทับ `.hl-bar` (≥ 4 จุด) + โพลาลอยด์แปะเทป `.polaroid` + `.tape` + `.boil` กระตุกทุก `0.16s` (≥ 8 ใบ รวมโพลาลอยด์คู่ซ้าย–ขวา) + แถบสแกน `.xray-bar` (≥ 2 จุด)
   - **⚡ Dynamic Impact FX:** `filmBurn()` แสงวาบเปลี่ยนองก์ (5–7 ครั้ง) + `impactStrobe()` พาดหัวยักษ์ `130px` กระแทกเต็มจอ 2 ครั้ง (รวมจุด Beat Drop) + `camShake()` + Zoom-Whip Transitions
   - **🔤 Kinetic Text Motion:** `rollCounter()` ตัวเลขวิ่งนับขึ้น 3 จุด + กราฟแท่งเปรียบเทียบวิ่งจริง + ตราประทับ `.stamp-red` กระแทก + การ์ดสรุป 3 ตัวเลขเด้งทีละใบ + การ์ดถกเถียง 2 ฝ่ายบินชนกัน + ปุ่ม CTA เต้น + **ซับไทยเด้งคำต่อคำ (`bottom: 355px`, `margin: 0 9px`, ภาษาไทย 100%, ไม่มีแถบ HUD ด้านบน)**
   - **Zero Duplicate `<img>` & Clean Lint:** ทุก `<img src>` ห้ามซ้ำ, CSS บีบ 1 บรรทัด + `<link>` Google Fonts `Noto Sans Thai` → **`hyperframes lint: 0 errors, 0 warnings`**
2. **สร้างปก A/B & ตรวจด้วยตาจริงก่อนเรนเดอร์ (Visual QA Gate):**
   - สร้าง Cover A/B + `cover_ab_safezone_preview.jpg` (ตรวจให้อยู่ในกรอบ 3:4 Safe Zone 100%)
   - ถ่าย **Contact Sheet 8 เฟรม** (`hyperframes snapshot --at ... --no-end`) เปิดดูด้วย `view_file` เช็กคำซ้อน, ป้ายภาษาต่างประเทศกวนตา, ตำแหน่งหมุดแผนที่ — เจอจุดบกพร่องแก้ทันทีก่อนเรนเดอร์!
3. **เรนเดอร์ 30fps แบบปลอดภัยทีละ 1 Chunk:**
   - แบ่งเรนเดอร์ทีละ `22–23 วิ/คำสั่ง` (`-f 30 -w 1 -q standard --low-memory-mode --experimental-fast-capture=false`) เพื่อไม่ชน timeout 10 นาทีและไม่ค้าง RAM
   - ต่อไฟล์ด้วย `ffmpeg -f concat` พร้อมสลับเสียงเป็น `master_epXX.wav` แบบไม่เสียคุณภาพ
4. **Cinema Color Grading + Final QA Gate:**
   - เกรดสีด้วย `cinema_color_grade.grade_final_master(..., preset="investigative_dark", cover_jpg=cover_A)` → บีบ **`< 45 MB`** + ฝังปก A (`attached_pic=1`)
   - รัน `qa_checker.qa_post_render()` (`ok: true`, `decode_errors: 0`, `attached_pic: true`, `duration <= 118s`)
   - รัน **Final MP4 Verbatim Audio QC ≥ `9/10`** (`leak: false`)
   - แตกภาพจาก MP4 ตัวจริง 3 เฟรมตรวจด้วย `view_file` ยืนยันสีและซับจริง
5. **กฎเหล็กการส่งมอบ (Mandatory Delivery Format):**
   - อัปโหลด MP4 + ปก A ขึ้น **Google Drive** (`gdrive mutate upload --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) + สร้าง URL Artifacts
   - **ส่งไฟล์วิดีโอ MP4 ขึ้นแชท Telegram โดยตรง (`--video <final_mp4>`)** ทุกตอน (ไฟล์ `< 45 MB` ส่งได้ทันที!)
   - **ส่งกล่อง Copy สำเร็จรูป (` ``` `)** บน Telegram โดยมี:
     - **Title สั้นๆ กระชับ กระตุ้นคลิก** (1 บรรทัด)
     - **Hashtags จำนวน 5 ตัวเป๊ะ** (เช่น `#กากอุตสาหกรรม #ปราจีนบุรี #สารพิษ #ข่าววันนี้ #สารคดีสืบสวน`)
     - จัดให้ครบทั้งกล่อง **Title + 5 Hashtags รวมกัน**, กล่อง **Title อย่างเดียว**, และกล่อง **5 Hashtags อย่างเดียว** เพื่อให้กด Copy 1-Tap ได้ทันที!
   - แนบคำเตือนเปิดป้าย **AI-generated content** ก่อนโพสต์

---

### 4. `/compact` — ปิดจ็อบ อัปเดตฐานข้อมูล และเคลียร์ความจำให้สะอาด
1. **อัปเดต PHash Registry v2.0:** รัน `fresh_footage_engine.rebuild_registry_v2()` บันทึกภาพ/คลิปทุกไฟล์ของตอนใหม่กันซ้ำในอนาคต
2. **อัปเดตทะเบียนตอน:** เพิ่มแถวตอนใหม่ใน [EPISODE_TRACKER.md](./EPISODE_TRACKER.md) พร้อมความยาว, เวอร์ชัน, เสียง, ปก
3. **สรุปกระชับ (Compact Report):** รายงานเฉพาะตัวเลขสำคัญ + ลิงก์ไฟล์หลัก (ไม่สรุปซ้ำยาวเกินจำเป็น) เพื่อประหยัดบริบทสำหรับการผลิตตอนถัดไป
4. **เปิด Telegram Direct Relay รอคำสั่งตอนต่อไป** (2 รอบ × 10 นาที หยุดอัตโนมัติเมื่อครบ 20 นาทีไม่มีข้อความ)
