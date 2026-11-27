from lib_drama import A, B, C, D, attach_props

SC = []
def scene(num, title, loc, chars, start, shots, ending, sfx, note, light, state, beat, jump=None):
    SC.append(dict(num=num, title=title, loc=loc, chars=chars, start=start, shots=shots, ending=ending,
                   sfx=sfx, note=note, light=light, state=state, beat=beat, jump=jump, extra_refs=[]))

L_BOAT = "Cool blue pre-dawn mist on the river, first warm gold on the hills, soft low light on the water."
L_MARKET = "Soft bright morning light under the market awning, warm bounce from the stall counter, cool shade beyond."
L_PIER_DAY = "Bright hazy tropical daylight over the river, soft shadows, gentle glare on the water."
L_VERANDA = "Low golden late-afternoon light across the wooden veranda, one warm lamp just switched on."
L_NIGHT = "One warm lamp on the veranda, deep blue night beyond, moths circling the light, soft river sounds."
L_PIER_EVE = "Warm dusk glow, golden-pink sky fading to teal over the river, soft haze."
L_PIER_DAWN = "Cool blue pre-dawn turning to soft gold, river mist lifting, first sun on the far hills."

ST_FISH = "Fish: only healthy-looking, clean silver-grey river fish, never marked or deformed."

# 1
scene(1, "แหเต็มลำ / THE FULL NET", "LOC-4 BOAT ON THE RIVER (DAWN)", [A, B],
 "A hauls a net into the narrow wooden boat in the river mist. B sits at the stern.",
 [
  (0.00, 2.60, "Wide shot of the boat on the misty river, slow push-in, 35mm.",
   "CHAR-A hauls in the net; silver fish flash in the first light. CHAR-B watches from the stern. Silent.", None, None),
  (2.60, 4.80, "Medium close-up on CHAR-B, uneasy.",
   "CHAR-B looks at the catch, then at CHAR-A.", B, "วันนี้ปลาเยอะนะตา"),
  (4.80, 7.20, "Medium close-up on CHAR-A, steady hands on the net.",
   "CHAR-A answers without looking up.", A, "ปลาไม่เคยโกหกตานะ"),
  (7.20, 8.80, "Close-up on CHAR-B.",
   "CHAR-B stays quiet, a worry in the eyes. Silent.", None, None),
  (8.80, 10.00, "Wide shot.",
   "CHAR-A lifts the last of the net aboard as the mist lifts. Silent.", None, None),
 ],
 "CHAR-A lifts the last of the net aboard.",
 "oar and water, boat creaking, birds at dawn, fish flapping softly",
 "A proud morning. Establish the river's beauty and CHAR-A's calm. The fish are healthy and normal.",
 L_BOAT, ["Time: dawn.", ST_FISH, "Catch: a full net."], "Pride")

# 2
scene(2, "ไม่มีใครซื้อ / NO ONE BUYS", "LOC-2 RIVERSIDE FISH MARKET (MORNING)", [A, B, C],
 "At the market, A and B carry the cooler to C's stall, where ice trays sit mostly empty.",
 [
  (0.00, 2.40, "Wide shot of the market lane.",
   "CHAR-A and CHAR-B carry the cooler to CHAR-C's stall. The lane is quiet. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-C behind the counter.",
   "CHAR-C speaks with a tired, sympathetic smile.", C, "ตา วันนี้ไม่มีใครซื้อปลาเลยนะ"),
  (5.00, 7.00, "Medium close-up on CHAR-A.",
   "CHAR-A lifts the lid to show the fish, stubborn pride.", A, "ปลาสดทั้งนั้นเลย"),
  (7.00, 9.00, "Medium close-up on CHAR-C.",
   "CHAR-C answers gently.", C, "เขากลัวกัน ไม่ใช่ฉันไม่เชื่อตา"),
  (9.00, 10.00, "Close-up on CHAR-B.",
   "CHAR-B looks down the empty lane. Silent.", None, None),
 ],
 "CHAR-B looks down the empty lane.",
 "market ambience, ice shifting in the tray, a distant motorbike, a hand scale",
 "No villain: the customers are only afraid. CHAR-C is on CHAR-A's side.",
 L_MARKET, ["Time: early morning.", ST_FISH, "Market: very few customers."], "Fear")

# 3
scene(3, "น้ำแข็งละลาย / MELTING ICE", "LOC-2 RIVERSIDE FISH MARKET (MORNING)", [A, B],
 "Hours later at the same stall, the ice has melted and A still sits on a stool.",
 [
  (0.00, 2.60, "Medium shot, slow push-in.",
   "CHAR-A sits on a stool by the cooler. The ice has melted to water. CHAR-B stands beside. Silent.", None, None),
  (2.60, 4.80, "Medium close-up on CHAR-B.",
   "CHAR-B speaks softly.", B, "ตา กลับบ้านกันเถอะ"),
  (4.80, 7.00, "Medium close-up on CHAR-A.",
   "CHAR-A answers quietly, still hopeful.", A, "ยังก่อนนะหลาน"),
  (7.00, 8.60, "Close-up on CHAR-A's hands on the cooler lid.",
   "CHAR-A rests the hands on the lid. Silent.", None, None),
  (8.60, 10.00, "Wide shot of the lane.",
   "A slow moment: only the two of them at the stall. Silent.", None, None),
 ],
 "CHAR-A and CHAR-B sit at the quiet stall.",
 "water dripping, market murmur, a hand fan, distant boat engine",
 "Slow, no melodrama. Let the silence carry it.",
 L_MARKET, ["Time: late morning.", ST_FISH, "Ice: melted."], "Waiting")

