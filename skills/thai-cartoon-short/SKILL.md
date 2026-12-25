---
name: thai-cartoon-short
description: ทำคลิปสารคดีการ์ตูน 9:16 ซีรีส์ เรื่องลับไทย ตัวละครลุงแดง จากบทและไฟล์เสียงพากย์ ใช้เมื่อผู้ใช้ขอทำคลิปการ์ตูน ลุงแดง หรือตอนใหม่ของเรื่องลับไทย (SVG, Python/OpenCV, ffmpeg)
---
# คลิปการ์ตูน "เรื่องลับไทย" (ลุงแดง)

ภาพวาดเป็น SVG → แปลงเป็นเลเยอร์ PNG โปร่งใสด้วย Chrome → ประกอบ ขยับกล้อง และ pop-in ด้วย OpenCV → เข้ารหัสด้วย ffmpeg
ผลลัพธ์ 1080x1920 30fps พร้อมเสียงผสมและภาพปก ไม่มีซับคาราโอเกะ และปากไม่ขยับตามเสียง

## ต้องมี
Windows, macOS หรือ Linux พร้อม Python 3 (`pip install -r requirements.txt`), Node.js + npm, Google Chrome หรือ Edge (หรือตั้งตัวแปร `CHROME`), ffmpeg และ ffprobe ใน PATH
และฟอนต์ Noto CJK ถ้ามีตัวอักษรญี่ปุ่น/จีนในภาพ

## โครงสร้าง (v3.0)
- `engine/lung.py` ตัวละครลุงแดง 10 ท่า: `wave`, `idle`, `shock`, `hold`, `chin`, `paint`, `desk`, **`point_up`**, **`shrug`**, **`hold_prop`** (ถือพร็อพสะอาดไม่ติดป้าย) ; 7 สีหน้า `smile`, `neutral`, `o`, `sad`, `happy`, `think`, **`look_up`** (+ กะพริบตา) ; 9 รูปปาก Rhubarb (`mouth_A..H, X`)
- `engine/cat.py` แมวส้ม **"เจ้าส้ม"** คู่หูร้านชำ 4 อารมณ์ (`cat_sit`, `cat_curious`, `cat_shock`, `cat_sleep`)
- `engine/art_kit.py` ตัวช่วยวาด (`T`, `R`, `card`, **`rcard`** เส้นวาดมือ Rough.js, `add`), ป้ายแบรนด์ `"เรื่องลับไทย"`, `"ภาพจำลอง"` และ **Auto-Hybrid Renderer** (ข้อความไทย → Chrome HarfBuzz 100% ไร้สระอำซ้อน ; เลเยอร์ไร้ข้อความ → Rust `resvg-js`)
- `engine/engine.py` `@shot(a,b)`, `L()`, `ch()`, **`ch_lip()`** (Rhubarb Lip Sync + Squash/Stretch), **`cat()`**, **`boil()`** (6fps Line Boil), `pop()`, ละอองฝุ่นต้องแสงแดด และ Crossfade เปลี่ยนช็อต ; `engine/compositor.py` shots | stills | render
- `engine/foley.py` `mix.py` ดนตรีพื้นหลังแนวไทยย้อนยุค **`thai_bgm`** + SFX ร้านชำ (**`shop_bell`**, **`whoosh`**, **`drawer`**, **`meow`**) และเสียงสังเคราะห์ครบชุด ; `voice_prep.py` `align_captions.py` `qa_gate.py`
- `engine/render_resvg.cjs` เรนเดอร์ SVG→PNG ไร้ข้อความด้วย Rust (`@resvg/resvg-js`) ; เลเยอร์มีข้อความไทยใช้ Chrome (`render.cjs`) อัตโนมัติในโหมด `hybrid`
- `engine/layout_qa.py` ตรวจอัตโนมัติก่อนเรนเดอร์ (หัวลุงแดงโดนทับ/ป้ายแบรนด์ทับ/หัวโดนขอบจอ — แรงบันดาลใจจาก `givemotion check`)
- `engine/align_stable.py` จับเวลาเสียงพากย์ไทยระดับคำด้วย `stable-ts` (ffmpeg PCM input แม่นกว่า `--engine silence`)
- `engine/trace_prop.py` แปลงภาพพร็อพ PNG/JPG เป็นเวกเตอร์ SVG ด้วย `vtracer` ; `engine/rough_fx.cjs` เส้นวาดมือ/แรเงาด้วย `roughjs` ; `engine/lipsync_rhubarb.py` ถอดรูปปาก 2D (A–H, X) ด้วย `rhubarb`
- `episodes/spelling2485/` ตัวอย่างครบหนึ่งตอน: `art_ep.py` `shots.py` `cues.py` `tts.txt` `captions.json`
- `ref/lung_daeng.jpg` ภาพอ้างอิงสไตล์ที่อนุมัติแล้ว

