// ตัวอย่าง: ไพ่ทาโรต์ แบบครบ 8 หัวข้อ + ไพ่สรุป (ระวัง / คำแนะนำ) ประจำวันเสาร์ที่ 5 ธ.ค. 2569
// ใช้: node render.js out.mp4 --data examples/tarot-full-2026-12-05.js
// topics ที่ใช้ได้: work money love health study family travel luck (เลือกบางหัวข้อก็ได้)
// warn = สิ่งที่ต้องระวัง, tip = คำแนะนำจากไพ่ (ไม่ใส่ก็ได้ กล่องจะไม่แสดง)
window.HOROSCOPE_DATA = {
  deck: "tarot",
  date: "ประจำวันเสาร์ที่ 5 ธ.ค. 2569",
  topics: ["work","money","love","health","study","family","travel","luck"],
  days: [
    {day:"วันจันทร์", short:"จ", dayColor:"#f5d547", card:"star",
     work:4, money:3, love:4, health:3, study:5, family:4, travel:3, luck:4,
     luckyColor:"ขาว", luckyColorHex:"#ffffff", luckyNum:"2, 8",
     caption:"สายเรียน <em>สอบผ่าน</em> มีลุ้นทุน",
     warn:"นอนดึกจนพลังงานตก", tip:"จัดตารางอ่านหนังสือให้ชัด"},
    {day:"วันอังคาร", short:"อ", dayColor:"#f49ac1", card:"chariot",
     work:5, money:3, love:2, health:3, study:3, family:3, travel:5, luck:3,
     luckyColor:"แดง", luckyColorHex:"#e0464e", luckyNum:"3, 9",
     caption:"มีเกณฑ์ <em>ย้ายงาน/เดินทางไกล</em>",
     warn:"ใจร้อนกับคนใกล้ตัว", tip:"ฟังให้จบก่อนตอบ"},
    {day:"วันพุธ", short:"พ", dayColor:"#4fbf6a", card:"magician",
     work:4, money:4, love:3, health:4, study:4, family:3, travel:3, luck:3,
     luckyColor:"เหลือง", luckyColorHex:"#f5d547", luckyNum:"4, 5",
     caption:"ทักษะใหม่ <em>ต่อยอดเป็นเงิน</em>",
     warn:"รับปากงานเกินตัว", tip:"เลือกทำทีละเรื่องให้สุด"},
    {day:"วันพฤหัสบดี", short:"พฤ", dayColor:"#f39a3d", card:"empress",
     work:3, money:4, love:4, health:4, study:3, family:5, travel:3, luck:4,
     luckyColor:"เขียว", luckyColorHex:"#4fbf6a", luckyNum:"1, 5",
     caption:"ผู้ใหญ่ในบ้าน <em>ให้คุณ</em>",
     warn:"ใช้เงินกับของไม่จำเป็น", tip:"ใช้เวลากับครอบครัวมากขึ้น"},
    {day:"วันศุกร์", short:"ศ", dayColor:"#5bb6f0", card:"lovers",
     work:3, money:3, love:5, health:3, study:3, family:4, travel:4, luck:3,
     luckyColor:"ชมพู", luckyColorHex:"#f49ac1", luckyNum:"6, 7",
     caption:"คนโสด <em>มีคนเข้ามา</em>",
     warn:"คิดมากจนเครียดสะสม", tip:"ออกไปเดินรับลมบ้าง"},
    {day:"วันเสาร์", short:"ส", dayColor:"#9b6bd6", card:"wheel",
     work:3, money:4, love:3, health:3, study:3, family:3, travel:4, luck:5,
     luckyColor:"ฟ้า", luckyColorHex:"#5bb6f0", luckyNum:"0, 7",
     caption:"โชคฟลุค <em>มาแบบไม่ตั้งตัว</em>",
     warn:"เสี่ยงดวงจนเกินงบ", tip:"เสี่ยงแต่พอดี ใช้สติคุมใจ"},
    {day:"วันอาทิตย์", short:"อา", dayColor:"#e0464e", card:"temperance",
     work:3, money:2, love:4, health:4, study:4, family:3, travel:2, luck:2,
     luckyColor:"ส้ม", luckyColorHex:"#f39a3d", luckyNum:"1, 6",
     caption:"ค่อยเป็นค่อยไป <em>ได้ผลกว่า</em>",
     warn:"ลงทุนตามกระแสคนอื่น", tip:"เก็บออมก่อนค่อยใช้"}
  ]
};
