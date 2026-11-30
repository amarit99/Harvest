# งานแต่งที่ผมไปส่งอาหาร — ชุด prompt Flow แบบคนแสดงจริง (17 คลิป)

ตอนเดียวจบ ตัดต่อแล้วยาวประมาณ 2:00 ทุกตัวละครเป็นคนสมมติ เป็นผู้ใหญ่ ไม่มีโลโก้แบรนด์จริง

## วิธีใช้

| ป้าย | ทำยังไง |
|---|---|
| 🔗 **ต่อเฟรม** | Frames to Video → ใส่ **เฟรมสุดท้ายของคลิปก่อนหน้า** เป็นเฟรมแรก → วาง prompt |
| 🧩 **ฉากใหม่ + ingredient** | Ingredients to Video → ใส่ **ภาพหน้าตัวละคร** ที่บอกไว้ในคลิปนั้น → วาง prompt |
| ⭐ **W01** | Text to Video → วาง prompt อย่างเดียว |

**หลังได้ W01 ที่ชอบแล้ว:** แคปภาพหน้าชัด ๆ เก็บไว้ 3 ภาพ ตั้งชื่อ `face_nat` `face_praewa` `face_kan`
**หลังได้ W06:** แคปหน้าผู้จัดการเก็บไว้อีก 1 ภาพ ตั้งชื่อ `face_manager`

- **บทพูดไทยในเครื่องหมายคำพูด:** Veo พูดเอง ถ้าสำเนียงเพี้ยน สร้างคลิปนั้นใหม่ แล้วเปลี่ยนประโยค `X says in Thai: "..."` เป็น `X speaks, but no audible dialogue.` ผมจะพากย์ทับให้
- **เสียงบรรยาย ตัวหนังสือบนจอ การ์ดเวลา ซับ และเพลง:** ผมใส่เองตอนตัดต่อ
- **ส่งกลับมา:** ตั้งชื่อไฟล์ `W01.mp4` ถึง `W17.mp4`

---

## 🔒 ล็อกตัวละคร (ฝังอยู่ในทุก prompt แล้ว)

| ตัวละคร | คำบรรยาย |
|---|---|
| **นัท** | `a Thai food delivery rider aged 28 with short messy black hair and a kind tired face, wearing a plain bright green rider jacket with no logo and dark gray pants` |
| **แพรวา** (เจ้าสาว) | `a Thai bride aged 27 with long black hair in an elegant updo, a small silver tiara, a white lace long-sleeve wedding gown and pearl earrings` |
| **แพรวา** (ชุดลำลอง) | `the same Thai woman aged 27 with long black hair worn down, a cream blouse and blue jeans` |
| **กันต์** (เจ้าบ่าว) | `a Thai groom aged 32 with slicked-back black hair, a thin black mustache, an ivory white tuxedo with a black bow tie and a gold wristwatch` |
| **ผู้จัดการ** | `a Thai female hotel general manager aged 45 with black hair in a neat bun, a navy blue blazer with a gold name badge, a white blouse, holding a black leather folder` |

**ต่อท้ายทุก prompt:** `Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.`

---

## ช่วงเปิด (0:00–0:35)

### W01 · ⭐ Text to Video · ไรเดอร์หยุดยืนช็อก
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. A luxurious hotel wedding ballroom with crystal chandeliers, white flower arches and a red carpet aisle. A Thai bride aged 27 with long black hair in an elegant updo, a small silver tiara, a white lace long-sleeve wedding gown and pearl earrings, stands beside a Thai groom aged 32 with slicked-back black hair, a thin black mustache, an ivory white tuxedo with a black bow tie and a gold wristwatch; they pose for the wedding photographer. In the foreground, a Thai food delivery rider aged 28 with short messy black hair and a kind tired face, wearing a plain bright green rider jacket with no logo and dark gray pants, walks in holding a green insulated food delivery bag, then STOPS about four meters away from the couple on the red carpet and stays there, frozen, his eyes wide and his face pale with shock, staring at the bride. He does not walk closer. The bride sees him and her smile slowly freezes; the groom glances at the rider with a cold dismissive smirk. Camera slowly pushes in on the rider's shocked face with the couple blurred in the background. Warm golden ballroom lighting. Sound: soft wedding music and chatter, then the music quietly fades. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "ไปส่งข้าวงานแต่งแฟนเก่า" + VO "ออร์เดอร์สุดท้ายของวัน… คืองานแต่งของแฟนผมเอง"