# 4
scene(4, "ข่าวในโทรศัพท์ / THE NEWS ON THE PHONE", "LOC-1 RIVER PIER (DAY)", [A, B],
 "Afternoon at the pier. A unloads the unsold cooler. B holds a phone.",
 [
  (0.00, 2.20, "Wide shot of the pier.",
   "CHAR-A sets the cooler down on the planks. CHAR-B stands with a phone. Silent.", None, None),
  (2.20, 5.20, "Medium close-up on CHAR-B, phone in hand.",
   "CHAR-B speaks carefully, afraid for CHAR-A.", B, "ในข่าวเขาบอกว่าน้ำอาจมีสารปนเปื้อน"),
  (5.20, 7.40, "Medium close-up on CHAR-A, eyes on the river.",
   "CHAR-A answers quietly.", A, "ตาอยู่กับแม่น้ำนี้มาหกสิบปี"),
  (7.40, 9.40, "Medium close-up on CHAR-B.",
   "CHAR-B asks, gentle but pleading.", B, "แต่ถ้ามันไม่ปลอดภัยล่ะตา"),
  (9.40, 10.00, "Close-up on CHAR-A.",
   "CHAR-A says nothing. Silent.", None, None),
 ],
 "CHAR-A looks at the river without answering.",
 "water lapping at the pier, wind, distant motorbikes, the cooler lid",
 "CHAR-B is worried, not accusing. The phone screen shows no readable text.",
 L_PIER_DAY, ["Time: afternoon.", ST_FISH, "Phone: no readable text."], "Doubt")

# 5
scene(5, "ข้าวไม่มีปลา / RICE WITHOUT FISH", "LOC-3 FISHERMAN'S HOUSE VERANDA (EVENING)", [A, B],
 "Evening on the veranda. A table with rice and a vegetable curry. No fish.",
 [
  (0.00, 2.40, "Wide shot of the veranda, warm lamp.",
   "CHAR-A and CHAR-B sit at a small table with rice and a vegetable curry. No fish on the table. Silent.", None, None),
  (2.40, 4.80, "Medium close-up on CHAR-A.",
   "CHAR-A looks at the plain table.", A, "ตาไม่เคยกินข้าวโดยไม่มีปลา"),
  (4.80, 7.60, "Medium close-up on CHAR-B.",
   "CHAR-B answers softly.", B, "ผมอยากรู้ก่อนว่าปลอดภัยไหมครับ"),
  (7.60, 9.00, "Close-up on CHAR-A.",
   "CHAR-A asks, quietly.", A, "แล้วจะรู้ได้ยังไง"),
  (9.00, 10.00, "Close-up on CHAR-B.",
   "CHAR-B has no answer. Silent.", None, None),
 ],
 "CHAR-B has no answer.",
 "crickets starting, spoon on plate, a gecko, river sounds beyond the yard",
 "The absence of fish is the whole scene. Keep the table plain.",
 L_VERANDA, ["Time: evening.", "Table: rice and vegetable curry only."], "Absence")

# 6
scene(6, "พรุ่งนี้เขามา / TOMORROW THEY COME", "LOC-3 FISHERMAN'S HOUSE VERANDA (NIGHT)", [A, B],
 "Night on the veranda. B scrolls a phone under the lamp. A sits listening to the river.",
 [
  (0.00, 2.40, "Wide shot, one warm lamp, moths.",
   "CHAR-B scrolls a phone; CHAR-A sits listening to the river in the dark. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-B, lit by the lamp.",
   "CHAR-B looks up from the phone with news.", B, "พรุ่งนี้เขามาเก็บตัวอย่างที่ท่าเรือ"),
  (5.00, 7.40, "Medium close-up on CHAR-A.",
   "CHAR-A speaks stoically.", A, "ตาไม่ได้กลัวผลตรวจนะ"),
  (7.40, 8.80, "Close-up on CHAR-B.",
   "CHAR-B looks at CHAR-A, seeing through it. Silent.", None, None),
  (8.80, 10.00, "Wide shot toward the dark river.",
   "CHAR-A looks out at the dark water. Silent.", None, None),
 ],
 "CHAR-A looks out at the dark water.",
 "crickets, moths on the lamp, distant river, a night bird",
 "CHAR-A's pride hides fear. CHAR-B notices but says nothing.",
 L_NIGHT, ["Time: night.", "Phone: no readable text."], "Pride and fear")

# 7
scene(7, "เจ้าหน้าที่มาถึง / THE SAMPLER ARRIVES", "LOC-1 RIVER PIER (DAY)", [A, B, D],
 "Next morning at the pier. D walks onto the planks with a plain white cooler box.",
 [
  (0.00, 2.40, "Wide shot of the pier.",
   "CHAR-D walks onto the pier with a white cooler box. CHAR-A and CHAR-B wait. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-D.",
   "CHAR-D greets politely with a small bow.", D, "สวัสดีค่ะ มาเก็บตัวอย่างน้ำกับปลาค่ะ"),
  (5.00, 7.00, "Medium close-up on CHAR-A.",
   "CHAR-A answers firmly, proud.", A, "เอาไปเลย ปลาของตาเอง"),
  (7.00, 9.00, "Medium close-up on CHAR-D.",
   "CHAR-D replies kindly.", D, "ขอบคุณที่ไว้ใจนะคะ"),
  (9.00, 10.00, "Close-up on CHAR-D's hands.",
   "CHAR-D opens the cooler box. Silent.", None, None),
 ],
 "CHAR-D opens the cooler box.",
 "pier planks creaking, water lapping, birds, a cooler latch",
 "A plain uniform with no logo or lettering. CHAR-D is respectful, never officious.",
 L_PIER_DAY, ["Time: next morning.", ST_FISH, "Uniform and cooler: no logos or readable text."], "Trust")

