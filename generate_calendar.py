import base64
import calendar
import io
import os
import qrcode

BASE_URL = "https://rahmawatiaida26-gif.github.io/raymond-2027-k7x/"
EMBOSS_FULL_DIR = "/home/antigravity/raymond-2027/emboss_full"

# Exact Indonesian 2027 National Holidays ("Tanggal Merah") from user's reference photo
HOLIDAYS_2027 = {
    1: {1: "Tahun Baru Masehi", 5: "Isra Mi'raj"},
    2: {6: "Tahun Baru Imlek"},
    3: {9: "Hari Raya Nyepi", 10: "Idul Fitri 1448H", 11: "Idul Fitri 1448H", 26: "Wafat Yesus Kristus", 28: "Paskah"},
    4: {},
    5: {1: "Hari Buruh", 6: "Kenaikan Yesus Kristus", 16: "Idul Adha 1448H", 20: "Hari Raya Waisak"},
    6: {1: "Hari Lahir Pancasila", 6: "Tahun Baru Islam 1449H"},
    7: {},
    8: {15: "Maulid Nabi SAW", 17: "Hari Kemerdekaan RI"},
    9: {},
    10: {},
    11: {},
    12: {25: "Hari Raya Natal", 26: "Isra Mi'raj"},
}

HOLIDAY_FOOTNOTES = {
    1: "1 Jan: Tahun Baru Masehi · 5 Jan: Isra Mi'raj Nabi Muhammad SAW",
    2: "6 Feb: Tahun Baru Imlek 2578 Kongzili",
    3: "9 Mar: Nyepi · 10–11 Mar: Idul Fitri 1448H · 26 Mar: Wafat Yesus Kristus · 28 Mar: Paskah",
    4: "",
    5: "1 Mei: Hari Buruh · 6 Mei: Kenaikan Yesus Kristus · 16 Mei: Idul Adha · 20 Mei: Waisak",
    6: "1 Jun: Hari Lahir Pancasila · 6 Jun: Tahun Baru Islam 1449H",
    7: "",
    8: "15 Agu: Maulid Nabi Muhammad SAW · 17 Agu: Hari Kemerdekaan RI",
    9: "",
    10: "",
    11: "",
    12: "25 Des: Hari Raya Natal · 26 Des: Isra Mi'raj Nabi Muhammad SAW",
}