## ติดตั้งใน Antigravity
วางทั้งโฟลเดอร์ `thai-cartoon-short` ไว้ที่
- เฉพาะโปรเจกต์: `<โปรเจกต์>/.agents/skills/thai-cartoon-short/`
- ทุกโปรเจกต์: `~/.gemini/config/skills/thai-cartoon-short/`

## รัน
ในคำสั่งด้านล่าง `<สกิล>` คือโฟลเดอร์ที่มีไฟล์ SKILL.md นี้ (บน macOS/Linux อาจใช้ `python3`)

`python <สกิล>/build.py <สกิล>/episodes/spelling2485 voice.wav work`

ได้ `work/out/final.mp4`, `work/out/cover.jpg`, `work/qa/sheet.jpg`
ตอนใหม่ให้สร้างโฟลเดอร์ตอนและโฟลเดอร์งานไว้ในโปรเจกต์ของผู้ใช้ ไม่เขียนลงในโฟลเดอร์สกิล
สคริปต์ย่อยใน `engine/` ที่รันแยกเอง ต้องตั้ง `PYTHONPATH=<สกิล>/engine` และ `PYTHONUTF8=1`

## ทำตอนใหม่
1. เขียนบทลง `episodes/<ใหม่>/tts.txt` บรรทัดละประโยค เว้นวรรคตรงจุดหยุด ตัวเลขเขียนเป็นคำอ่าน แล้วส่งบทสะอาดในกล่องคัดลอกให้ผู้ใช้อัดเสียง
2. ได้ไฟล์เสียงจากผู้ใช้แล้ว (สกิลนี้ไม่สร้างเสียงพากย์เอง) รัน `voice_prep.py` และ `align_captions.py --engine silence` เพื่อได้เวลาแต่ละบรรทัด (ประมาณจากช่วงเว้นเสียง ต้องให้ผู้ใช้ฟังเช็ก)
3. คัดลอก `art_ep.py` `shots.py` `cues.py` จากตัวอย่างมาแก้: ตัดช็อตทุก 2–4 วินาทีตามเวลาใน captions.json, ตั้ง `TOTAL` = เสียง + ~1.2
4. `compositor.py <ตอน> stills` แล้วเปิด `qa/sheet.jpg` ตรวจหัวโดนตัด ข้อความล้น ของทับกัน ก่อนเรนเดอร์
5. ท่าใหม่: เพิ่มใน `lung.py` แล้วเช็กด้วย `pose_test.py` ; แขนและมือต้องเป็นเส้นรอบรูปต่อเนื่อง ไม่ต่อเป็นท่อน

## กติกาเนื้อหา
- ลุงแดงเป็นตัวละครประจำซีรีส์ ไม่เรียกว่า "สมมติ"
- ไม่ใส่ชื่อคนที่ยังมีชีวิต บริษัท พรรค มูลนิธิ ; ไม่วาดหรือแต่งคำพูดพระมหากษัตริย์ ใช้เอกสารแทน
- ใช้คำกันพลาด "ตามบันทึก / อ้างว่า / มีคำอธิบายว่า" ; ไม่อ้างว่าเป็นเรื่องที่ไม่มีใครรู้
- โทนสีเดียวทั้งเรื่อง โทนสว่าง ; ฉากจำลองมีป้าย "ภาพจำลอง" ; ตัวเลขบนจอใช้อารบิก
- ประโยคแรกมีคำหัวเรื่อง + ช่องว่างให้อยากรู้ พร้อมการ์ดหัวเรื่องตั้งแต่เฟรม 0 ; จบด้วยคำถามเปิดที่เป็นกลาง
- โครงเรื่อง: ต้นเหตุ → เรื่องราว/จุดหักมุม → คำถาม ไม่มีช่วงเสนอทางแก้
- เสนอ Hook A/B และคำปิด A/B ; เตือนผู้ใช้ติ๊กป้ายเนื้อหา AI ก่อนโพสต์