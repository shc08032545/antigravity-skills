---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวน Hybrid 50/50 (Real-Footage 50% + Motion Graphics แท้ 50% สไตล์ Vox / Johnny Harris / MagnatesMedia: แผนที่เคลื่อนไหว, ไทม์ไลน์, ไฮไลต์ข่าว/คัตเอาต์, กราฟตัวเลขวิ่ง, ไดอะแกรมกลไก, Callout Overlay ซ้อนฟุตเทจจริง, 9:16 หรือ 16:9, ความยาวไม่เกิน 2 นาที 1:15–1:58 นาที, 30fps, Zero-Repeat) ด้วย HyperFrames CLI (ผสาน Remotion / Motion Canvas / Manim / Lottie ได้) + พากย์เสียงไทยคนเดียวตลอดคลิปแบบ 1-Pass ด้วย ElevenLabs eleven_v3 (Daniel, 100% คำอ่านเลขไทยใน TTS + ตรวจ Pitch F0) ความเร็ว 1.15x–1.38x + ซับลอย Karaoke 5–7 คำ + ปก 9:16 คลีนๆ ฝังลงคลิปพร้อมส่ง Telegram/Google Drive ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง'
---
# HyperFrames Studio — Hybrid 50/50 Real-Footage + Motion Graphics Documentary Producer (v8.0 Standard)

เวิร์กโฟลว์มาตรฐานระดับช่อง **Vox / Johnny Harris / MagnatesMedia / Netflix Documentary** สำหรับสร้างวิดีโอสารคดีสืบสวน 9:16 / 16:9 **ความยาวกระชับไม่เกิน 2 นาที (`1:15–1:58 นาที`, ห้ามเกิน `120 วินาที`)** ด้วย `heygen-com/hyperframes` (ผสาน **GSAP / SVG / Lottie / Remotion / Motion Canvas / Manim** ได้ตามความเหมาะสม) + เสียงพากย์ไทย **ElevenLabs `eleven_v3` (Native Thai)** / **Google AI Studio TTS** โดยใช้สูตร **Hybrid 50/50: ฟุตเทจและภาพจริง 50% + Motion Graphics แท้ 50%** และ **ล็อกเสียงผู้บรรยายคนเดียว 100% ตลอดทั้งคลิป**

## สภาพแวดล้อมบน VM
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio`
- **Video Toolkit เสริม:** `/home/antigravity/video-toolkit` (ติดตั้งครบ `remotion v4`, `@motion-canvas/core`, `@revideo`, `manim v0.22`, `lottie-web`, `@rive-app/canvas`, `shadcn`, `moviepy`, `auto-editor`, `ffmpeg`)
- **HyperFrames CLI:** global `hyperframes` (`v0.9.92`)
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` และ `ffprobe` (ตั้ง `PATH="$HOME/.local/bin:$PATH"` ก่อนรัน `hyperframes render`)
- **API Keys (ห้าม print/echo เด็ดขาด!):** `ELEVENLABS_API_KEY` และ `ELEVENLABS_VOICE_ID=onwK4e9ZLuTAKqWW03F9` (**`Daniel` — เสียงประจำช่องที่ผู้ใช้เลือกถาวร**) ใน `/home/antigravity/.env` (และ `hyperframes-studio/.env`) และ `GOOGLE_API_KEY` ใน `/home/antigravity/TradingAgents/.env`
- **Google Drive Output Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) — ใช้อัปโหลดผ่าน `gdrive mutate upload <file> --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`