MONTHS = [
    {
        "num": 1,
        "name": "JANUARY",
        "abbr": "JAN",
        "theme": "A New Chapter",
        "tagline": "Every beginning deserves a little courage.",
        "note": "Tahun baru, kesempatan baru. Aku tahu ada banyak hal yang ingin kamu capai. Tapi jangan lupa menikmati prosesnya, ya. One step at a time, Ray!",
        "goal_q": "Apa tiga hal yang ingin kamu capai bulan ini?",
        "review_q": "Apa hal terbaik yang terjadi bulan ini?",
        "qr_kicker": "19 JAN · HAPPY BIRTHDAY, RAY!",
        "qr_sub": "Another year, another reason to celebrate you.",
        "qr_teaser": "Scan your code to unlock your birthday surprise.",
        "unlock": "Unlocks 19 Jan",
    },
    {
        "num": 2,
        "name": "FEBRUARY",
        "abbr": "FEB",
        "theme": "A Month to Reflect",
        "tagline": "Slow down, reconnect, and find your peace.",
        "note": "Ramadan datang lagi. Semoga bulan ini membawa lebih banyak ketenangan, kesabaran, dan kesempatan untuk menjadi pribadi yang lebih baik. Di tengah kesibukanmu, jangan lupa memberi ruang untuk hal-hal yang benar-benar berarti.",
        "goal_q": "Apa kebiasaan baik yang ingin kamu bangun selama Ramadan?",
        "review_q": "Apa hal paling berharga yang kamu pelajari bulan ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A little Ramadan treat for you.",
        "unlock": "Unlocks 1 Feb",
    },
    {
        "num": 3,
        "name": "MARCH",
        "abbr": "MAR",
        "theme": "A Time to Celebrate",
        "tagline": "May your heart be as full as your days.",
        "note": "Selamat Lebaran, Ray! Semoga segala hal baik yang kamu usahakan selama Ramadan bisa terus kamu bawa setelahnya. Nikmati waktu bersama keluarga, makanan enak, dan momen-momen sederhana. Jangan lupa sisakan tempat buat aku juga, ya. WKWK.",
        "goal_q": "Apa hal baik yang ingin kamu pertahankan setelah Ramadan?",
        "review_q": "Apa makna Ramadan dan Lebaran tahun ini buatmu?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "An Eid surprise, just for you.",
        "unlock": "Unlocks 1 Mar",
    },
    {
        "num": 4,
        "name": "APRIL",
        "abbr": "APR",
        "theme": "Progress Over Perfection",
        "tagline": "Done is sometimes better than perfect.",
        "note": "Untuk si pemilik standar tinggi, ingat bahwa nggak semuanya harus sempurna. Berani mencoba, salah, dan memperbaiki diri juga bagian dari kemajuan.",
        "goal_q": "Apa yang ingin kamu mulai tanpa menunggu sempurna?",
        "review_q": "Apa pelajaran paling berharga bulan ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A reward for showing up and trying.",
        "unlock": "Unlocks 1 Apr",
    },
    {
        "num": 5,
        "name": "MAY",
        "abbr": "MAY",
        "theme": "The Bigger Picture",
        "tagline": "Build a life, not just a résumé.",
        "note": "Aku tahu kamu sedang membangun banyak hal untuk masa depan. Semoga di tengah semua ambisi itu, kamu nggak lupa menikmati hidup yang sedang kamu jalani sekarang.",
        "goal_q": "Apa langkah yang mendekatkanmu pada impianmu?",
        "review_q": "Seberapa dekat kamu dengan tujuanmu bulan ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A little treat for the future builder.",
        "unlock": "Unlocks 1 May",
    },
    {
        "num": 6,
        "name": "JUNE",
        "abbr": "JUN",
        "theme": "Halfway, Still Growing",
        "tagline": "Look at you, making it this far.",
        "note": "Setengah tahun sudah berlalu! Apa pun yang berhasil atau belum berhasil kamu capai, jangan lupa menghargai usaha yang sudah kamu lakukan. I'm proud of you, Ray.",
        "reminder": "Some moments make an ordinary month feel a little more special. I wonder if you remember why.",
        "goal_q": "Apa prioritas terbesarmu untuk enam bulan ke depan?",
        "review_q": "Apa pencapaian yang paling kamu banggakan sejauh ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "Half-year celebration. You earned this.",
        "unlock": "Unlocks 1 Jun",
    },
    {
        "num": 7,
        "name": "JULY",
        "abbr": "JUL",
        "theme": "Three Years, Still Choosing You",
        "tagline": "3 years down, a lifetime to go.",
        "note": "Tiga tahun sudah kita berjalan bersama. Banyak hal yang berubah, banyak cerita yang kita lewati, dan masih banyak hal yang ingin kita bangun bersama. Terima kasih sudah menjadi bagian dari perjalanan ini. Semoga setelah tiga tahun, dan di tahun-tahun berikutnya, kita tetap saling memilih.",
        "goal_q": "Apa satu hal yang ingin kamu capai bulan ini?",
        "review_q": "Apa momen paling berkesan yang kita ciptakan bulan ini?",
        "qr_kicker": "♥ 21 JUL · OUR THIRD ANNIVERSARY",
        "qr_sub": "Three years of us.",
        "qr_teaser": "An anniversary surprise, obviously.",
        "unlock": "Letter 1 Jul · Voucher 21 Jul",
    },
    {
        "num": 8,
        "name": "AUGUST",
        "abbr": "AUG",
        "theme": "Room to Explore",
        "tagline": "There is still so much out there.",
        "note": "Jangan pernah kehilangan rasa penasaranmu. Tetap belajar, mencoba, berdiskusi, dan menemukan hal-hal baru. Dunia masih punya banyak cerita untuk kamu jelajahi.",
        "goal_q": "Pengalaman baru apa yang ingin kamu coba?",
        "review_q": "Apa hal baru yang kamu pelajari bulan ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "An invitation to make a new memory.",
        "unlock": "Unlocks 1 Aug",
    },
    {
        "num": 9,
        "name": "SEPTEMBER",
        "abbr": "SEP",
        "theme": "Stay Grounded",
        "tagline": "You can be ambitious and still take a breath.",
        "note": "Kalau pikiranmu sedang penuh, nggak apa-apa mengambil waktu untuk diri sendiri. Kamu nggak harus menyelesaikan semuanya sendirian. Don't forget to take a breath.",
        "goal_q": "Apa yang ingin kamu lakukan untuk menjaga keseimbangan hidup?",
        "review_q": "Apakah kamu sudah cukup memberi waktu untuk beristirahat?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A little pause from your busy mind.",
        "unlock": "Unlocks 1 Sep",
    },
    {
        "num": 10,
        "name": "OCTOBER",
        "abbr": "OCT",
        "theme": "The Things That Matter",
        "tagline": "Success means more when you have someone to share it with.",
        "note": "Jangan sampai terlalu sibuk mengejar masa depan hingga lupa menikmati hari ini. Semoga selalu ada waktu untuk makanan favorit, tawa sederhana, dan orang-orang tersayang.",
        "goal_q": "Hal apa yang ingin lebih kamu prioritaskan?",
        "review_q": "Momen sederhana apa yang paling membahagiakan?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A little reminder of the good things in life.",
        "unlock": "Unlocks 1 Oct",
    },
    {
        "num": 11,
        "name": "NOVEMBER",
        "abbr": "NOV",
        "theme": "Look How Far You've Come",
        "tagline": "You are closer than the person you used to be.",
        "note": "Lihat sejauh apa kamu sudah berjalan. Mungkin belum semua impian tercapai, tapi kamu sudah melewati banyak hal untuk sampai di sini. Give yourself some credit!",
        "goal_q": "Apa yang ingin kamu selesaikan sebelum akhir tahun?",
        "review_q": "Apa perubahan terbesar dalam dirimu tahun ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "A little reward before the final chapter.",
        "unlock": "Unlocks 1 Nov",
    },
    {
        "num": 12,
        "name": "DECEMBER",
        "abbr": "DEC",
        "theme": "A Year Worth Remembering",
        "tagline": "Some chapters deserve to be celebrated.",
        "note": "Kita sampai di penghujung tahun! Terima kasih sudah terus berusaha dan bertumbuh. Aku senang bisa menyaksikan perjalananmu, dan semoga tahun depan membawa lebih banyak hal baik untukmu.",
        "goal_q": "Apa yang ingin kamu wujudkan sebelum tahun berakhir?",
        "review_q": "Apa judul yang akan kamu berikan untuk tahun ini?",
        "qr_kicker": "MONTHLY SURPRISE",
        "qr_sub": "",
        "qr_teaser": "The final surprise of the year. Save this one.",
        "unlock": "Unlocks 1 Dec",
    },
]


