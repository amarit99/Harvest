# งานแต่งที่ผมไปส่งอาหาร — ชุด prompt สำหรับ Google Flow (ตอนเดียวจบ)

ใช้เทียบกับคลิปที่วาดด้วยโค้ด 17 คลิป ตัดต่อแล้วยาวประมาณ 2:00

## วิธีใช้ (อ่านก่อน)

- **อัตราส่วน:** 9:16 ทุกคลิป
- **คลิปที่มีป้าย 🔗 ต่อเฟรม:** ใช้ **Frames to Video** โดยใส่ **เฟรมสุดท้ายของคลิปก่อนหน้า** เป็นเฟรมแรก แล้ววาง prompt
- **คลิปที่มีป้าย 🆕 ฉากใหม่:** เริ่มคลิปใหม่ด้วย Text to Video หรือ Ingredients ไม่ต้องใช้เฟรมก่อนหน้า
- **ทุก prompt มีคำบรรยายตัวละครแบบเต็มอยู่แล้ว** ก๊อปทั้งก้อนไปวางได้เลย ไม่ต้องแก้
- **บทพูดภาษาไทยในเครื่องหมายคำพูด:** Veo จะพูดเอง ถ้าสำเนียงไม่ดี สร้างคลิปนั้นใหม่โดยลบประโยค `says in Thai` ออก แล้วผมจะพากย์ทับให้
- **เสียงบรรยาย ตัวหนังสือบนจอ การ์ดเวลา ซับ และเพลง:** ผมใส่เองตอนตัดต่อ
- **ส่งกลับมา:** ตั้งชื่อไฟล์ `W01.mp4` ถึง `W17.mp4` แล้วส่งมาในแชต

---

## 🔒 ล็อกตัวละคร (ฝังอยู่ในทุก prompt แล้ว เก็บไว้อ้างอิง)

| ตัวละคร | คำบรรยายที่ใช้ทุกครั้ง |
|---|---|
| **นัท** (ไรเดอร์) | `NAT: a Thai man aged 28, short messy black hair, round friendly face, bright green delivery-rider jacket with a small white rectangle patch on the chest, dark gray pants, black sneakers, carrying a green insulated food delivery bag` |
| **นัท** (ประธาน · ช่วงย้อนอดีต) | ใช้คำบรรยายเดียวกัน หน้าเหมือนเดิม |
| **แพรวา** (เจ้าสาว) | `PRAEWA: a Thai woman aged 27, long black hair in an elegant updo with a small silver tiara, white lace wedding gown with long sleeves, pearl earrings` |
| **แพรวา** (ชุดลำลอง · ช่วงย้อนอดีต) | `PRAEWA: the same Thai woman aged 27, long black hair down, cream blouse, jeans` |
| **กันต์** (เจ้าบ่าว) | `KAN: a Thai man aged 32, slicked-back black hair, thin mustache, ivory white tuxedo with a black bow tie, gold wristwatch, smug expression` |
| **ผู้จัดการใหญ่** | `MANAGER: a Thai woman aged 45, black hair in a neat bun, navy blue blazer with a gold name badge, white blouse, holding a black leather folder` |

**สไตล์ (ต่อท้ายทุก prompt แล้ว):** หัวกลมตาจุดแบบคลิปไรเดอร์ที่ได้ 118K แต่เพิ่มแสงเงานุ่ม ๆ ให้มีมิติ
`All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.`

---

## ช่วงเปิด · ห้ามใส่ฉากแนะนำตัว (0:00–0:35)

