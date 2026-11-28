---
name: hyperframes-studio
description: สร้างวิดีโอสารคดีสืบสวน v8.1 Hybrid 3 แกน (Real-Footage + Callout 35–40% + Paper Cutout Collage Motion ภาพตัดแปะขอบกระดาษฉีก/เทป/ไดคัทขยับ 2.5D 30–35% + Vox/Johnny Harris Data/Map/Diagram Motion Graphics 30%, 9:16 หรือ 16:9, ยาวไม่เกิน 2 นาที 1:15–1:58 นาที, 30fps, Zero-Repeat) พร้อมสูตรการเล่าเรื่องสืบสวน 5 จังหวะ (Hook 3 วิ → หลักฐานใกล้ตัว → สืบสาวต้นตอ → Beat Drop หักมุม → ทางออกและประโยคปิดคม) + พากย์เสียงไทย 1-Pass ล็อกเสียงหลักประจำช่อง Google AI Studio TTS Puck (คำอ่านเลขไทย 100%, ตรวจ Pitch F0) + ซับ Karaoke 5–7 คำ + ปก 9:16 คลีนๆ ฝังลงคลิปพร้อมส่ง Telegram/Google Drive ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง
---
# HyperFrames Studio — Hybrid 3-Pillar Real-Footage + Paper Cutout Collage + Motion Graphics Documentary Producer (v8.1 Standard)

เวิร์กโฟลว์มาตรฐานระดับช่อง **Vox / Johnny Harris / MagnatesMedia / YouTuber สืบสวน** สำหรับสร้างวิดีโอสารคดีสืบสวน 9:16 / 16:9 **ความยาวกระชับไม่เกิน 2 นาที (`1:15–1:58 นาที`, ห้ามเกิน `120 วินาที`)** ด้วย `heygen-com/hyperframes` (ผสาน **GSAP / SVG / Lottie / Remotion / Motion Canvas / Manim** ได้ตามความเหมาะสม) + เสียงพากย์ไทย 1-Pass **ล็อกเสียงหลักประจำช่อง: Google AI Studio TTS (`gemini-2.5-flash-preview-tts`, เสียง `Puck` — ชายยูทูบเบอร์กระฉับกระเฉง ชัด สไตล์ EP.01)** โดยใช้สูตร **Hybrid 3 แกน (Real Footage 35–40% + Paper Cutout Collage Motion 30–35% + Data/Map/Diagram Motion Graphics 30%)** คู่กับ **โครงสร้างการเล่าเรื่องสืบสวน 5 จังหวะ** และ **ล็อกเสียงผู้บรรยายคนเดียว 100% ตลอดทั้งคลิป**

## สภาพแวดล้อมบน VM
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio`
- **Video Toolkit เสริม:** `/home/antigravity/video-toolkit` (ติดตั้งครบ `remotion v4`, `@motion-canvas/core`, `@revideo`, `manim v0.22`, `lottie-web`, `@rive-app/canvas`, `shadcn`, `moviepy`, `auto-editor`, `ffmpeg`)
- **HyperFrames CLI:** global `hyperframes` (`v0.9.92`)
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` และ `ffprobe` (ตั้ง `PATH="$HOME/.local/bin:$PATH"` ก่อนรัน `hyperframes render`)
- **API Keys (ห้าม print/echo เด็ดขาด!):** `GOOGLE_API_KEY` ใน `/home/antigravity/TradingAgents/.env` (ใช้สำหรับ **Google AI Studio TTS `Puck`** เสียงหลักประจำช่อง และ Gemini 2.5 Flash alignment) และ `ELEVENLABS_API_KEY` / `ELEVENLABS_VOICE_ID=onwK4e9ZLuTAKqWW03F9` (**`Daniel`**) ใน `/home/antigravity/.env` (ใช้เฉพาะเมื่อผู้ใช้สั่งเปลี่ยนเสียง)
- **Google Drive Output Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) — ใช้อัปโหลดผ่าน `gdrive mutate upload <file> --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`

---

## กฎเหล็กโปรดักชัน v8.1 (บังคับทำทุกตอน!)