def full_emboss_uri(month_num: int) -> str:
    path = os.path.join(EMBOSS_FULL_DIR, f"{month_num:02d}.jpg")
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def qr_data_uri(url: str) -> str:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=8,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#040426", back_color="#FFFFFF")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_calendar_grid(month_num: int) -> str:
    cal = calendar.Calendar(firstweekday=0).monthdayscalendar(2027, month_num)
    row_cls = "rows-6" if len(cal) == 6 else ("rows-4" if len(cal) == 4 else "rows-5")
    days_hdr = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    hols = HOLIDAYS_2027.get(month_num, {})
    footnote = HOLIDAY_FOOTNOTES.get(month_num, "")

    html = [f'<div class="cal-grid {row_cls}">']
    html.append('<div class="cal-row cal-head">')
    for i, d in enumerate(days_hdr):
        sun_cls = " holiday" if i == 6 else ""
        html.append(f'<div class="cal-dow{sun_cls}">{d}</div>')
    html.append("</div>")

    for week in cal:
        html.append('<div class="cal-row">')
        for i, day in enumerate(week):
            if day == 0:
                html.append('<div class="cal-cell empty"></div>')
                continue
            classes = ["cal-cell"]
            is_holiday = (i == 6) or (day in hols)
            if is_holiday:
                classes.append("holiday")
            badge = ""
            if month_num == 1 and day == 19:
                classes.append("special-bday")
                badge = '<span class="date-tag bday-tag">RAY\'S DAY</span>'
            elif month_num == 7 and day == 21:
                classes.append("special-anniv")
                badge = '<span class="date-tag anniv-tag">♥ OUR THIRD<br/>ANNIVERSARY</span>'
            # 30 June intentionally NOT marked per brief
            cls_str = " ".join(classes)
            html.append(
                f'<div class="{cls_str}"><span class="day-num">{day}</span>{badge}</div>'
            )
        html.append("</div>")
    html.append("</div>")

    if footnote:
        html.append(f'<div class="hol-footnote">{footnote}</div>')
    return "\n".join(html)