### W01 · 🆕 ฉากใหม่ · ไรเดอร์เดินเข้างานแต่ง
```
A luxurious hotel wedding ballroom with chandeliers, white flowers and a floral wedding backdrop. PRAEWA (a Thai woman aged 27, long black hair in an elegant updo with a small silver tiara, white lace wedding gown with long sleeves, pearl earrings) and KAN (a Thai man aged 32, slicked-back black hair, thin mustache, ivory white tuxedo with a black bow tie, gold wristwatch, smug expression) pose happily for photos in front of the backdrop. NAT (a Thai man aged 28, short messy black hair, round friendly face, bright green delivery-rider jacket with a small white rectangle patch on the chest, dark gray pants, black sneakers, carrying a green insulated food delivery bag) walks in from the left holding the food bag, then stops, frozen in shock, staring at the bride. The bride notices him and her smile freezes. Wide shot, all three clearly visible. Sound: soft wedding music, crowd chatter. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือบนจอ "ไปส่งข้าวงานแต่งแฟนเก่า" + VO "ออร์เดอร์สุดท้ายของวัน… คืองานแต่งของแฟนผมเอง"

### W02 · 🔗 ต่อเฟรม · เจ้าบ่าวไล่
```
Continue from the first frame. KAN (a Thai man aged 32, slicked-back black hair, thin mustache, ivory white tuxedo with a black bow tie, gold wristwatch, smug expression) steps toward NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch, carrying a green food delivery bag), points at him with a sneer and speaks. PRAEWA in her white lace wedding gown and tiara stays behind, looking away. Medium shot. Sound: music fades lower. KAN says in Thai: "ไรเดอร์เข้าประตูหน้าไม่ได้… ไปส่งประตูหลังโน่น". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W03 · 🔗 ต่อเฟรม · เจ้าสาวบอกไม่รู้จัก
```
Continue from the first frame. Close-up on PRAEWA (a Thai woman aged 27, long black hair in an elegant updo with a small silver tiara, white lace wedding gown, pearl earrings) as she turns her face away coldly, chin raised, and speaks without looking at NAT. NAT (green delivery-rider jacket, short messy black hair) stands still in the background, hurt. Sound: quiet room tone. PRAEWA says in Thai: "ไม่รู้จักค่ะ… แค่คนส่งของ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W04 · 🔗 ต่อเฟรม · โยนเหรียญ
```
Continue from the first frame. KAN (a Thai man aged 32, slicked-back black hair, thin mustache, ivory white tuxedo, gold wristwatch) pulls a handful of coins from his pocket and tosses them onto the red carpet at the feet of NAT (a Thai man aged 28, bright green delivery-rider jacket, carrying a green food delivery bag). The coins bounce and scatter. Wedding guests in the background laugh and raise their phones to film. Sound: coins clinking, mocking laughter. KAN says in Thai: "ทิป… ก้มเก็บเอาเองนะ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W05 · 🔗 ต่อเฟรม · คุกเข่าเก็บเหรียญ
```
Continue from the first frame. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch) slowly kneels on the red carpet and calmly picks up the coins one by one, his face quiet and composed, not crying. Guests around him laugh and film with phones. KAN in the ivory tuxedo smirks above him; PRAEWA in the white wedding gown looks away. Slow push-in on NAT's calm face. Sound: laughter, phone camera clicks. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** การ์ด "หนึ่งชั่วโมงต่อมา"

### W06 · 🆕 ฉากใหม่ · ฉากเอาคืนจากอนาคต
```
On the stage of the same luxurious hotel wedding ballroom with chandeliers, MANAGER (a Thai woman aged 45, black hair in a neat bun, navy blue blazer with a gold name badge, white blouse, holding a black leather folder) bows deeply and respectfully to NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch), who stands calmly with his hands at his sides. In the background KAN (ivory white tuxedo, thin mustache, slicked-back hair) and PRAEWA (white lace wedding gown, silver tiara) stare in total shock, mouths open. Dramatic spotlight on NAT. Sound: a deep dramatic boom, then silence. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผู้หญิงที่ทุกคนในงานเกรงใจ… ก้มหัวให้ไรเดอร์คนนี้" + การ์ด "ย้อนไปสามเดือนก่อน"

---