### 1. โครงสร้างการเล่าเรื่องสืบสวน 5 จังหวะ (Investigative Storytelling Formula ≤ 2 นาที)
บังคับวางบทพากย์ตาม **5-Beat Retention Arc** ให้ทุกวินาทีดึงคนดูอยู่หมัด (ห้ามเกริ่นแบบรายงานวิชาการ ห้ามพูดว่า *"สวัสดีครับวันนี้เราจะมาพูดถึง..."* เด็ดขาด!):
1. **Beat 1 — Pattern-Interrupt Hook (`0:00–0:06`, 1–2 ช็อต):** เปิดด้วยคำถาม/ความจริงใกล้ตัวที่ขัดความเชื่อเดิม + ภาพจริงหรือภาพตัดแปะกระแทกตา + Kinetic Hook 3 วิแรก ให้คนดูหยุดนิ้วทันที
2. **Beat 2 — The Stakes & Real Proof (`0:06–0:28`, 3–4 ช็อต):** ปูความใกล้ตัวด้วยหลักฐาน/ตัวเลขจริง/งานวิจัย/พาดหัวข่าว (ใช้ **Paper Cutout Collage** + **Newspaper Highlight**) ทำให้คนดูรู้สึกว่า *"เรื่องนี้เกิดขึ้นใกล้ตัวเราจริง ๆ"*
3. **Beat 3 — Escalation & Investigation (`0:28–0:58`, 5–6 ช็อต):** สืบสาวต้นตอและไต่ระดับความเข้มข้นทีละชั้น (จากสิ่งที่เห็น → กลไกเบื้องหลัง → ต้นทางแผนที่) ใช้ **Open Loop** วางปมชวนรอ (เช่น *"แต่เรื่องที่คนส่วนใหญ่ไม่รู้คือ..."*)
4. **Beat 4 — The Twist / Beat Drop Climax (`0:58–1:16`, 2–3 ช็อต):** เว้นเงียบ **`0.34s` Beat Drop Silence** แล้วฟาดจุดหักมุม/ตัวเลขช็อกที่สุดของเรื่องด้วย **Impact Strobe + Giant Kinetic Typo + Mechanism Diagram / Cutout Reveal**
5. **Beat 5 — Practical Solution & Sticky Closing (`1:16–1:55`, 4–5 ช็อต):** แนวทางป้องกัน/ทางออกที่ทำได้จริง 2–3 ข้อแบบจำง่าย → จบด้วย **1 ประโยคปิดคมกริบที่ย้อนกลับไปเชื่อม Hook ตอนต้น** + คำถามปลายเปิดสั้นๆ ชวนคอมเมนต์/แชร์ (จบสวยภายใน `≤ 118.0 วินาที`!)

**กฎภาษาเล่าเรื่อง (Narrative Voice & Humanizer):**
- ภาษาพูดไทยธรรมชาติ คม กระชับ แบบเพื่อนฉลาดสายสืบสวนเล่าให้ฟัง (ห้ามใช้ศัพท์เวิ่นเว้อหรือแพทเทิร์น AI เช่น *"ไม่ใช่แค่ X แต่คือ Y"* ซ้ำๆ)
- **1 ช็อต = 1 ไอเดียหลัก:** ภาพตัดแปะ กราฟ และฟุตเทจต้องทำหน้าที่ *ขยายความและเล่าเรื่อง* ไม่ใช่แค่แปะภาพพื้นหลังเฉยๆ
- ความยาวบทพากย์เป้าหมาย **`~1,220–1,650 ตัวอักษรไทย`** เพื่อคุมเวลาสุดท้ายหลังปรับสปีดให้อยู่ใน **`1:20–1:55 นาที`** เสมอ

### 2. Strict Single-Voice Lock (LOCKED DEFAULT: `Puck`) + Spoken-Thai Numbers Rule + Max 2 Minutes Cap (`≤ 118 วินาที`)
- **ล็อกเสียงหลักประจำช่อง (Permanent Default Voice):** **Google AI Studio TTS (`gemini-2.5-flash-preview-tts`, 1 Single-Pass API Call เดียว) เสียง `Puck`** (ชายยูทูบเบอร์กระฉับกระเฉง ชัด สไตล์ EP.01) + จับเวลาทุกประโยคด้วย `gemini-2.5-flash` audio alignment — **ห้ามเปลี่ยนเสียงเป็นเสียงอื่นโดยไม่รับคำสั่ง ห้ามแบ่งยิงหลายรีเควสต์ และห้ามผสมข้ามโมเดลในตอนเดียวกันเด็ดขาด!**
  - *(ตัวเลือกสำรองเฉพาะเมื่อผู้ใช้ระบุสั่งเอง: Google AI Studio `Charon` หรือ ElevenLabs `eleven_v3` `Daniel`)*