# 8
scene(8, "เก็บตัวอย่าง / TAKING SAMPLES", "LOC-1 RIVER PIER (DAY)", [A, D],
 "D collects a river water sample and seals fish into plain sample bags. A watches.",
 [
  (0.00, 2.60, "Medium shot, slow push-in.",
   "CHAR-D dips a plain bottle into the river and seals fish into clear bags. CHAR-A watches. Silent.", None, None),
  (2.60, 5.00, "Medium close-up on CHAR-D.",
   "CHAR-D explains calmly.", D, "ผลต้องรอประมาณเจ็ดวันนะคะ"),
  (5.00, 7.00, "Medium close-up on CHAR-A.",
   "CHAR-A reacts, quiet.", A, "นานจังเลยนะ"),
  (7.00, 9.20, "Medium close-up on CHAR-D.",
   "CHAR-D reassures him.", D, "ระหว่างรอ ช่วยเก็บปลาไว้ก่อนนะคะ"),
  (9.20, 10.00, "Close-up on the sealed sample bag.",
   "A sealed bag goes into the cooler box. Silent.", None, None),
 ],
 "A sealed sample bag goes into the cooler box.",
 "water bottle dipping, plastic bags sealing, river, cooler lid",
 "Procedure played simply and respectfully. All bags and labels are blank.",
 L_PIER_DAY, ["Time: morning.", "Samples: blank bags and bottles, no readable labels."], "Procedure")
SC[7]["shots"][3] = (7.00, 9.20, "Medium close-up on CHAR-D.", "CHAR-D reassures CHAR-A.", D, "ระหว่างรอ ช่วยเก็บปลาไว้ก่อนนะคะ")

# 9
scene(9, "ถ้าผลไม่ดี / IF THE RESULT IS BAD", "LOC-1 RIVER PIER (DAY)", [B, D],
 "B walks D to the end of the pier.",
 [
  (0.00, 2.40, "Medium shot walking along the pier.",
   "CHAR-B walks beside CHAR-D, the white cooler between them. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-B.",
   "CHAR-B asks, steadying the voice.", B, "ถ้าผลไม่ดี ตาต้องทำยังไงครับ"),
  (5.00, 7.60, "Medium close-up on CHAR-D.",
   "CHAR-D answers honestly.", D, "ถ้าผลไม่ดี เราจะบอกก่อนใครค่ะ"),
  (7.60, 9.00, "Medium close-up on CHAR-B.",
   "CHAR-B nods slowly.", B, "ขอบคุณครับ"),
  (9.00, 10.00, "Wide shot.",
   "The two stand at the end of the pier, looking at the river. Silent.", None, None),
 ],
 "CHAR-B and CHAR-D stand at the end of the pier.",
 "water, wind, distant boat engine, planks",
 "CHAR-D makes no promises about the result, only about honesty.",
 L_PIER_DAY, ["Time: morning.", "Samples: sealed in the cooler box."], "Honesty")

# 10
scene(10, "มานั่งก่อน / COME SIT", "LOC-2 RIVERSIDE FISH MARKET (MORNING)", [A, C],
 "Midday at the market. A walks past C's stall with the cooler.",
 [
  (0.00, 2.40, "Wide shot of the market lane.",
   "CHAR-A walks past with the unsold cooler; CHAR-C waves CHAR-A to the stall. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-C.",
   "CHAR-C calls out kindly.", C, "ตาไม่ต้องขายก็ได้ มานั่งก่อน"),
  (5.00, 7.40, "Medium close-up on CHAR-A.",
   "CHAR-A shakes the head with a faint smile.", A, "ลุงไม่เคยนั่งเฉยๆ นะ"),
  (7.40, 9.00, "Medium close-up on CHAR-C.",
   "CHAR-C smiles back.", C, "งั้นช่วยจัดน้ำแข็งหน่อย"),
  (9.00, 10.00, "Medium shot.",
   "CHAR-A sets down the cooler and starts arranging the ice tray. Silent.", None, None),
 ],
 "CHAR-A arranges the ice tray.",
 "market ambience, ice poured into a tray, a hand scale, distant radio",
 "A small kindness. No speeches.",
 L_MARKET, ["Time: midday.", ST_FISH], "Kindness")

# 11
scene(11, "ตาก็กลัว / I AM AFRAID TOO", "LOC-1 RIVER PIER (EVENING)", [A, B],
 "Dusk at the pier. A mends a net. B sits beside.",
 [
  (0.00, 2.60, "Wide shot at dusk, slow push-in.",
   "CHAR-A mends a net on the pier. CHAR-B sits close beside. Silent.", None, None),
  (2.60, 4.80, "Close-up on CHAR-A.",
   "CHAR-A speaks, quietly honest.", A, "ตาก็กลัวเหมือนกัน"),
  (4.80, 7.40, "Close-up on CHAR-B.",
   "CHAR-B answers gently.", B, "ผมก็กลัวครับตา"),
  (7.40, 9.40, "Close-up on CHAR-A.",
   "CHAR-A continues mending, resolute.", A, "แต่กลัวแล้วต้องรู้ให้ได้"),
  (9.40, 10.00, "Wide shot.",
   "The two sit side by side in the dusk. Silent.", None, None),
 ],
 "CHAR-A and CHAR-B sit side by side in the dusk.",
 "water lapping, rope and net, crickets, distant boats",
 "The honest centre: fear named, not hidden. No tears.",
 L_PIER_EVE, ["Time: dusk, a few days later.", ST_FISH], "Honest fear")