def build_month_page(m: dict) -> str:
    num = m["num"]
    qr_uri = qr_data_uri(f"{BASE_URL}{num:02d}.html")
    bg_uri = full_emboss_uri(num)
    cal_html = build_calendar_grid(num)

    reminder_html = ""
    if m.get("reminder"):
        reminder_html = f"""
        <div class="reminder-box">
          <div class="reminder-label">A LITTLE REMINDER</div>
          <p class="reminder-text">“{m['reminder']}”</p>
        </div>
        """
    qr_sub_html = f'<div class="qr-sub">{m["qr_sub"]}</div>' if m["qr_sub"] else ""

    return f"""
    <section class="page month-page">
      <img class="page-emboss-bg" src="{bg_uri}" alt="" />
      <div class="page-layer">
        <div class="spiral-zone"></div>
        <div class="page-inner">
          <!-- LEFT COLUMN: Modern Poppins Header + Calendar Grid + Goals & Review -->
          <div class="col-left">
            <header class="month-header">
              <div class="mh-top">
                <h1 class="month-name">{m['name']}</h1>
                <span class="year-pill">2027</span>
                <span class="chapter-num">{num:02d}/12</span>
              </div>
              <div class="mh-subrow">
                <span class="mh-theme">{m['theme']}</span>
                <span class="mh-dot">·</span>
                <span class="mh-tagline">{m['tagline']}</span>
              </div>
            </header>

            <div class="calendar-card">
              {cal_html}
            </div>

            <div class="prompts-row">
              <div class="prompt-card">
                <div class="prompt-head">
                  <span class="prompt-badge">01 {m['abbr']}</span>
                  <span class="prompt-title">Monthly Goals</span>
                </div>
                <div class="prompt-q">{m['goal_q']}</div>
                <div class="prompt-lines">
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                </div>
              </div>

              <div class="prompt-card">
                <div class="prompt-head">
                  <span class="prompt-badge burgundy">28 {m['abbr']}</span>
                  <span class="prompt-title">Monthly Review</span>
                </div>
                <div class="prompt-q">{m['review_q']}</div>
                <div class="prompt-lines">
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                  <div class="p-line"><span class="p-dot"></span><span class="p-rule"></span></div>
                </div>
              </div>
            </div>
          </div>

          <!-- RIGHT COLUMN: Empty Writable Notes Box + Personal Note + Navy QR Card -->
          <div class="col-right">
            <div class="notes-card">
              <div class="notes-head">
                <span class="notes-title">NOTES</span>
                <span class="notes-hint">Free space</span>
              </div>
              <div class="notes-lines">
                <div class="n-line"></div>
                <div class="n-line"></div>
                <div class="n-line"></div>
                <div class="n-line"></div>
                <div class="n-line"></div>
              </div>
            </div>

            <div class="note-card">
              <div class="note-label">A LITTLE NOTE FROM ME</div>
              <p class="note-body">{m['note']}</p>
              {reminder_html}
            </div>

            <div class="qr-card">
              <div class="qr-text">
                <div class="qr-kicker">{m['qr_kicker']}</div>
                {qr_sub_html}
                <div class="qr-teaser">{m['qr_teaser']}</div>
                <div class="qr-unlock">{m['unlock']}</div>
              </div>
              <div class="qr-box">
                <img src="{qr_uri}" alt="QR {m['name']}" />
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """


COVER_HTML = """
<section class="page cover-page">
  <div class="spiral-zone dark"></div>
  <div class="cover-inner">
    <div class="cover-center">
      <div class="cover-year">2027</div>
      <div class="cover-title">THE RAYMOND CALENDAR</div>
      <div class="cover-sub">--- 12 months of becoming, growing, and little surprises ---</div>
    </div>
    <div class="cover-footer">
      <span>FOR RAYMOND MAULANA</span>
      <span>·</span>
      <span>FROM AIDA</span>
    </div>
  </div>
</section>
"""

