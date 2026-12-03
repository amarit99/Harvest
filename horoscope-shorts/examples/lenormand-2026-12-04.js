// ตัวอย่าง: ไพ่ยิปซี (เลอนอร์มองด์) ประจำวันศุกร์ที่ 4 ธ.ค. 2569
// ใช้: node render.js out.mp4 --data examples/lenormand-2026-12-04.js
// หรือคัดลอกเป็น data.js ข้าง index.html แล้วเปิดในเบราว์เซอร์
window.HOROSCOPE_DATA = {
  deck: "lenormand",
  date: "ประจำวันศุกร์ที่ 4 ธ.ค. 2569",
  days: [
    {day:"วันจันทร์",   short:"จ", dayColor:"#f5d547", card:"letter",  work:4, money:3, love:3, luckyColor:"ฟ้า",    luckyColorHex:"#5bb6f0", luckyNum:"2, 7",
     caption:"เอกสารที่รอ <em>ผ่านฉลุย</em>"},
    {day:"วันอังคาร",  short:"อ", dayColor:"#f49ac1", card:"clover",  work:3, money:4, love:3, luckyColor:"เขียว",  luckyColorHex:"#4fbf6a", luckyNum:"3, 6",
     caption:"มีโชคเล็ก ๆ <em>ลาภลอย</em> เข้ามา"},
    {day:"วันพุธ",     short:"พ", dayColor:"#4fbf6a", card:"birds",   work:4, money:3, love:4, luckyColor:"ชมพู",   luckyColorHex:"#f49ac1", luckyNum:"4, 8",
     caption:"มีคนทักมา <em>คุยถูกคอ</em>"},
    {day:"วันพฤหัสบดี",short:"พฤ",dayColor:"#f39a3d", card:"bear",    work:5, money:4, love:3, luckyColor:"แดง",    luckyColorHex:"#e0464e", luckyNum:"5, 9",
     caption:"ผู้ใหญ่ <em>หนุนหลัง</em> งานเด่น"},
    {day:"วันศุกร์",    short:"ศ", dayColor:"#5bb6f0", card:"heart",   work:3, money:3, love:5, luckyColor:"ขาว",    luckyColorHex:"#ffffff", luckyNum:"6, 1",
     caption:"ความรักหวาน <em>ใจฟู</em> ทั้งวัน"},
    {day:"วันเสาร์",    short:"ส", dayColor:"#9b6bd6", card:"key",     work:4, money:4, love:3, luckyColor:"เหลือง", luckyColorHex:"#f5d547", luckyNum:"0, 7",
     caption:"ปัญหาที่ค้าง <em>มีทางออก</em>"},
    {day:"วันอาทิตย์",  short:"อา",dayColor:"#e0464e", card:"ship",    work:3, money:3, love:4, luckyColor:"ม่วง",   luckyColorHex:"#9b6bd6", luckyNum:"1, 3",
     caption:"มีเกณฑ์ <em>ได้เดินทาง</em> พักใจ"}
  ]
};