# 12
scene(12, "สอนดูน้ำ / READING THE RIVER", "LOC-3 FISHERMAN'S HOUSE VERANDA (EVENING)", [A, B],
 "Late afternoon on the veranda. A coils a rope. B cleans a pair of boots.",
 [
  (0.00, 2.40, "Medium shot on the veranda.",
   "CHAR-A coils a rope; CHAR-B cleans boots beside. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-B.",
   "CHAR-B asks, sincere.", B, "ตาสอนผมดูน้ำได้ไหม"),
  (5.00, 7.80, "Medium close-up on CHAR-A.",
   "CHAR-A answers, touched.", A, "ดูสีน้ำ ดูหมอก ดูปลา"),
  (7.80, 9.00, "Medium close-up on CHAR-B.",
   "CHAR-B nods earnestly.", B, "ผมจะจดไว้ครับ"),
  (9.00, 10.00, "Close-up on a notebook.",
   "CHAR-B writes in a notebook with blank pages. Silent.", None, None),
 ],
 "CHAR-B writes in a notebook.",
 "rope on wood, boots scrubbed, crickets, soft river sounds",
 "The generational handover. The notebook shows no readable writing.",
 L_VERANDA, ["Time: late afternoon, several days later.", "Notebook: blank pages."], "Handover")

# 13
scene(13, "ปล่อยตัวเล็ก / THE SMALL ONES", "LOC-4 BOAT ON THE RIVER (DAWN)", [A, B],
 "Dawn on the river again. B holds the net with A guiding.",
 [
  (0.00, 2.60, "Wide shot of the boat on the mist.",
   "CHAR-B hauls the net with CHAR-A guiding the hands. A smaller catch. Silent.", None, None),
  (2.60, 5.00, "Medium close-up on CHAR-A.",
   "CHAR-A lifts a small fish, calm.", A, "ตัวเล็กนี่ปล่อยกลับไปนะ"),
  (5.00, 7.00, "Medium close-up on CHAR-B.",
   "CHAR-B asks.", B, "ทำไมครับตา"),
  (7.00, 9.20, "Close-up on CHAR-A.",
   "CHAR-A answers softly.", A, "ให้แม่น้ำได้พักบ้าง"),
  (9.20, 10.00, "Close-up on the water.",
   "The small fish slips back into the river. Silent.", None, None),
 ],
 "The small fish slips back into the river.",
 "oar and water, boat creaking, dawn birds, a soft splash",
 "Quiet care for the river. Only healthy-looking fish appear.",
 L_BOAT, ["Time: dawn, about a week later.", ST_FISH], "Care")

# 14
scene(14, "ผลออกแล้ว / THE RESULT", "LOC-1 RIVER PIER (DAWN)", [A, B, D],
 "Dawn at the pier. D arrives holding a plain sealed envelope.",
 [
  (0.00, 2.40, "Wide shot of the pier at dawn.",
   "CHAR-D walks onto the pier holding a plain sealed envelope. CHAR-A and CHAR-B stand waiting. Silent.", None, None),
  (2.40, 5.00, "Medium close-up on CHAR-D.",
   "CHAR-D speaks, calm and kind.", D, "ผลตรวจออกมาแล้วค่ะ"),
  (5.00, 7.40, "Medium close-up on CHAR-A.",
   "CHAR-A answers steadily.", A, "บอกตาตรงๆ เลยนะ"),
  (7.40, 9.30, "Medium close-up on CHAR-D.",
   "CHAR-D nods.", D, "อ่านให้ฟังตรงนี้เลยค่ะ"),
  (9.30, 10.00, "Close-up on the envelope.",
   "CHAR-D slides a finger under the seal. Silent.", None, None),
 ],
 "CHAR-D slides a finger under the seal.",
 "water lapping, planks creaking, dawn birds, paper rustling",
 "Do not show or imply the result. The envelope has no readable text.",
 L_PIER_DAWN, ["Time: dawn, about eight days after sampling.", "Envelope: plain, sealed, no readable text."], "Suspense")

# 15
scene(15, "ไม่ว่าผลเป็นอย่างไร / WHATEVER THE RESULT", "LOC-1 RIVER PIER (DAWN)", [A, B, D],
 "Same pier, same dawn. The sun rises over the river.",
 [
  (0.00, 2.40, "Wide shot, the sun rising behind the river.",
   "CHAR-D prepares to read; CHAR-B holds CHAR-A's arm. Silent.", None, None),
  (2.40, 5.40, "Medium close-up on CHAR-A.",
   "CHAR-A speaks, steady.", A, "ไม่ว่าผลจะเป็นอย่างไร"),
  (5.40, 7.60, "Medium close-up on CHAR-B.",
   "CHAR-B answers firmly.", B, "ผมจะอยู่ข้างตาครับ"),
  (7.60, 9.40, "Close-up on CHAR-A.",
   "CHAR-A finishes, looking at the river.", A, "แม่น้ำนี้คือบ้านเรา"),
  (9.40, 10.00, "Wide shot.",
   "The three stand together on the pier as the sun lifts. Cut before anything is read. Silent.", None, None),
 ],
 "The three stand together on the pier as the sun lifts.",
 "water, birds, planks, soft wind",
 "End on the waiting, not the answer. The result is never revealed.",
 L_PIER_DAWN, ["Time: dawn, same morning.", "Result: never shown or read."], "Acceptance", jump="Same moment, same pier: use @Image4 for continuity; the location is @Image3.")