## ย้อนอดีต · ห้ามเล่าฉากที่เห็นแล้วซ้ำ (0:35–1:05)

### W07 · 🆕 ฉากใหม่ · แฟนเก็บกระเป๋าไป
```
Night, a small cramped rented room with a single bed and a desk fan. PRAEWA (the same Thai woman aged 27, long black hair down, cream blouse, jeans) zips up a suitcase and walks toward the door without looking back. NAT (a Thai man aged 28, short messy black hair, round friendly face, bright green delivery-rider jacket with a small white chest patch) sits on the edge of the bed holding his phone, looking up at her sadly. She stops at the door and speaks coldly. Sound: suitcase wheels, rain outside. PRAEWA says in Thai: "ฉันจะแต่งงานกับคนที่มีอนาคต… ไม่ใช่คนส่งข้าว". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W08 · 🆕 ฉากใหม่ · ได้รับมรดกโรงแรม
```
A quiet, elegant hotel lobby at night with marble floors. MANAGER (a Thai woman aged 45, black hair in a neat bun, navy blue blazer with a gold name badge, white blouse) bows and hands a black leather folder and a gold key card to NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch, holding his green food delivery bag), who looks stunned. Sound: soft piano music. MANAGER says in Thai: "คุณยายยกโรงแรมนี้ให้คุณคนเดียวค่ะ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "โรงแรม 5 ดาว · มรดกจากยาย"

### W09 · 🔗 ต่อเฟรม · ยังวิ่งงานต่อ
```
Continue from the first frame. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch) looks at the gold key card for a moment, then gently hands the folder back to MANAGER (navy blazer, neat bun), picks up his green food delivery bag, smiles slightly and walks out through the glass doors into the night. MANAGER watches him go, puzzled. Sound: soft piano. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผมยังไม่บอกใคร… ผมยังอยากรู้ว่าคนรอบตัว มองไรเดอร์คนหนึ่งยังไง"

### W10 · 🆕 ฉากใหม่ · ขี่ไปส่งงานแต่ง
```
Night city street. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch, green food delivery box on the back of his scooter) rides a green delivery scooter and stops in front of a grand illuminated hotel entrance decorated with white wedding flowers. He looks up at the building with a complicated expression. Sound: city traffic, scooter engine stopping. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** VO "สามเดือนต่อมา ออร์เดอร์หนึ่งพาผมกลับมาที่โรงแรมนี้… โรงแรมของผมเอง"

---

## เอาคืน · ต่อจากตอนคุกเข่าเก็บเหรียญ (1:05–2:00)

> **W11 ใช้เฟรมสุดท้ายของ W05** (นัทคุกเข่าเก็บเหรียญ) ไม่ใช่ของ W10

### W11 · 🔗 ต่อเฟรมจาก W05 · ลุกขึ้นพูด
```
Continue from the first frame. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch) stands up slowly holding the coins in his palm, looks KAN (ivory white tuxedo, thin mustache, slicked-back hair, gold wristwatch) straight in the eye with a calm, cool expression and speaks quietly. The laughter around them stops. Sound: silence falls. NAT says in Thai: "เหรียญพวกนี้… เก็บไว้จ่ายค่าห้องจัดเลี้ยงเถอะครับ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W12 · 🔗 ต่อเฟรม · ผู้จัดการเรียกท่านประธาน
```
Continue from the first frame. MANAGER (a Thai woman aged 45, black hair in a neat bun, navy blue blazer with a gold name badge, holding a black leather folder) hurries in from the side, stops beside NAT (bright green delivery-rider jacket, short messy black hair) and bows deeply to him. KAN (ivory white tuxedo, thin mustache) freezes; guests lower their phones in shock. Sound: a dramatic boom. MANAGER says in Thai: "ท่านประธานคะ… ขอโทษที่มาช้าค่ะ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "ท่านประธาน"