### W02 · 🔗 ต่อเฟรม · เจ้าบ่าวไล่
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame in the same hotel wedding ballroom. The groom (a Thai man aged 32, slicked-back black hair, thin black mustache, ivory white tuxedo with a black bow tie, gold wristwatch) walks up to the delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo, holding a green food delivery bag), looks him up and down with contempt and points toward the side exit. The bride in her white lace wedding gown and silver tiara stays back, looking away. Medium shot over the rider's shoulder. Sound: the wedding music lowers, guests murmur. The groom says in Thai: "ไรเดอร์เข้าประตูหน้าไม่ได้… ไปส่งประตูหลังโน่น". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W03 · 🔗 ต่อเฟรม · เจ้าสาวบอกไม่รู้จัก
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. Close-up of the bride (a Thai woman aged 27, long black hair in an elegant updo, small silver tiara, white lace wedding gown, pearl earrings) as she turns her face away coldly, chin raised, refusing to look at the delivery rider. In the soft-focus background the rider (plain bright green rider jacket, short messy black hair) stands still, hurt. Sound: quiet room tone. The bride says in Thai: "ไม่รู้จักค่ะ… แค่คนส่งของ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W04 · 🔗 ต่อเฟรม · โยนเหรียญ
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame in the wedding ballroom. The groom (a Thai man aged 32, slicked-back black hair, thin black mustache, ivory white tuxedo, gold wristwatch) pulls a handful of coins from his pocket and drops them onto the red carpet in front of the delivery rider (a Thai man aged 28, plain bright green rider jacket with no logo, holding a green food delivery bag). The coins bounce and roll. Wedding guests behind them laugh and raise their phones to film. Sound: coins clinking on the floor, mocking laughter. The groom says in Thai: "ทิป… ก้มเก็บเอาเองนะ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W05 · 🔗 ต่อเฟรม · ก้มเก็บเหรียญ
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo) slowly crouches down on the red carpet and calmly picks up the coins one by one. His face is quiet and composed, not crying. Guests around him laugh and film with their phones; the groom in the ivory tuxedo smirks above him; the bride in the white wedding gown looks away. Slow push-in on the rider's calm face. Sound: laughter, phone camera clicks. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** การ์ด "หนึ่งชั่วโมงต่อมา"

### W06 · 🧩 ฉากใหม่ · ใส่ `face_nat` `face_praewa` `face_kan` · ฉากเอาคืนจากอนาคต
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. On the stage of the same luxurious hotel wedding ballroom with crystal chandeliers, a Thai female hotel general manager aged 45 with black hair in a neat bun, a navy blue blazer with a gold name badge and a white blouse, holding a black leather folder, bows deeply and respectfully to the delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo), who stands calmly with his hands at his sides. In the background the groom (ivory white tuxedo, thin black mustache, slicked-back hair) and the bride (white lace wedding gown, silver tiara) stare in total shock, mouths open. A dramatic spotlight falls on the rider. Sound: a deep dramatic boom, then silence. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผู้หญิงที่ทุกคนในงานเกรงใจ… ก้มหัวให้ไรเดอร์คนนี้" + การ์ด "ย้อนไปสามเดือนก่อน"
**หลังได้คลิปนี้:** แคปหน้าผู้จัดการเก็บไว้เป็น `face_manager`

---

## ย้อนอดีต (0:35–1:05)

### W07 · 🧩 ฉากใหม่ · ใส่ `face_nat` `face_praewa` · แฟนเก็บกระเป๋าไป
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Night, a small cramped rented room with a single bed, a desk fan and rain on the window. The same Thai woman aged 27 with long black hair worn down, a cream blouse and blue jeans, zips up a suitcase and walks toward the door without looking back. The delivery rider (a Thai man aged 28, short messy black hair, kind tired face, plain bright green rider jacket with no logo) sits on the edge of the bed holding his phone, looking up at her sadly. She stops at the door and speaks coldly over her shoulder. Sound: suitcase wheels, rain. She says in Thai: "ฉันจะแต่งงานกับคนที่มีอนาคต… ไม่ใช่คนส่งข้าว". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W08 · 🧩 ฉากใหม่ · ใส่ `face_nat` `face_manager` · ได้รับมรดกโรงแรม
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. A quiet, elegant five-star hotel lobby at night with marble floors and warm lamps. The Thai female hotel general manager aged 45 (black hair in a neat bun, navy blue blazer with a gold name badge, white blouse) bows and hands a black leather folder and a gold key card to the delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo, holding a green food delivery bag), who looks stunned. Sound: soft piano music. The manager says in Thai: "คุณยายยกโรงแรมนี้ให้คุณคนเดียวค่ะ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "โรงแรม 5 ดาว · มรดกจากยาย"

### W09 · 🔗 ต่อเฟรม · ยังวิ่งงานต่อ
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame in the hotel lobby. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo) looks at the gold key card for a long moment, then gently hands the folder back to the hotel manager (navy blazer, neat bun), picks up his green food delivery bag, gives a small smile and walks out through the glass doors into the night. The manager watches him go, puzzled. Sound: soft piano. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผมยังไม่บอกใคร… ผมอยากรู้ว่าคนรอบตัว มองไรเดอร์คนหนึ่งยังไง"

### W10 · 🧩 ฉากใหม่ · ใส่ `face_nat` · ขี่มาถึงโรงแรม
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Night city street. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo, a green delivery box on the back of his scooter) rides a small green delivery scooter and stops in front of a grand illuminated hotel entrance decorated with white wedding flowers. He takes off his helmet and looks up at the building with a complicated, quiet expression. Sound: city traffic, the scooter engine stopping. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** VO "สามเดือนต่อมา ออร์เดอร์หนึ่งพาผมกลับมาที่โรงแรมนี้… โรงแรมของผมเอง"