CLOSING_HTML = """
<section class="page closing-page">
  <div class="spiral-zone"></div>
  <div class="closing-inner">
    <div class="closing-pill">THE RAYMOND CALENDAR · 2027</div>
    <h2 class="closing-quote">“One year. Twelve chapters.<br/>Countless little things worth remembering.”</h2>
    <div class="closing-rule"></div>
    <div class="closing-sign">With love, Aida</div>
  </div>
</section>
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500;1,600&family=Poppins:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap');

:root {
  --navy: #040426;
  --navy-rich: #102147;
  --ivory: #F5F2EA;
  --silver: #D5D6DC;
  --white: #FFFFFF;
  --burgundy: #8B6874;
  --holiday-red: #B5333E;
  --gold: #DFC58E;
  --ink-soft: #4F5368;
}

@page {
  size: 210mm 148mm;
  margin: 0;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

html, body {
  width: 210mm;
  background: var(--ivory);
  font-family: 'Poppins', 'Liberation Sans', sans-serif;
  color: var(--navy);
}

.page {
  width: 210mm;
  height: 148mm;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
  background: var(--ivory);
}

.page:last-child {
  page-break-after: auto;
  break-after: auto;
}

/* Full-bleed 3D embossed relief spanning entire A5 sheet */
.page-emboss-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  z-index: 0;
  pointer-events: none;
}

.page-layer {
  position: relative;
  z-index: 1;
  width: 100%;
  height: 100%;
}

/* Safe zone for top spiral binding (11.5mm) */
.spiral-zone {
  height: 11.5mm;
  width: 100%;
}

/* ==================== COVER PAGE (Modern Navy + Gold like Ref 1) ==================== */
.cover-page {
  background: radial-gradient(circle at 50% 42%, #182E5E 0%, #0D1B3D 58%, #040426 100%);
  color: var(--gold);
}

.cover-inner {
  height: calc(148mm - 11.5mm);
  padding: 12mm 16mm 10mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  text-align: center;
}

.cover-center {
  margin-top: 16mm;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.cover-year {
  font-family: 'Poppins', sans-serif;
  font-size: 62pt;
  font-weight: 700;
  letter-spacing: 0.08em;
  line-height: 0.95;
  color: var(--gold);
  margin-bottom: 7mm;
}

.cover-title {
  font-family: 'Poppins', sans-serif;
  font-size: 13pt;
  font-weight: 600;
  letter-spacing: 0.34em;
  color: var(--gold);
  margin-bottom: 3.5mm;
}

.cover-sub {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 12pt;
  color: rgba(223, 197, 142, 0.85);
  letter-spacing: 0.03em;
}

.cover-footer {
  display: flex;
  align-items: center;
  gap: 3mm;
  font-size: 7pt;
  font-weight: 500;
  letter-spacing: 0.24em;
  color: rgba(245, 242, 234, 0.58);
}

/* ==================== MONTH PAGES (Full-Page Emboss + Clean Translucent Cards) ==================== */
.page-inner {
  height: calc(148mm - 11.5mm);
  padding: 3.5mm 9mm 7mm;
  display: grid;
  grid-template-columns: 114mm 1fr;
  gap: 5.5mm;
}

/* LEFT COLUMN */
.col-left {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 2.8mm;
  min-height: 0;
}

.month-header {
  display: flex;
  flex-direction: column;
  gap: 0.8mm;
}

.mh-top {
  display: flex;
  align-items: center;
  gap: 2.8mm;
}

.month-name {
  font-family: 'Poppins', sans-serif;
  font-size: 21pt;
  font-weight: 800;
  letter-spacing: 0.04em;
  line-height: 1;
  color: var(--navy);
}

.year-pill {
  background: var(--navy);
  color: var(--gold);
  font-size: 7pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  padding: 0.9mm 2.8mm;
  border-radius: 99px;
}

.chapter-num {
  margin-left: auto;
  font-size: 7pt;
  font-weight: 600;
  letter-spacing: 0.12em;
  color: var(--burgundy);
}

.mh-subrow {
  display: flex;
  align-items: baseline;
  gap: 2mm;
  flex-wrap: nowrap;
  overflow: hidden;
}

.mh-theme {
  font-family: 'Poppins', sans-serif;
  font-size: 7.4pt;
  font-weight: 600;
  color: var(--navy-rich);
  white-space: nowrap;
}

.mh-dot {
  color: var(--burgundy);
  font-size: 7pt;
}

.mh-tagline {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 9.2pt;
  color: var(--burgundy);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* Calendar Card (Translucent so full-page 3D emboss shows softly through!) */
.calendar-card {
  background: rgba(255, 255, 255, 0.72);
  border-radius: 3mm;
  padding: 2.6mm 3mm 2.2mm;
  border: 0.3mm solid rgba(4, 4, 38, 0.12);
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.cal-grid {
  display: flex;
  flex-direction: column;
  width: 100%;
  flex: 1;
  justify-content: space-between;
}

.cal-row {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  align-items: center;
}

.cal-head {
  padding-bottom: 1.2mm;
  margin-bottom: 0.5mm;
  border-bottom: 0.35mm solid rgba(4, 4, 38, 0.15);
}

.cal-dow {
  text-align: center;
  font-size: 6.2pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--ink-soft);
}

.cal-dow.holiday {
  color: var(--holiday-red);
}

.cal-cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 9mm;
  border-radius: 2mm;
}

.rows-6 .cal-cell {
  height: 7.5mm;
}

.rows-4 .cal-cell {
  height: 10.8mm;
}

.day-num {
  font-family: 'Poppins', sans-serif;
  font-size: 9.8pt;
  font-weight: 600;
  color: var(--navy);
  line-height: 1;
}

.cal-cell.holiday .day-num {
  color: var(--holiday-red);
  font-weight: 700;
}

.cal-cell.special-bday {
  background: var(--navy);
}
.cal-cell.special-bday .day-num {
  color: var(--gold);
  font-size: 8.8pt;
  font-weight: 700;
  margin-top: -0.5mm;
}

.cal-cell.special-anniv {
  background: rgba(139, 104, 116, 0.16);
  border: 0.35mm solid var(--burgundy);
}
.cal-cell.special-anniv .day-num {
  color: var(--navy);
  font-size: 8.4pt;
  font-weight: 700;
  margin-top: -0.4mm;
}

.date-tag {
  font-family: 'Poppins', sans-serif;
  font-size: 3.3pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  line-height: 1.05;
  text-align: center;
  margin-top: 0.45mm;
}

.bday-tag {
  color: var(--ivory);
}

.anniv-tag {
  color: var(--burgundy);
  font-size: 2.9pt;
  letter-spacing: 0.01em;
}

.hol-footnote {
  margin-top: 1.2mm;
  padding-top: 1mm;
  border-top: 0.25mm solid rgba(4, 4, 38, 0.1);
  font-size: 4.8pt;
  font-weight: 500;
  color: var(--holiday-red);
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* Bottom Left: Monthly Goals & Review Cards */
.prompts-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3mm;
}

.prompt-card {
  background: rgba(255, 255, 255, 0.78);
  border-radius: 2.8mm;
  padding: 2.3mm 3mm 2.5mm;
  border: 0.3mm solid rgba(4, 4, 38, 0.12);
  display: flex;
  flex-direction: column;
}

.prompt-head {
  display: flex;
  align-items: center;
  gap: 1.8mm;
  margin-bottom: 1mm;
}

.prompt-badge {
  background: var(--navy);
  color: var(--ivory);
  font-size: 5.2pt;
  font-weight: 700;
  letter-spacing: 0.06em;
  padding: 0.45mm 1.6mm;
  border-radius: 99px;
}

.prompt-badge.burgundy {
  background: var(--burgundy);
  color: var(--white);
}

.prompt-title {
  font-size: 6.2pt;
  font-weight: 700;
  color: var(--navy);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}

.prompt-q {
  font-size: 5.6pt;
  line-height: 1.32;
  color: var(--ink-soft);
  min-height: 5.4mm;
  margin-bottom: 1.4mm;
}

.prompt-lines {
  display: flex;
  flex-direction: column;
  gap: 3.6mm;
}

.p-line {
  display: flex;
  align-items: flex-end;
  gap: 1.6mm;
}

.p-dot {
  width: 1.6mm;
  height: 1.6mm;
  border-radius: 50%;
  border: 0.3mm solid var(--navy);
  flex-shrink: 0;
  margin-bottom: 0.3mm;
}

.p-rule {
  flex: 1;
  border-bottom: 0.3mm solid rgba(4, 4, 38, 0.22);
  height: 2mm;
}

/* RIGHT COLUMN */
.col-right {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 2.8mm;
  min-height: 0;
}

/* Top-Right: Empty Writable NOTES Box */
.notes-card {
  width: 100%;
  height: 45mm;
  background: rgba(255, 255, 255, 0.78);
  border-radius: 3mm;
  padding: 2.8mm 3.4mm 3.2mm;
  border: 0.3mm solid rgba(4, 4, 38, 0.12);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  flex-shrink: 0;
}

.notes-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 1mm;
}

.notes-title {
  font-family: 'Poppins', sans-serif;
  font-size: 6.4pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--navy);
}

.notes-hint {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 7.5pt;
  color: var(--burgundy);
}

.notes-lines {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding-top: 1.2mm;
}

.n-line {
  width: 100%;
  border-bottom: 0.3mm solid rgba(4, 4, 38, 0.2);
  height: 6.4mm;
}

/* Personal Note Card */
.note-card {
  flex: 1;
  background: rgba(255, 255, 255, 0.76);
  border-radius: 2.8mm;
  padding: 2.6mm 3.2mm;
  border: 0.3mm solid rgba(4, 4, 38, 0.12);
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.note-label {
  font-family: 'Poppins', sans-serif;
  font-size: 5.4pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--burgundy);
  margin-bottom: 1mm;
}

.note-body {
  font-family: 'Poppins', sans-serif;
  font-size: 6.3pt;
  line-height: 1.5;
  color: var(--navy);
  font-weight: 400;
}

.reminder-box {
  margin-top: 1.8mm;
  padding-top: 1.4mm;
  border-top: 0.25mm dashed var(--burgundy);
}

.reminder-label {
  font-size: 5pt;
  font-weight: 700;
  letter-spacing: 0.12em;
  color: var(--burgundy);
  margin-bottom: 0.3mm;
}

.reminder-text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 8pt;
  line-height: 1.25;
  color: var(--navy);
}

/* Midnight Navy QR Surprise Card */
.qr-card {
  background: linear-gradient(135deg, #0D1B3D 0%, #040426 100%);
  color: var(--ivory);
  border-radius: 3mm;
  padding: 2.6mm 3mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2.8mm;
  box-shadow: 0 1mm 3mm rgba(4, 4, 38, 0.16);
}

.qr-text {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 0.7mm;
}

.qr-kicker {
  font-family: 'Poppins', sans-serif;
  font-size: 5.4pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: var(--gold);
}

.qr-sub {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 7.8pt;
  color: var(--silver);
  line-height: 1.15;
}

.qr-teaser {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 9pt;
  line-height: 1.2;
  color: var(--white);
}

.qr-unlock {
  display: inline-block;
  align-self: flex-start;
  margin-top: 0.6mm;
  font-family: 'Poppins', sans-serif;
  font-size: 4.8pt;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ivory);
  background: rgba(139, 104, 116, 0.55);
  padding: 0.55mm 1.8mm;
  border-radius: 99px;
}

.qr-box {
  width: 21.5mm;
  height: 21.5mm;
  background: var(--white);
  border-radius: 1.8mm;
  padding: 1mm;
  flex-shrink: 0;
}

.qr-box img {
  width: 100%;
  height: 100%;
  display: block;
}

/* ==================== CLOSING PAGE ==================== */
.closing-page {
  background: var(--ivory);
  color: var(--navy);
}

.closing-inner {
  height: calc(148mm - 11.5mm);
  padding: 12mm 18mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}

.closing-pill {
  background: var(--navy);
  color: var(--gold);
  font-family: 'Poppins', sans-serif;
  font-size: 6.5pt;
  font-weight: 600;
  letter-spacing: 0.22em;
  padding: 1.4mm 4.5mm;
  border-radius: 99px;
  margin-bottom: 6mm;
}

.closing-quote {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 22pt;
  font-weight: 500;
  font-style: italic;
  line-height: 1.32;
  color: var(--navy);
  max-width: 145mm;
}

.closing-rule {
  width: 22mm;
  height: 0.5mm;
  background: var(--burgundy);
  margin: 6mm auto 5.5mm;
}

.closing-sign {
  font-family: 'Poppins', sans-serif;
  font-size: 8.5pt;
  font-weight: 500;
  letter-spacing: 0.12em;
  color: var(--ink-soft);
}
"""


def main():
    pages_html = [COVER_HTML]
    for m in MONTHS:
        pages_html.append(build_month_page(m))
    pages_html.append(CLOSING_HTML)

    full_html = f"""<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8" />
  <title>The Raymond Calendar 2027</title>
  <style>{CSS}</style>
</head>
<body>
  {''.join(pages_html)}
</body>
</html>
"""
    out_html = "/home/antigravity/raymond-2027/calendar_a5.html"
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Wrote {out_html} ({len(full_html)} bytes)")


if __name__ == "__main__":
    main()