for _n,_t in {2: 'Cut to the market, same morning', 4: 'Cut to the pier, afternoon', 5: 'Cut to the veranda, same evening', 7: 'Cut to the pier, next morning', 10: 'Cut to the market, midday', 11: 'Cut to the pier, dusk a few days later', 12: 'Cut to the veranda, late afternoon', 13: 'Cut to the river, dawn a week later', 14: 'Cut to the pier, dawn on the day the result arrives'}.items():
    SC[_n-1]['jump'] = _t + ": use @Image4 only for the look and mood; the location is @Image3."

P = dict(
 title_en="THE UNSOLD CATCH", title_th="ปลาที่ไม่มีใครซื้อ",
 genre="ดราม่าครอบครัวริมแม่น้ำจากข่าวความกังวลเรื่องสารปนเปื้อน (news-inspired family drama)",
 intro="ดราม่าแรงบันดาลใจจากข่าวความกังวลเรื่องสารปนเปื้อนในแม่น้ำภาคเหนือ ที่ชาวประมงขายปลาไม่ได้เพราะผู้บริโภคกลัว ตัวละครและหมู่บ้านเป็นการสร้างขึ้นใหม่ทั้งหมด ไม่ระบุสถานที่ บริษัท หน่วยงานหรือบุคคลจริง เรื่องไม่ได้สรุปว่าปลาหรือน้ำปลอดภัยหรือไม่ และไม่แสดงผลตรวจ",
 logline="ลุงชาวประมงริมแม่น้ำขายปลาไม่ได้เพราะคนกลัวสารปนเปื้อน หลานชายวัยรุ่นที่ห่วงตา พาตาไปเจอเจ้าหน้าที่เก็บตัวอย่าง แล้วทั้งคู่ต้องเรียนรู้การรอผลและการยอมรับความกลัวไปด้วยกัน",
 arc="เช้าที่ปลาเต็มลำ (1) → ไม่มีคนซื้อ (2–3) → ข่าวในโทรศัพท์ (4) → ข้าวไม่มีปลา (5) → รู้ว่าจะมีคนมาเก็บตัวอย่าง (6) → เก็บตัวอย่าง (7–9) → ความใจดีจากเพื่อนบ้าน (10) → ยอมรับความกลัว (11) → สอนหลานดูแม่น้ำ (12–13) → วันที่ผลออก (14) → จบที่การรอ (15)",
 style="photorealistic live-action Thai riverside family drama, cinematic realism, 9:16, 24fps, shallow depth of field.",
 global_text=None,
 cast=[
  dict(id=A, role="ตา ชาวประมงแม่น้ำ", age="65–72", trait="ภูมิใจ ดื้อเงียบๆ กลัวแต่ไม่พูด", asset="Thai man, late 60s, lean and wiry, 165 cm, short grey hair, deeply sun-weathered dark skin, calm proud eyes, deep smile lines. Faded navy cotton long-sleeve work shirt, dark rolled-up trousers, black rubber boots, a faded checked cotton scarf around the neck.", expr="neutral, proud, quiet worry", height=165),
  dict(id=B, role="หลานชายของ A", age="17–19", trait="เป็นห่วงตา ช่างสังเกต ใจกล้า", asset="Thai youth, 18, tall and slim, 178 cm, short black hair, clean-shaven, earnest worried eyes. Plain grey cotton t-shirt, dark knee-length shorts, plain black flip-flops.", expr="neutral, worried, determined", height=178),
  dict(id=C, role="แม่ค้าปลาในตลาดริมน้ำ", age="52–58", trait="ใจดี ตรง ช่วยเพื่อนบ้าน", asset="Thai woman, mid-50s, short and stout, 155 cm, black hair tied under a pale-yellow cotton headscarf, brisk friendly round face. Dark-green waterproof apron over a white short-sleeve blouse, white rubber boots.", expr="neutral, sympathetic smile, warm smile", height=155),
  dict(id=D, role="เจ้าหน้าที่เก็บตัวอย่าง", age="32–38", trait="สุภาพ ซื่อตรง ไม่สัญญาเกินจริง", asset="Thai woman, 34, athletic build, 163 cm, black hair in a low ponytail under a plain white cap, gentle serious face. Plain light-green long-sleeve work shirt with no logo or lettering, dark work trousers, white rubber boots, plain cotton gloves tucked in a pocket.", expr="neutral, kind, serious", height=163),
 ],
 lineup_heights="A 165 cm, B 178 cm, C 155 cm, D 163 cm",
 loc_notes=["LOC-1 ท่าเรือไม้ริมแม่น้ำ เรือประมงไม้ลำแคบผูกท่า แหตากไว้ กระท่อมยกพื้นเห็นไกลๆ ฝั่งตรงข้ามเป็นเนินเขา",
            "LOC-2 ตลาดปลาริมแม่น้ำ แผงมีถาดน้ำแข็ง ตาชั่งมือ หลังคากันแดด",
            "LOC-3 ระเบียงบ้านไม้ของตา โต๊ะเล็ก เตาถ่านเล็ก หลอดไฟดวงเดียว",
            "LOC-4 เรือบนแม่น้ำตอนรุ่งสาง หมอกบางๆ น้ำสีเขียวอมเทาตามธรรมชาติ"],
 times={1:"รุ่งสาง",2:"เช้า",3:"สาย",4:"บ่าย",5:"เย็น",6:"กลางคืน",7:"เช้าวันรุ่งขึ้น",8:"เช้า",9:"เช้า",10:"เที่ยง",11:"พลบค่ำ (หลายวันต่อมา)",12:"บ่ายแก่",13:"รุ่งสาง (ประมาณหนึ่งสัปดาห์)",14:"รุ่งสาง (วันที่ผลออก)",15:"รุ่งสาง ต่อเนื่อง"},
 grade_name="MEKONG MORNING TEAL-GOLD",
 grade_text="One grade for the whole film: cinematic Mekong morning teal-gold. Cool teal-grey mist and water, warm gold sun on the hills, weathered wood brown, natural saturation, natural warm skin tones, soft filmic contrast, very light film grain.",
 colour_lock=("Palette (same in every scene): teal-grey river mist, warm gold light, weathered wood brown, silver fish, natural warm skin.\n"
              "Wardrobe and props exactly as in the references, never shifting between shots or scenes.\n"
              "Same grade and same skin tone in every shot and every scene. No colour flicker, no oversaturation, no grade change between scenes; only the real light of the time of day changes."),
 time_lock="dawn in scenes 01, 13, 14 and 15, morning in 02-03 and 07-10, afternoon in 04, evening in 05 and 12, night in 06, dusk in 11. Light follows the real time of day, the colour grade never changes.",
 lens="35mm for wides and tracking, 50mm for mediums, 85mm for close-ups; natural shallow depth of field; subtle handheld only, no whip pans, no zoom tricks.",
 screen="Geography lock: the river is on frame-right and the village on frame-left in every wide shot of the pier; in two-shots the first-listed character of the scene's reference map stays frame-left.",
 master_extra=[
  "FISH LOCK: every fish is a healthy-looking, clean silver-grey river fish. No sores, blisters, deformities, discolouration, dead fish or gore at any time.",
  "RIVER LOCK: the river is natural teal-grey and brown. It is never dramatically discoloured, foamy or polluted-looking.",
  "RESULT LOCK: the test result is never shown, read or implied. Scene 15 ends before anything is read.",
  "SAMPLE LOCK: all sample bags, bottles, cooler boxes, envelopes and notebooks are blank, with no readable text, logos or labels.",
  "UNIFORM LOCK: CHAR-D's clothing has no logo, badge text or lettering.",
  "CROWD LOCK: only the named characters appear; the market is quiet with a few blurred, silent figures far away.",
  "RESPECT LOCK: no villain, no accusation of any person, company, place or country; the story is about waiting and care."],
 scene_locks=["Wardrobe and props exactly as in the references.", "Nothing carries readable text, logos or printed words."],
 sound_lock="dialogue and natural SFX only. Layers per scene: water lapping, oars and boat, market murmur, ice in trays, crickets, dawn birds, distant motorbikes and boat engines. NO MUSIC, NO NARRATION.",
 screen_lock="no readable text, logo or printed word on any phone, sample bag, bottle, cooler, envelope, notebook, sign or uniform.",
 negative="No subtitles, captions, text overlays, logo or watermark. No readable text, labels or brand marks on any phone, bag, bottle, cooler, envelope or sign. No sick, marked or dead fish. No extra dialogue. No face morphing, wardrobe change or sudden location change. No lens flare, no cartoon style.",
 global_=("EXACTLY 10.00 SECONDS. Vertical 9:16, 1080p, 24fps.\n"
          "Photorealistic live-action Thai riverside family drama, cinematic realism, shallow depth of field.\n"
          "Characters, clothing and props match the references exactly. No identity, face, wardrobe or location drift.\n"
          "No extra characters in focus; only the named characters appear."),
 scene_loc_file={1:"16_LOC-4_BOAT_DAWN",2:"13_LOC-2_MARKET_MORNING",3:"13_LOC-2_MARKET_MORNING",4:"11_LOC-1_PIER_DAY",5:"14_LOC-3_VERANDA_EVENING",6:"15_LOC-3_VERANDA_NIGHT",7:"11_LOC-1_PIER_DAY",8:"11_LOC-1_PIER_DAY",9:"11_LOC-1_PIER_DAY",10:"13_LOC-2_MARKET_MORNING",11:"12_LOC-1_PIER_EVENING",12:"14_LOC-3_VERANDA_EVENING",13:"16_LOC-4_BOAT_DAWN",14:"10_LOC-1_PIER_DAWN",15:"10_LOC-1_PIER_DAWN"},
 scene_props={1:"17_PROP-A_FISHING",2:"17_PROP-A_FISHING",3:"17_PROP-A_FISHING",4:"17_PROP-A_FISHING",7:"18_PROP-B_SAMPLE",8:"18_PROP-B_SAMPLE",9:"18_PROP-B_SAMPLE",10:"17_PROP-A_FISHING",11:"17_PROP-A_FISHING",13:"17_PROP-A_FISHING",14:"18_PROP-B_SAMPLE (ซองจดหมาย)",15:"18_PROP-B_SAMPLE (ซองจดหมาย)"},
 checklist=["ปลาทุกตัวดูปกติ สะอาด สีเงินเทา ไม่มีแผล ไม่ผิดรูป ไม่มีปลาตาย",
            "ถุงตัวอย่าง ขวด กล่อง ซองจดหมาย สมุด ไม่มีตัวหนังสืออ่านออก",
            "ไม่แสดงผลตรวจเลย scene 15 จบก่อนมีการอ่านผล",
            "ชุดเจ้าหน้าที่ไม่มีโลโก้หรือตัวอักษร",
            "แม่น้ำสีธรรมชาติ ไม่ดูเป็นน้ำเสีย",
            "เกรดสี MEKONG MORNING TEAL-GOLD เหมือนกันทุก scene"],
 choices=["ข่าวจริงคือความกังวลเรื่องสารหนูในแม่น้ำภาคเหนือและชาวประมงขายปลาไม่ได้ ผมไม่ระบุสถานที่ หน่วยงานหรือบุคคลจริง และไม่สรุปว่าปลาหรือน้ำปลอดภัยหรือไม่ เพราะสาเหตุของปลาผิดปกติในข่าวยังไม่ยืนยัน",
          "จบที่การรอผล ไม่เปิดเผยผล เพื่อไม่ให้เรื่องกลายเป็นการชี้ว่ามีหรือไม่มีสารพิษ และให้เน้นที่ความเป็นมนุษย์",
          "ปลาในภาพต้องปกติทั้งเรื่อง เพื่อไม่ให้ภาพไปบอกใบ้ผล และไม่สร้างความแตกตื่นเกินข้อเท็จจริง",
          "เจ้าหน้าที่ D เป็นคนที่ซื่อตรง ไม่สัญญาเกินจริง บทพูดใน scene 09 ('เราจะบอกก่อนใคร') เป็นแกนของความไว้ใจ",
          "ตัวละครเป็นสามรุ่น: ตา หลาน แม่ค้าเพื่อนบ้าน เพื่อให้ฉากครอบครัวและชุมชนมีน้ำหนักเท่ากัน"],
 asset_colour="cool teal-grey river mist, warm gold light, weathered wood brown, natural warm skin, soft filmic contrast.",
 asset_blocks=[
  "SET-1 (river pier): wooden jetty on a wide Thai river. Weathered plank pier with bamboo posts, a narrow wooden fishing boat moored alongside, fishing nets hung to dry on a frame, a stilt hut on the left bank, the river on the right with low green hills on the far bank. Wide eye-level shot from the shore end of the pier. No people.",
  "SET-2 (riverside fish market): small open-air morning market lane beside the river. Corrugated awning over a wooden stall counter with metal ice trays, a hand scale, plastic stools, a few other stalls blurred in the distance, concrete floor still wet from washing. Wide eye-level shot down the lane. No people.",
  "SET-3 (fisherman's veranda): raised wooden veranda of a modest riverside house. A small wooden table with two stools, a small charcoal brazier, coiled rope and nets on the rail, a single bulb lamp, the river glimmering beyond the yard. Wide eye-level shot from the steps. No people.",
  "SET-4 (boat on the river): narrow wooden fishing boat seen from the stern on a wide misty river, nets coiled on the deck, a small oar, mist on the water and green hills on the far bank. Wide shot at water level. No people.",
 ],
 asset_images=[
  ("LOC-1_PIER_DAWN", "SET-1 at pre-dawn: cool blue light turning to gold, river mist lifting, the boat moored, a net on the frame. 9:16."),
  ("LOC-1_PIER_DAY", "USE REF 10, same pier and camera. Bright hazy tropical daylight, soft glare on the river, nets drying. 9:16."),
  ("LOC-1_PIER_EVENING", "USE REF 10, same pier and camera. Warm dusk, golden-pink sky fading to teal, a lantern lit on the boat. 9:16."),
  ("LOC-2_MARKET_MORNING", "SET-2 in soft bright morning light, ice trays mostly empty, wet floor, a hand scale on the counter. 9:16."),
  ("LOC-3_VERANDA_EVENING", "SET-3 in low golden late-afternoon light, one lamp just switched on, a plain table with rice and a vegetable curry. 9:16."),
  ("LOC-3_VERANDA_NIGHT", "USE REF 14, same veranda and camera. Night, one warm lamp with moths, deep blue darkness beyond, the river faintly glinting. 9:16."),
  ("LOC-4_BOAT_DAWN", "SET-4 at pre-dawn: cool blue mist, first warm gold on the hills, a net half-hauled on the deck. 9:16."),
  ("PROP-A_FISHING", "Prop reference sheet (16:9, plain light-grey seamless background, soft even light, each item separate, three-quarter view, true-to-life scale): 1. folded cast net with weights; 2. white insulated cooler box with a few healthy silver-grey river fish on ice, clean skin; 3. metal hand scale; 4. bamboo basket; 5. black rubber boots; 6. short wooden oar; 7. generic smartphone with a blurred abstract grey screen and no readable text; 8. checked cotton scarf; 9. plain stool."),
  ("PROP-B_SAMPLE", "Prop reference sheet (16:9, plain light-grey seamless background, soft even light, each item separate, three-quarter view, true-to-life scale): 1. plain white insulated cooler box; 2. clear sealable plastic sample bags with a healthy silver-grey river fish inside and blank white label areas; 3. small clear water sample bottle with blank cap; 4. plain cotton gloves; 5. clipboard with blank paper; 6. plain sealed white envelope, no text; 7. spiral notebook with blank pages and a pen."),
 ],
 scenes=SC,
)
P["global"] = P.pop("global_")