---

## เอาคืน (1:05–2:00)

> **W11 ใช้เฟรมสุดท้ายของ W05** (ฉากก้มเก็บเหรียญ) ไม่ใช่ของ W10

### W11 · 🔗 ต่อเฟรมจาก W05 · ลุกขึ้นพูด
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame in the wedding ballroom. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo) stands up slowly holding the coins in his palm, looks the groom (ivory white tuxedo, thin black mustache, slicked-back hair, gold wristwatch) straight in the eye with a calm, cool expression and speaks quietly. The laughter around them stops. Sound: silence falls over the room. The rider says in Thai: "เหรียญพวกนี้… เก็บไว้จ่ายค่าห้องจัดเลี้ยงเถอะครับ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W12 · 🔗 ต่อเฟรม · ผู้จัดการเรียกท่านประธาน
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The Thai female hotel general manager aged 45 (black hair in a neat bun, navy blue blazer with a gold name badge, holding a black leather folder) hurries in from the side, stops beside the delivery rider (plain bright green rider jacket with no logo, short messy black hair) and bows deeply to him. The groom in the ivory tuxedo freezes; guests slowly lower their phones in shock. Sound: a deep dramatic boom. The manager says in Thai: "ท่านประธานคะ… ขอโทษที่มาช้าค่ะ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "ท่านประธาน"

### W13 · 🔗 ต่อเฟรม · เจ้าสาวช็อก
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The bride (a Thai woman aged 27, long black hair in an elegant updo, small silver tiara, white lace wedding gown, pearl earrings) steps forward in shock, staring at the delivery rider (plain bright green rider jacket, short messy black hair), her bouquet trembling in her hands. Behind her the groom in the ivory tuxedo starts sweating. Sound: tense low strings. The bride says in Thai: "นัท…? โรงแรมนี้… เป็นของเธอเหรอ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W14 · 🔗 ต่อเฟรม · เปิดโปงเจ้าบ่าว
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The hotel general manager (a Thai woman aged 45, neat bun, navy blazer with gold name badge, black leather folder) turns to the groom (a Thai man aged 32, ivory white tuxedo, thin black mustache, slicked-back hair) and speaks firmly. The bride in the white wedding gown slowly turns to look at the groom in disbelief. The groom's smug face collapses. Sound: tense strings. The manager says in Thai: "คุณกันต์คะ… คุณเป็นแค่พนักงานขายแพ็กเกจงานแต่งของเรา ไม่ใช่ทายาทโรงแรมนะคะ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "เซลส์ ไม่ใช่ทายาท!"

### W15 · 🔗 ต่อเฟรม · เจ้าบ่าวขอโทษ
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The groom (a Thai man aged 32, ivory white tuxedo with a black bow tie, thin black mustache, slicked-back hair) crouches down in front of the delivery rider (plain bright green rider jacket, short messy black hair), hands pressed together in a pleading gesture, sweating. Guests gasp. Sound: gasps. The groom says in Thai: "ท่านประธาน… ผมขอโทษ อย่าไล่ผมออกเลยครับ". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W16 · 🔗 ต่อเฟรม · ของขวัญจากไรเดอร์
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Continue from the first frame. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo) gently shakes his head, places the coins on the wedding cake table, looks at the bride (white lace wedding gown, silver tiara) with a calm, kind but distant expression and speaks. Then he turns and walks away down the red carpet as everyone watches in silence. Sound: soft emotional piano. The rider says in Thai: "งานคืนนี้ผมไม่คิดเงิน… ถือเป็นของขวัญจากไรเดอร์คนหนึ่ง". Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```

### W17 · 🧩 ฉากใหม่ · ใส่ `face_nat` · ขี่ออกไปในคืนนั้น
```
Photorealistic cinematic vertical short drama, 9:16. All characters are fictional adults. Night city street lit by warm streetlights. The delivery rider (a Thai man aged 28, short messy black hair, plain bright green rider jacket with no logo, a green delivery box on the back of his scooter) puts on his helmet and rides his small green delivery scooter away from the grand illuminated hotel, a small peaceful smile on his face, city lights glowing behind him. Slow pull-back wide shot. Sound: gentle hopeful music, the scooter engine. No dialogue. Natural skin texture, shallow depth of field, cinematic color grading. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผมไม่ได้อยากให้ใครคุกเข่า… ผมแค่อยากรู้ว่าใครจริงใจ" / "และคืนนั้น… ผมได้คำตอบแล้ว"

---

## ถ้าไม่ผ่านตัวกรอง
- **W04:** เปลี่ยน `drops them onto the red carpet in front of` เป็น `places them on the floor near`
- **W15:** ตัดคำว่า `crouches down` ให้เหลือ `stands with his head bowed, hands pressed together`
- ถ้ายังไม่ผ่าน บอกเลขคลิปกับข้อความเตือนมา ผมจะเขียน prompt ใหม่ให้ทันที