## กฎเหล็กโปรดักชัน v8.0 (บังคับทำทุกตอน!)
1. **Strict Single-Voice Lock + Spoken-Thai Numbers Rule + Max 2 Minutes Cap (`≤ 118 วินาที`):**
   - **ความยาวคลิปบังคับไม่เกิน 2 นาที (`1:15–1:58 นาที`, Sweet spot `1:30–1:55 นาที`, ห้ามเกิน `120.0 วินาที` เด็ดขาด!):** เขียนบทพากย์ให้กระชับเข้มข้น (~260–340 คำไทย / ~1,400–1,850 ตัวอักษรภาษาไทย) เพื่อคุมเวลาจบสวยภายใน `1:30–1:55 นาที`
   - **บังคับแปลงตัวเลขทุกตัวในบทส่งเข้า TTS เป็นคำอ่านภาษาไทย 100%** (ห้ามมีเลข `0–9`, เครื่องหมาย `%`, หรือคอมมาในข้อความที่ส่งให้ ElevenLabs เด็ดขาด! เช่น `2569` → `สองพันห้าร้อยหกสิบเก้า`, `404,907` → `สี่แสนสี่พันเก้าร้อยเจ็ด`, `83%` → `แปดสิบสาม เปอร์เซ็นต์`, `29 ลำ` → `ยี่สิบเก้า ลำ`, `สะพานพระราม 8` → `สะพานพระรามแปด`) เพื่อให้ TTS ออกเสียงตัวเลขไทยถูกต้อง 100% ทุกหลัก — **ในขณะที่ซับ Karaoke และกราฟิกบนหน้าจอยังคงแสดงตัวเลขอารบิก (`0–9`) ชัดเจน!**
   - **Priority 1 — ElevenLabs `eleven_v3` (Native Thai `language_code: "th"` + `/with-timestamps`):**
     - ยิง `POST https://api.elevenlabs.io/v1/text-to-speech/<voice_id>/with-timestamps` ด้วยโมเดล **`eleven_v3`** และ `language_code: "th"` ใช้เสียงประจำช่อง **`Daniel` (`onwK4e9ZLuTAKqWW03F9`)** เป็นค่าเริ่มต้นเสมอ (รองลงมาคือ `Brian` `nPczCjzI2devNBz1zQrb` หรือ `Adam` `pNInz6obpgDQGcFmaJgB`)
     - บังคับเจนทั้งตอนด้วย **โมเดลเดียว + Voice ID เดียว (`1-Pass`)** และดึงเวลาคำพูดระดับมิลลิวินาทีจาก `alignment` โดยตรง
   - **Priority 2 — Google AI Studio TTS (`gemini-2.5-flash-preview-tts`):**
     - บังคับเจนทั้งตอนใน **1 Single-Pass API Call เดียว** (1 โมเดลเดียว + 1 เสียงเดียว เช่น `Charon` หรือ `Puck` — **ห้ามแบ่งยิงหลายรีเควสต์ และห้ามผสมข้ามโมเดล `2.5` กับ `3.1` ในตอนเดียวกันเด็ดขาด!**)
   - **Mandatory Voice Pitch QA Gate (ตรวจก่อนเรนเดอร์ทุกครั้ง!):** วัดค่าความถี่เสียงพื้นฐานเฉลี่ย (`F0` pitch Hz) แบ่งเป็นช่วงละ 15 วินาทีตลอดไฟล์เสียงทั้งคลิป หากมีช่วงใดเพี้ยนเกิน `±30 Hz` หรือหลุดข้ามช่วงเสียงเพศตรงข้าม (`> 175 Hz` สำหรับเสียงชาย) ให้ **ทิ้งและเจนใหม่ทั้งคลิปทันที ห้ามนำไปเรนเดอร์เด็ดขาด**
   - หลังผ่าน QA จึงปรับความเร็วเสียงให้จังหวะกระชับสไตล์สารคดี (`1.15x–1.38x`) และตรวจความยาวรวมสุดท้ายต้อง **`≤ 118.0 วินาที` (ไม่เกิน 2:00 นาทีเด็ดขาด!)**