- **บังคับแปลงตัวเลขทุกตัวในบทส่งเข้า TTS เป็นคำอ่านภาษาไทย 100%** (ห้ามมีเลข `0–9`, เครื่องหมาย `%`, คอมมา, หรือคำอังกฤษในข้อความที่ส่งเข้า TTS เด็ดขาด! เช่น `2569` → `สองพันห้าร้อยหกสิบเก้า`, `85%` → `แปดสิบห้าเปอร์เซ็นต์`, `382` → `สามร้อยแปดสิบสอง`, `สสส.` → `สอ สอ สอ`) — **ในขณะที่ซับ Karaoke และกราฟิกบนหน้าจอยังคงแสดงตัวเลขอารบิก (`0–9`) ชัดเจน!**
- **Mandatory Voice Pitch QA Gate (ตรวจก่อนเรนเดอร์ทุกครั้ง!):** วัดค่า `F0` pitch เฉลี่ยทุกช่วง 15 วินาที หากช่วงใดเพี้ยนจากค่ากลางเกิน **`±30 Hz`** หรือหลุดเกณฑ์เสียงชาย (`Puck: > 215 Hz`, `Charon/Daniel: > 175 Hz`) ให้ทิ้งและเจนใหม่ทั้งคลิปทันที
- ปรับความเร็วเสียงกระชับสไตล์สารคดี (`1.15x–1.32x`) และล็อกความยาวรวมสุดท้ายต้อง **`≤ 118.0 วินาที`**

### 3. Hybrid 3-Pillar Visual Architecture (18–24 ช็อต • Zero-Repeat)
สลับจังหวะภาพทั้ง 3 แกนตลอดคลิป (ช็อตละ `~3.5–6.0 วิ`, ห้ามวางภาพแบบเดิมติดกันเกิน 2 ช็อต!):
- **แกนที่ 1 — Real Footage & Real Photos + Motion Callout Overlays (`35–40%` ≈ 7–9 ช็อต):**
  - ฟุตเทจวิดีโอจริง 4–7 คลิป (`<video>` จาก Mixkit / Wikimedia / Internet Archive) + ภาพถ่ายจริง/ภาพดาวเทียม 2–4 ภาพ (`2.5D Ken Burns`)
  - **บังคับใส่ Motion Overlay ซ้อนอย่างน้อย 60% ของช็อตแกน 1:** เส้นชี้ Animated Callout, วงกลมโฟกัส, Kinetic Keyword, หรือ Red/Yellow Highlighter
- **แกนที่ 2 — Paper Cutout Collage Motion (`30–35%` ≈ 6–8 ช็อต — บังคับมีทุกตอน!):**
  - **สไตล์ภาพตัดแปะ YouTuber สืบสวนเต็มรูปแบบ:** ไดคัทวัตถุ/บุคคล/สินค้า/หลักฐานเป็น PNG พื้นโปร่งใส (สร้างจากภาพจริงหรือ `generate_image` แล้วไดคัทพื้นหลังคลีนด้วย Python/alpha) ใส่ **ขอบกระดาษฉีกสีขาว (`white torn-paper outline`) + เงาลอย (`drop-shadow`) + ชิ้นเทปกาว/หมุดปัก + วางซ้อนหลายเลเยอร์บนพื้นกระดาษคราฟต์/กระดาษกริดดาร์กมู้ด**
  - **การเคลื่อนไหวสไตล์ Cutout Motion:** เด้งเข้าแบบป๊อปอัปกระดาษ (`back.out` / `steps` stop-motion jitter / 2.5D parallax wobble / สลับเฟรมเอียง ±3°), ใช้ **Newspaper/Document Cutout + ปากกาไฮไลต์ขีดเน้น**, และ **Mascot / Object Sticker Cutout** เล่าเรื่องประกอบจังหวะคำพูดได้
- **แกนที่ 3 — Dedicated Data, Map & Mechanism Motion Graphics (`30%` ≈ 6–7 ช็อต):**
  - กระจายใช้ครบอย่างน้อย **4 รูปแบบ** ในทุกตอน:
    1. **Animated Map & Route:** เส้นทางวิ่ง (`stroke-dashoffset`), หมุดปัก, คลื่นเรดาร์
    2. **Live Counter & Proportional Charts:** ตัวเลขวิ่ง `0 → N`, กราฟแท่งเปรียบเทียบ, กราฟวงแหวนเปอร์เซ็นต์
    3. **Animated Timeline Scrubber:** เส้นเวลาเลื่อนผ่านปี/เหตุการณ์
    4. **Mechanism / Food-Chain Flow Diagram:** ไดอะแกรมกลไก สาเหตุ → ผลกระทบ → ทางออก
    5. **Beat Drop Impact Kinetic Typo:** ตัวเลข/คำสำคัญยักษ์กระแทกจอหลัง `0.34s` Beat Drop Silence