_NEG_V = "No subtitles, captions, text overlays, logo or watermark. No readable text on any paper, sign or screen. No sick, marked or dead fish. No extra people. No extra dialogue. No face morphing, wardrobe change or sudden location change. No lens flare, no cartoon style."
def _screen(sc):
    if "VERANDA" in sc["loc"]:
        return "Geography lock: the river is beyond the veranda rail; in two-shots the first-listed character of the scene's reference map stays frame-left."
    if "BOAT" in sc["loc"]:
        return "Geography lock: the bow points frame-right; in two-shots the first-listed character of the scene's reference map stays frame-left."
    if "MARKET" in sc["loc"]:
        return "Geography lock: the stall counter is on frame-right; in two-shots the first-listed character of the scene's reference map stays frame-left."
    return P["scene_screen_default"]
def _locks(sc):
    base = ["Wardrobe and props exactly as in the references.", "Nothing carries readable text, logos or printed words."]
    if "PIER" in sc["loc"] or "BOAT" in sc["loc"] or "MARKET" in sc["loc"]:
        base.append("Fish: only healthy-looking, clean silver-grey river fish.")
    return base
def _neg(sc):
    return _NEG_V if ("VERANDA" in sc["loc"]) else P["negative"]
P["scene_screen_default"] = P["screen"]
P["screen_fn"]=_screen; P["lock_fn"]=_locks; P["neg_fn"]=_neg
attach_props(P, {"PROP-A_FISHING": ("@Image7", "cast net, cooler with healthy fish, hand scale, basket, boots, oar, phone, scarf, stool"),
                 "PROP-B_SAMPLE": ("@Image8", "cooler box, blank sample bags and bottle, gloves, clipboard, sealed envelope, notebook")})

