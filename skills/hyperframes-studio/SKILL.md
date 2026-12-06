---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v11.1 Apex Motion Collage + 3D Parallax Engine (ผสานลายเซ็นไวรัล EP.03: ภาพตัดแปะ Polaroid แปะเทป + แฟ้มข่าว .dossier ไฮไลต์เหลืองปาดทับ + Stop-Motion .boil + เอฟเฟกวูบวาบ filmBurn / impactStrobe / camShake / Zoom Whip + Text Motion ตัวเลขวิ่งนับขึ้น / Stamp กระแทก / ซับเด้งล่าง-กลางจอ bottom:355px เข้ากับ 6 ระบบอัปเกรด v11_engine/: 1. HyperFrames 0.10.15 • 2. stable-ts + PyThaiNLP ตัดไว 1.8–3.5 วิ/ช็อต • 3. PySceneDetect + PHash Registry v2.0 ฟุตเทจใหม่ 100% ห้ามซ้ำ • 4. MapLibre/3D Maps • 5. Depth-Anything-V2-Small 3D Parallax 30fps • 6. Cinema Color Grading • ล็อกเสียง google-genai SDK gemini-3.8-flash-tts Puck v1beta temp=1 tempo=1.0 + Verbatim Audio QC 10/10) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดี/เรื่องประวัติศาสตร์'
---
# HyperFrames Studio — v11.1 Apex Motion Collage + 3D Parallax Engine (Locked Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / MagnatesMedia / The Standard** ที่ผสาน **ลายเซ็นไวรัล EP.03 & EP.05 (Motion ภาพตัดแปะ + เอฟเฟกวูบวาบ + Kinetic Text Motion)** เข้ากับ **6 โมดูลอัปเกรดจริงใน `/home/antigravity/shc08032545/hyperframes-studio/v11_engine/`**

---

## 🔥 กฎเหล็ก Motion & FX (ห้ามทำภาพนิ่งลอยๆ เรียบๆ เด็ดขาด!)
1. **✂️ Motion ภาพตัดแปะ (Cutout Collage — ลายเซ็น EP.03):**
   - **แฟ้มข่าวกระดาษ `.dossier`** (`#f6f1e3`, ขอบแดงซ้าย) เด้งสไลด์เข้าพร้อม **เส้นไฮไลต์เหลือง `.hl-bar` ปาดทับข้อความสำคัญ (`scaleX: 0 -> 1`)** อย่างน้อย 3–4 จุดต่อตอน!
   - **ภาพโพลาลอยด์แปะเทป `.polaroid` + `.tape` + `.boil`** (Stop-Motion กระตุกนิดๆ ทุก `0.16s`) เด้งสไลด์เข้าจากซ้าย/ขวา (`back.out(1.7)`) ซ้อนบนฟุตเทจ/3D Parallax อย่างน้อย 6–8 ช็อตต่อตอน (รวมช็อตโพลาลอยด์คู่ซ้าย–ขวา)!
   - **แถบสแกนหลักฐาน `.xray-bar`** วิ่งกวาดบนช็อตเปิด Hook และช็อตเฉลยหลักฐานสำคัญ!
2. **⚡ เอฟเฟกวูบวาบ (Dynamic Impact & Transition FX):**
   - **`filmBurn(t, peak)`** แสงวาบ Light Leak สีส้มทองเปลี่ยนองก์ทุกจุดเปลี่ยน Act (5–7 ครั้ง/ตอน, ใช้ `immediateRender: false`)
   - **`impactStrobe(t, screenId, holdDur)`** ไฟกระพริบแดง–ขาว–ดำ + พาดหัวยักษ์ `130px` กระแทกเต็มจอ (`scale: 2.25 -> 1.0`) + `camShake(32)` ที่จุดหักมุมหลักและ **Mid-Video 0.34s Beat Drop**!
   - **`camShake(t, power)`** จอสั่นกระแทกทุกจังหวะเปิด Hook, ตราประทับลงจอ, และเฉลยตัวเลขสำคัญ
   - **Zoom-Whip Transitions** (`scale: 0.88 -> 1.0` เด้งเข้า / `1.0 -> 1.16` เหวี่ยงออก) แทนการเฟดเรียบๆ ระหว่าง Act!
3. **🔤 Kinetic Text Motion (ห้ามมีข้อความนิ่งแข็งบนจอ!):**
   - **ทุก Overlay (พาดหัว/การ์ด/ตราประทับ/ป้ายเตือน) ต้องมีแอนิเมชันเข้าทุกอัน** (`anim-pop`, `anim-stamp` กระแทก `scale: 2.1 -> 1.0`, `anim-stagger` เด้งทีละใบ, `anim-left`/`anim-right` การ์ดถกเถียงบินชนกัน + ปุ่ม CTA เต้น `scale: 1.0 <-> 1.07`)
   - **`rollCounter()` ตัวเลขวิ่งนับขึ้นจริง** บน 3 Killer Numbers (`0 -> 19`, `0 -> 379`, `0 -> 2,000,000`)!
   - **ซับไทยล่าง-กลางจอ (`bottom: 355px`) เด้งคำต่อคำ** (`transform: scale(1.16) translateY(-4px)` + ขอบดำหนา `-webkit-text-stroke: 10px`) พ้นปุ่ม TikTok 100%, 5–6 คำ/คิว, ภาษาไทย 100% บนจอ, ไม่มีแถบ HUD ด้านบน!