- **Zero-Repeat & Visual QA:** ห้ามวนใช้ `<video>` หรือภาพซ้ำในตอนเดียวกัน ห้ามรีไซเคิลภาพจากตอนก่อนหน้า และต้องตรวจทุกภาพ/คลิปผ่าน Contact Sheet ด้วย `view_file` ก่อนเรนเดอร์เสมอ

### 4. ภาษาไทยล้วน 100% + ตัวเลขอารบิก (`0–9`) + ซับลอย Karaoke 5–7 คำ
- เสียงพากย์ ซับ และข้อความกราฟิกบนหน้าจอเป็น **ภาษาไทยล้วน 100%** ห้ามมีคำ/ตัวย่ออังกฤษ (เช่น ห้ามใช้ `vs` ให้ใช้ `เทียบกับ`)
- ตัวเลขบนหน้าจอใช้ **ตัวเลขอารบิก (`0–9`) เสมอ** (บทส่ง TTS ใช้คำอ่านไทย 100%)
- **ซับลอยไร้กล่อง Active Word-Sweep Karaoke (`z-index: 72`, 1 บรรทัดสั้น 4–7 คำ)** ห้ามตัดกลางคำไทย ห้ามล้นขอบจอ และจัดกราฟิกทั้งหมดให้อยู่เหนือโซนซับอย่างชัดเจน

### 5. Clean Cinema Canvas + HyperFrames StaticGuard 0 Errors
- ห้ามมี Progress bar หรือแถบ Chapter ค้างด้านบน (แสดงพาดหัว Hook เฉพาะ `0–3.2s` แล้วหายไป)
- ห้ามใส่ `backdrop-filter: blur(...)` และห้ามใส่ CSS `transition:` (ใช้ GSAP timeline 100% + `isolation: isolate` เมื่อใช้ไฮไลต์ซ้อนหลังข้อความ)
- วาง `<video>` และ `<audio>` ทั้งหมดเป็น **ลูกโดยตรงของ `#root`**, แปลงวิดีโอเป็น H.264 30fps `720×1280` `-g 15 -an -movflags +faststart`, ใช้ **`preload="auto"`** (ห้าม `preload="none"`!), ตรวจ `hyperframes lint` ให้ได้ **`0 error(s)`**
- ห้ามสร้าง symlink ภายในโฟลเดอร์โปรเจกต์ (เรนเดอร์ Cover ใน `/tmp/...` เสมอ)

### 6. เรนเดอร์ 30fps เสถียร (`-w 1`) + Lossless Concat (`decode_errors: 0`) + ปก 9:16 คลีนๆ + ส่งมอบ
- พรีวิว **Contact Sheet 12 ฉาก** ด้วย `hyperframes snapshot` และตรวจด้วย `view_file` ก่อนเรนเดอร์ 30fps เสมอ
- เรนเดอร์ `-f 30 -w 1 -q standard` แบ่งช่วงละ **`20–28 วินาที`** ผ่าน `render_chunk_safe.py` → ต่อวิดีโอด้วย **FFmpeg Lossless Concat Demuxer (`-f concat -safe 0 -c:v copy`) + เสียงมาสเตอร์ต่อเนื่อง (`-c:a copy`)** (Pass 1) → ฝังปก 9:16 คลีนๆ ด้วย Pass 2 แยกต่างหาก (`attached_pic=1`, ห้ามใส่ `-shortest`!)
- **Mandatory Post-Render Decode QA:** รัน `ffmpeg -v error -i <final.mp4> -f null -` ต้องได้ **`decode_errors: 0`**, ความยาว `≤ 118.0s`, `attached_pic=1`, ขนาด `< 45 MB`
- สร้าง **Cover Thumbnail 9:16 (`1080×1920`) แบบคลีน** (พาดหัวไทยใหญ่ชัด 2–3 บรรทัด + ภาพหลักเดี่ยวเต็มจอ **ห้ามใส่กล่องสถิติรกตา**)
- ส่งทั้ง **คลิป + รูปปก + กล่อง Copy รวม Title + 5 Hashtags ในกล่องเดียว** เข้า Telegram (`< 50 MB`) และอัปโหลดขึ้น Google Drive (`hyperframes-studio`)