# ---- Packaging data (used by scripts/make_extras.py) ----
P["thumb"] = dict(
    refs="02 = CHAR-A (old fisherman), 04 = CHAR-B (grandson), 10_LOC-1_PIER_DAWN (pier and river), 17_PROP-A_FISHING (net, cooler, healthy fish).",
    grade_line="GRADE MEKONG MORNING TEAL-GOLD. One grade only: cool teal-grey river mist, warm gold light on the hills, weathered wood brown, silver fish, natural warm skin, soft filmic contrast, very light film grain.",
    composition="CHAR-A, an old fisherman, stands on a wooden river pier at dawn beside a white cooler of healthy silver-grey fish, looking toward the viewer with proud, quietly worried eyes; CHAR-B, his young grandson, stands close behind with a hand on the old man's shoulder; misty wide river and green hills behind, cool teal mist with warm gold first light, a lonely quiet mood.",
    neg_extra="no sick, marked or dead fish, no readable text on any cooler, bag or phone",
    mood_th="ลุงชาวประมงขายปลาไม่ได้ เพราะคนกลัว แต่ยังออกเรือทุกเช้า",
)
P["post"] = dict(
    titles=["ปลาที่ไม่มีใครซื้อ | ลุงชาวประมงยังออกเรือทุกเช้า ทั้งที่ไม่มีใครกล้าซื้อปลา",
            "คนกลัวปลา แต่ลุงยังออกเรือ 🎣 ปลาที่ไม่มีใครซื้อ",
            "ปลาที่ไม่มีใครซื้อ | รอผลตรวจ 7 วัน กับสิ่งที่ตาสอนหลาน"],
    caption=["ปลาเต็มลำ แต่ไม่มีใครซื้อ ไม่ใช่เพราะปลาไม่สด แต่เพราะทุกคนกลัว 🎣",
             "ตากลัวเหมือนกัน แต่ตาเลือกให้เจ้าหน้าที่มาเก็บตัวอย่าง แล้วรอผลไปด้วยกันกับหลาน",
             "\"ถ้าผลไม่ดี เราจะบอกก่อนใครค่ะ\"",
             "เรื่องแต่งแรงบันดาลใจจากข่าวความกังวลเรื่องสารปนเปื้อนในแม่น้ำ ไม่ได้อ้างถึงสถานที่หรือผลตรวจจริง",
             "🎬 คลิปนี้สร้างด้วย AI"],
    hashtags_full="#ปลาที่ไม่มีใครซื้อ #ชาวประมง #แม่น้ำ #ตากับหลาน #ครอบครัว #หนังสั้น #ละครสั้น #ดราม่า #เรื่องเล่าชีวิต #คนไทย #ภาคเหนือ #สิ่งแวดล้อม #น้ำใจ #AIvideo #AIgenerated #ShortFilm",
    hashtags_short="#ปลาที่ไม่มีใครซื้อ #ชาวประมง #หนังสั้น #ดราม่า #AIvideo",
    cautions=["ไม่ใส่ชื่อแม่น้ำ จังหวัด บริษัท หน่วยงาน หรือประเทศจริงในแคปชั่น",
              "ไม่ใช้แฮชแท็กข่าวหรือชื่อสถานที่จริง เพื่อไม่ให้ถูกเข้าใจว่าเป็นคลิปข่าว"],
)