2. **Hybrid 50/50 Visual Architecture — Real Footage (50%) + Dedicated Motion Graphics (50%) + Zero-Repeat (18–24 ช็อต/ตอน):**
   - **สัดส่วนทองคำ 50/50 สลับจังหวะทุก 1–2 ช็อต (ช็อตละ ~4–6 วิ, ห้ามวางภาพจริงโล่งๆ ติดกันเกิน 2 ช็อต และห้ามวางกราฟิกแบบเดิมซ้ำติดกัน!):**
     - **กลุ่ม A — Real Footage & Real Photos + Motion Overlays (~50% = 9–12 ช็อต):**
       1. **ฟุตเทจวิดีโอจริง (4–6 คลิป `<video>`):** ค้นจาก **Mixkit**, **Wikimedia Commons API**, และ **Internet Archive** (`curl -4 -L`)
       2. **ภาพถ่ายจริง / ภาพข่าว / ภาพดาวเทียม (5–6 ภาพ):** ค้นจาก **Wikimedia Commons API**, **`google_search`**, **NASA Images API** แล้วทำ **2.5D Ken Burns + Parallax**
       3. **บังคับใส่ Motion Overlay ซ้อนบนฟุตเทจ/ภาพจริงอย่างน้อย 60% ของช็อตกลุ่ม A:** เช่น เส้นชี้ **Animated Callout** ลากไปจุดสำคัญ, วงกลม/กรอบโฟกัส, **Kinetic Keyword** เด้งตรงคำสำคัญ, หรือ **Red/Yellow Highlighter** — เพื่อให้ภาพจริงมีพลังแบบ Vox / Johnny Harris ไม่ใช่สไลด์โชว์ธรรมดา!
     - **กลุ่ม B — Dedicated Full-Canvas Motion Graphics (~50% = 9–12 ช็อต):**
       ออกแบบด้วย **HyperFrames + GSAP + SVG/Canvas/Lottie** (และสามารถเรนเดอร์ซีนพิเศษจาก **Remotion / Motion Canvas / Manim** เป็น `.mp4` 30fps มาประกอบได้เมื่อช่วยยกระดับความลื่นและสวย!) โดยกระจายใช้ครบอย่างน้อย **5 จาก 6 รูปแบบต่อไปนี้ในทุกตอน**:
       1. **Animated Map & Camera Zoom/Pan:** เส้นทางวิ่ง (`stroke-dashoffset`), หมุดปักพื้นที่, คลื่นเรดาร์/รัศมีขยาย
       2. **Newspaper / Document Highlight & Paper Cutout Collage:** การ์ดพาดหัวข่าว/เอกสารลอยเข้าแบบ 2.5D + ปากกาไฮไลต์สีเหลือง/แดงขีดเน้นประโยคสำคัญ + ภาพคัตเอาต์ขอบกระดาษฉีกบนพื้นผิวกริด/กระดาษดาร์กมู้ด
       3. **Live Counter & Proportional Data Charts:** ตัวเลขวิ่งนับขึ้น (`0 → N`), กราฟแท่งเปรียบเทียบ, กราฟวงแหวน/เปอร์เซ็นต์, แถบเปรียบเทียบสัดส่วน
       4. **Animated Timeline Scrubber:** เส้นเวลาเลื่อนผ่านปี/ชั่วโมง/เหตุการณ์สำคัญ พร้อมการ์ดเหตุการณ์เด้งขึ้นตามจังหวะเสียงพากย์
       5. **Mechanism / Flow Diagram (สาเหตุ → ผลกระทบ → ทางออก):** ไดอะแกรมไอคอนเวกเตอร์พร้อมลูกศร/เส้นเชื่อมขยับอธิบายกลไกซับซ้อนให้เข้าใจใน 4 วินาที
       6. **Split-Screen Comparison & Kinetic Typography Impact:** จอแบ่งเปรียบเทียบซ้าย-ขวา/บน-ล่าง และฉากข้อความ Kinetic Typo กระแทกจังหวะ Beat Drop
   - **Zero-Repeat & Visual QA:** ห้ามวนใช้ไฟล์ `<video>` หรือภาพซ้ำในตอนเดียวกัน ห้ามรีไซเคิลภาพจากตอนก่อนหน้า และต้องตรวจทุกภาพ/คลิปด้วย `view_file` หรือ Contact Sheet (ไม่มีลายน้ำสต็อก ไม่แตก ไม่นอกเรื่อง) `generate_image` ใช้เฉพาะภาพคัตเอาต์หรือภาพประกอบพิเศษที่หาภาพจริงคลีนๆ ไม่ได้เท่านั้น

3. **จับเวลาเสียงพูดจริงระดับมิลลิวินาที + ซับสั้น 5–7 คำ (1 บรรทัด):**
   - ใช้ timestamp ระดับตัวอักษรจาก ElevenLabs `/with-timestamps` จับคู่กับประโยคภาษาไทยที่ตัดคำสวยสมบูรณ์ (แสดงตัวเลขอารบิกบนจอ ห้ามตัดกลางคำไทยหรือแยกระหว่างตัวเลขกับหน่วยนับ) เป็น **ซับลอยไร้กล่อง Active Word-Sweep Karaoke (`z-index: 72`) 1 บรรทัดสั้น** และล็อกจังหวะเปลี่ยนช็อต + จังหวะ Trigger ของ Motion Graphics (เช่น ปากกาไฮไลต์, กราฟพุ่ง, Callout ชี้) ให้ตรงคำพูดระดับ 0.1 วินาที