---

## 🚀 6 ระบบอัปเกรดหลักใน `v11_engine/` (ติดตั้งและทดสอบผ่านครบ 6/6)
1. **`HyperFrames 0.10.15` Core (`v11_engine/templates/hyperframes.json`):** `hyperframes lint: 0 errors, 0 warnings`
2. **`v11_engine/thai_word_align.py` (`stable-ts` + `PyThaiNLP`):** ซิงก์คำระดับมิลลิวินาที + ตัดช็อตเร็ว **`1.8–3.5 วิ/ช็อต`** (`26–36` ช็อตต่อตอน)
3. **`v11_engine/fresh_footage_engine.py` (`PySceneDetect` + `imagehash` PHash Registry v2.0 + Wikimedia Fetcher):** บังคับ **100% Fresh Footage Only (`duplicate_count == 0`)** ห้ามใช้ภาพ/คลิปซ้ำข้ามตอน!
4. **`v11_engine/maplibre_3d_engine.py` / `v10_engine/map_3d_engine.py`:** แผนที่ 3D เต็มจอพร้อมเส้นทางวิ่ง + หมุดเด้ง `back.out(2.0)`
5. **`v11_engine/depth_parallax_3d.py` (`Depth-Anything-V2-Small-hf`):** แปลงภาพนิ่ง 9:16 จาก `generate_image` เป็น **วิดีโอ 3D Parallax 30fps `1080×1920`**
6. **`v11_engine/cinema_color_grade.py`:** `grade_final_master(..., preset="investigative_dark"|"breaking_news"|"historical_sepia"|"natural_doc", cover_jpg=...)` คุมโทนสีภาพยนตร์ + บีบ `< 45 MB` + ฝังปก Cover A (`attached_pic=1`)

---

## 🔒 Strict Audio Lock (บังคับทุกตอน!)
- `google-genai` SDK (`v1beta`) • **`gemini-3.8-flash-tts`** • **`Puck`** • `temperature=1` • `## Transcript:\n<ไทยล้วนไร้เลขอารบิก/อักษรย่อ>` • **`tempo=1.0` ไม่ผ่าน `rubberband`** • `-14 LUFS` • **0.34s Mid-Video Beat Drop** • **Mandatory Verbatim Audio QC `>= 9/10`** ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์, และบนไฟล์ MP4 ตัวสุดท้าย!

## ขั้นตอนผลิต v11.1 (End-to-End Pipeline)
1. **Pre-Production Gate:** ตรวจข้อเท็จจริง + รัน `retention_physics.score_hook_ab()` + จำกัด 3 Killer Numbers
2. **Audio + Alignment:** เจนเสียง 1-Pass `3.8 Puck` (`tempo=1.0`, `85–102s`) → `verify_audio_qc` → `thai_word_align.align_thai_words_forced()` (พร้อม Guard fallback) → `prosody_choreo` → มาสเตอร์ `-14 LUFS` พร้อม `0.34s` Beat Drop + SFX → `verify_audio_qc`
3. **100% Fresh 3D Visuals:** สร้างภาพ 9:16 ใหม่ → แปลงเป็น 3D Parallax 30fps (`depth_parallax_3d`) + ภาพ/ฟุตเทจใหม่จาก Wikimedia/Stock + แผนที่ 3D → ผ่าน `fresh_footage_engine.check_freshness()` (`duplicates == 0`)
4. **Build Motion Collage + Visual QA:** ประกอบ `index.html` เต็มจอ 9:16 ครบ **Motion ภาพตัดแปะ + เอฟเฟกวูบวาบ + Kinetic Text Motion** → `hyperframes lint: 0 errors, 0 warnings` → ถ่าย Contact Sheet 8 เฟรม + ปก A/B ตรวจด้วยตาจริง
5. **Render + Cinema Grade + QA + Delivery:** เรนเดอร์ 30fps ทีละ 1 chunk (`v9_engine/render_safe.py`) → `cinema_color_grade.grade_final_master()` (`< 45 MB`, `cover_jpg`) → `qa_checker.qa_post_render()` (`ok: true`, `decode_errors: 0`) + `verify_audio_qc(final_mp4)` (`>= 9/10`) → อัปเดต `USED_MEDIA_REGISTRY.json` (`rebuild_registry_v2()`) & `EPISODE_TRACKER.md` → อัปโหลด Google Drive (`1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) + ส่งเข้า Telegram (`< /dev/null`) พร้อม 1-Tap Copy และเตือนติดป้าย AI