### W13 · 🔗 ต่อเฟรม · เจ้าสาวช็อก
```
Continue from the first frame. PRAEWA (a Thai woman aged 27, long black hair in an elegant updo with a small silver tiara, white lace wedding gown) steps forward, shocked, staring at NAT (bright green delivery-rider jacket, short messy black hair), her bouquet trembling in her hands. Behind her KAN in the ivory tuxedo starts sweating. Sound: tense low strings. PRAEWA says in Thai: "นัท…? โรงแรมนี้… เป็นของเธอเหรอ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W14 · 🔗 ต่อเฟรม · เปิดโปงเจ้าบ่าว
```
Continue from the first frame. MANAGER (a Thai woman aged 45, neat bun, navy blazer with gold name badge, black leather folder) turns to KAN (a Thai man aged 32, ivory white tuxedo, thin mustache, slicked-back hair) and speaks firmly. PRAEWA in the white wedding gown slowly turns to look at KAN in disbelief. KAN's smug face collapses. Sound: tense strings. MANAGER says in Thai: "คุณกันต์คะ… คุณเป็นแค่พนักงานขายแพ็กเกจงานแต่งของเรา ไม่ใช่ทายาทโรงแรมนะคะ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** ตัวหนังสือ "เซลส์ ไม่ใช่ทายาท!"

### W15 · 🔗 ต่อเฟรม · เจ้าบ่าวคุกเข่า
```
Continue from the first frame. KAN (a Thai man aged 32, ivory white tuxedo with a black bow tie, thin mustache, slicked-back hair) drops to his knees in front of NAT (bright green delivery-rider jacket, short messy black hair), hands pressed together, sweating and pleading. Guests gasp. Sound: gasps. KAN says in Thai: "ท่านประธาน… ผมขอโทษ อย่าไล่ผมออกเลยครับ". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W16 · 🔗 ต่อเฟรม · ของขวัญจากไรเดอร์
```
Continue from the first frame. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch) shakes his head gently, places the coins on the wedding cake table, looks at PRAEWA (white lace wedding gown, tiara) with a calm, kind but distant expression and speaks. Then he turns and walks away down the aisle as everyone watches in silence. Sound: soft emotional piano. NAT says in Thai: "งานคืนนี้ผมไม่คิดเงิน… ถือเป็นของขวัญจากไรเดอร์คนหนึ่ง". All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```

### W17 · 🆕 ฉากใหม่ · ขี่ออกไปในคืนนั้น
```
Night city street lit by warm streetlights. NAT (a Thai man aged 28, short messy black hair, bright green delivery-rider jacket with a small white chest patch, green food delivery box on the back of his scooter) rides his green delivery scooter away from the grand hotel, a small peaceful smile on his face, the city lights glowing behind him. Slow pull-back wide shot. Sound: gentle hopeful music, scooter engine. No dialogue. All characters are adults. Simple round-head cartoon style: big perfectly round heads, small black dot eyes, rosy pink cheeks, tiny simple mouths, thick dark outlines, simple rounded-rectangle bodies with short stubby arms and legs. Vector look with added depth: soft gradient shading, gentle highlights, soft drop shadows on the floor, subtle rim light, slightly blurred background for depth. Clean bright colors, smooth 2D animation, vertical 9:16. No on-screen text, no subtitles.
```
**ผมใส่:** VO "ผมไม่ได้อยากให้ใครคุกเข่า… ผมแค่อยากรู้ว่าใครจริงใจ" / "และคืนนั้น… ผมได้คำตอบแล้ว"

---

## ถ้า Flow ไม่ผ่านตัวกรอง
- **ฉากคุกเข่า (W05, W15):** เปลี่ยน `kneels` เป็น `crouches down`
- **ฉากโยนเหรียญ (W04):** เปลี่ยน `tosses them onto the red carpet` เป็น `drops them onto the floor`
- ถ้ายังไม่ผ่าน บอกเลขคลิปกับข้อความเตือนมา ผมจะเขียน prompt ใหม่ให้