4. **ภาษาไทยล้วน 100% + ตัวเลขอารบิก (`0–9`) บนหน้าจอทั้งหมด:**
   - เสียงพากย์ ซับ และข้อความ Motion Graphics บนหน้าจอเป็น **ภาษาไทยล้วน 100%** ห้ามมีคำ/ตัวย่อ/ป้ายภาษาอังกฤษ
   - ตัวเลขบนหน้าจอใช้ **ตัวเลขอารบิก (`0–9`) เสมอ** (ส่วนบทที่ส่งเข้า TTS ใช้คำอ่านภาษาไทยเต็มทุกหลัก!)

5. **Clean Cinema Canvas + HyperFrames StaticGuard 0 Errors:**
   - ห้ามมี Progress bar หรือแถบ Chapter ค้างด้านบน (แสดงพาดหัว Hook เฉพาะ `0–3.2s` แล้วหายไป)
   - ห้ามใส่ `backdrop-filter: blur(...)` บนการ์ดจำนวนมาก และห้ามใส่ CSS `transition:` (ใช้ GSAP timeline เท่านั้นเพื่อความแม่นยำรายเฟรม!)
   - วาง `<video>` ทั้งหมด (รวมทั้งฟุตเทจจริงและซีนที่พรีเรนเดอร์จาก Remotion/Manim ถ้ามี) เป็น **ลูกโดยตรงของ `#root`** ตัดความยาวให้พอดีช็อต + `1.0s`, แปลงเป็น H.264 30fps `720×1280` `-g 15 -an -movflags +faststart`, ใช้ **`preload="auto"`** (ห้ามใส่ `preload="none"` เพราะจะทำให้ `chunkIndex 0` ค้าง!), ใช้ไฟล์เสียงมิกซ์ `.m4a` 192k, ลงทะเบียน `window.__timelines[compositionId] = tl` ให้ `hyperframes lint` ได้ `0 error(s)`
   - ห้ามสร้าง symlink ใด ๆ ไว้ภายในโฟลเดอร์โปรเจกต์ HyperFrames (เรนเดอร์ Cover ใน `/tmp/...` เสมอ)

6. **High-Impact Viral Motion + Sound Design:**
   - **3-Second Scroll-Stopper Hook** (เปิดด้วยภาพจริง + Kinetic Hook + Callout แรงใน 3 วิแรก), **2.5D Ken Burns**, **Impact Frame Strobe** + **0.34s Beat Drop Silence** ก่อนจังหวะหักมุม/ตัวเลขพีค, BGM (-17 dB) + SFX จังหวะคม (Whoosh / Pop / Highlighter Scratch / Camera Shutter / Bass Drop ให้สอดรับกับ Motion Graphics!)

7. **เรนเดอร์ 30fps เสถียร (`-w 1`) + ปก 9:16 คลีนๆ ฝังลงคลิป + ส่งมอบ:**
   - ตรวจ `hyperframes lint` (`0 error`) + พรีวิว **Contact Sheet 12 ฉาก** ดูด้วยตาก่อนเรนเดอร์ 30fps เสมอ (เช็กทั้งฟุตเทจจริงและฉาก Motion Graphics ว่าไม่ทับซับและอ่านง่าย!)
   - เรนเดอร์ `-f 30 -w 1 -q standard` แบ่งช่วงละ **`24–28 วินาที`** ผ่านตัวช่วย `render_chunk_safe.py` (รีสตาร์ตทันทีถ้า probe ค้าง 30 วิ หรือ sub-chunk ค้าง `heartbeatIndex:3`) → ต่อวิดีโอแล้วมิกซ์เสียงมาสเตอร์ต่อเนื่อง (Pass 1, CRF 25) → ฝังปก 9:16 คลีนๆ ด้วย Pass 2 แยกต่างหาก (`attached_pic=1`, `-video_track_timescale 90000`, ห้ามใส่ `-shortest` คู่กับ `cover.jpg`!, ขนาด `< 45 MB`)
   - สร้าง **Cover Thumbnail 9:16 (`1080×1920`) แบบคลีนโฟกัสหัวข้อ** (พาดหัวไทยตัวใหญ่ชัด 2–3 บรรทัด + ภาพหลักเต็มจอเดี่ยวๆ **ห้ามใส่กล่องข้อมูล/สถิติรกตา**)
   - ส่งทั้ง **คลิป + รูปปก + กล่อง Copy รวม Title + 5 Hashtags ในกล่องเดียว** เข้า Telegram (`< 50 MB`) และอัปโหลดขึ้น Google Drive (`hyperframes-studio`)