import base64
import calendar
import glob
import io
import os
import qrcode

BASE_URL = "https://rahmawatiaida26-gif.github.io/raymond-2027-k7x/"
ART_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/12cb7e02-fb9d-4ee3-85e5-0707768ed204"

# Delicate editorial doodle accents beside polaroid (inspired by reference)
DOODLE_SPARKLE = """<svg viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M14 2l1.8 7.2L23 11l-7.2 1.8L14 20l-1.8-7.2L5 11l7.2-1.8L14 2z" stroke="#040426" stroke-width="1.1" fill="#F5F2EA"/>
  <circle cx="22" cy="21" r="1.4" fill="#8B6874"/>
</svg>"""

DOODLE_PLANE = """<svg viewBox="0 0 32 28" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M3 14L28 4l-7 20-6-7-12-3z" stroke="#040426" stroke-width="1.2" stroke-linejoin="round" fill="#F5F2EA"/>
  <path d="M28 4L15 17" stroke="#040426" stroke-width="1.1"/>
</svg>"""

DOODLE_HEART = """<svg viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M14 22c-6-4.5-10-8-10-12.5A5.5 5.5 0 0 1 14 6.2 5.5 5.5 0 0 1 24 9.5C24 14 20 17.5 14 22z" stroke="#8B6874" stroke-width="1.3" fill="#F5F2EA"/>
</svg>"""

MONTHS = [
    {
        "num": 1,
        "name": "January",
        "abbr": "Jan",
        "theme": "A New Chapter",
        "tagline": "Every beginning deserves a little courage.",
        "note": "Tahun baru, kesempatan baru. Aku tahu ada banyak hal yang ingin kamu capai. Tapi jangan lupa menikmati prosesnya, ya. One step at a time, Ray!",
        "goal_q": "Apa tiga hal yang ingin kamu capai bulan ini?",
        "review_q": "Apa hal terbaik yang terjadi bulan ini?",
        "qr_kicker": "19 JAN · HAPPY BIRTHDAY, RAY!",
        "qr_sub": "Another year, another reason to celebrate you.",
        "qr_teaser": "Scan your code to unlock your birthday surprise.",
        "unlock": "Unlocks 19 Jan",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_01_january",
    },
    {
        "num": 2,
        "name": "February",
        "abbr": "Feb",
        "theme": "A Month to Reflect",
        "tagline": "Slow down, reconnect, and find your peace.",
        "note": "Ramadan datang lagi. Semoga bulan ini membawa lebih banyak ketenangan, kesabaran, dan kesempatan untuk menjadi pribadi yang lebih baik. Di tengah kesibukanmu, jangan lupa memberi ruang untuk hal-hal yang benar-benar berarti.",
        "goal_q": "Apa kebiasaan baik yang ingin kamu bangun selama Ramadan?",
        "review_q": "Apa hal paling berharga yang kamu pelajari bulan ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A little Ramadan treat for you.",
        "unlock": "Unlocks 1 Feb",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_02_february",
    },
    {
        "num": 3,
        "name": "March",
        "abbr": "Mar",
        "theme": "A Time to Celebrate",
        "tagline": "May your heart be as full as your days.",
        "note": "Selamat Lebaran, Ray! Semoga segala hal baik yang kamu usahakan selama Ramadan bisa terus kamu bawa setelahnya. Nikmati waktu bersama keluarga, makanan enak, dan momen-momen sederhana. Jangan lupa sisakan tempat buat aku juga, ya. WKWK.",
        "goal_q": "Apa hal baik yang ingin kamu pertahankan setelah Ramadan?",
        "review_q": "Apa makna Ramadan dan Lebaran tahun ini buatmu?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "An Eid surprise, just for you.",
        "unlock": "Unlocks 1 Mar",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_03_march",
    },
    {
        "num": 4,
        "name": "April",
        "abbr": "Apr",
        "theme": "Progress Over Perfection",
        "tagline": "Done is sometimes better than perfect.",
        "note": "Untuk si pemilik standar tinggi, ingat bahwa nggak semuanya harus sempurna. Berani mencoba, salah, dan memperbaiki diri juga bagian dari kemajuan.",
        "goal_q": "Apa yang ingin kamu mulai tanpa menunggu sempurna?",
        "review_q": "Apa pelajaran paling berharga bulan ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A reward for showing up and trying.",
        "unlock": "Unlocks 1 Apr",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_04_april",
    },
    {
        "num": 5,
        "name": "May",
        "abbr": "May",
        "theme": "The Bigger Picture",
        "tagline": "Build a life, not just a résumé.",
        "note": "Aku tahu kamu sedang membangun banyak hal untuk masa depan. Semoga di tengah semua ambisi itu, kamu nggak lupa menikmati hidup yang sedang kamu jalani sekarang.",
        "goal_q": "Apa langkah yang mendekatkanmu pada impianmu?",
        "review_q": "Seberapa dekat kamu dengan tujuanmu bulan ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A little treat for the future builder.",
        "unlock": "Unlocks 1 May",
        "doodle": DOODLE_PLANE,
        "photo_prefix": "cal_05_may",
    },
    {
        "num": 6,
        "name": "June",
        "abbr": "Jun",
        "theme": "Halfway, Still Growing",
        "tagline": "Look at you, making it this far.",
        "note": "Setengah tahun sudah berlalu! Apa pun yang berhasil atau belum berhasil kamu capai, jangan lupa menghargai usaha yang sudah kamu lakukan. I'm proud of you, Ray.",
        "reminder": "Some moments make an ordinary month feel a little more special. I wonder if you remember why.",
        "goal_q": "Apa prioritas terbesarmu untuk enam bulan ke depan?",
        "review_q": "Apa pencapaian yang paling kamu banggakan sejauh ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "Half-year celebration. You earned this.",
        "unlock": "Unlocks 1 Jun",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_06_june",
    },
    {
        "num": 7,
        "name": "July",
        "abbr": "Jul",
        "theme": "Three Years, Still Choosing You",
        "tagline": "3 years down, a lifetime to go.",
        "note": "Tiga tahun sudah kita berjalan bersama. Banyak hal yang berubah, banyak cerita yang kita lewati, dan masih banyak hal yang ingin kita bangun bersama. Terima kasih sudah menjadi bagian dari perjalanan ini. Semoga setelah tiga tahun, dan di tahun-tahun berikutnya, kita tetap saling memilih.",
        "goal_q": "Apa satu hal yang ingin kamu capai bulan ini?",
        "review_q": "Apa momen paling berkesan yang kita ciptakan bulan ini?",
        "qr_kicker": "♥ 21 JUL · OUR THIRD ANNIVERSARY",
        "qr_sub": "Three years of us.",
        "qr_teaser": "An anniversary surprise, obviously.",
        "unlock": "Letter 1 Jul · Voucher 21 Jul",
        "doodle": DOODLE_HEART,
        "photo_prefix": "cal_07_july",
    },
    {
        "num": 8,
        "name": "August",
        "abbr": "Aug",
        "theme": "Room to Explore",
        "tagline": "There is still so much out there.",
        "note": "Jangan pernah kehilangan rasa penasaranmu. Tetap belajar, mencoba, berdiskusi, dan menemukan hal-hal baru. Dunia masih punya banyak cerita untuk kamu jelajahi.",
        "goal_q": "Pengalaman baru apa yang ingin kamu coba?",
        "review_q": "Apa hal baru yang kamu pelajari bulan ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "An invitation to make a new memory.",
        "unlock": "Unlocks 1 Aug",
        "doodle": DOODLE_PLANE,
        "photo_prefix": "cal_08_august",
    },
    {
        "num": 9,
        "name": "September",
        "abbr": "Sep",
        "theme": "Stay Grounded",
        "tagline": "You can be ambitious and still take a breath.",
        "note": "Kalau pikiranmu sedang penuh, nggak apa-apa mengambil waktu untuk diri sendiri. Kamu nggak harus menyelesaikan semuanya sendirian. Don't forget to take a breath.",
        "goal_q": "Apa yang ingin kamu lakukan untuk menjaga keseimbangan hidup?",
        "review_q": "Apakah kamu sudah cukup memberi waktu untuk beristirahat?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A little pause from your busy mind.",
        "unlock": "Unlocks 1 Sep",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_09_september",
    },
    {
        "num": 10,
        "name": "October",
        "abbr": "Oct",
        "theme": "The Things That Matter",
        "tagline": "Success means more when you have someone to share it with.",
        "note": "Jangan sampai terlalu sibuk mengejar masa depan hingga lupa menikmati hari ini. Semoga selalu ada waktu untuk makanan favorit, tawa sederhana, dan orang-orang tersayang.",
        "goal_q": "Hal apa yang ingin lebih kamu prioritaskan?",
        "review_q": "Momen sederhana apa yang paling membahagiakan?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A little reminder of the good things in life.",
        "unlock": "Unlocks 1 Oct",
        "doodle": DOODLE_HEART,
        "photo_prefix": "cal_10_october",
    },
    {
        "num": 11,
        "name": "November",
        "abbr": "Nov",
        "theme": "Look How Far You've Come",
        "tagline": "You are closer than the person you used to be.",
        "note": "Lihat sejauh apa kamu sudah berjalan. Mungkin belum semua impian tercapai, tapi kamu sudah melewati banyak hal untuk sampai di sini. Give yourself some credit!",
        "goal_q": "Apa yang ingin kamu selesaikan sebelum akhir tahun?",
        "review_q": "Apa perubahan terbesar dalam dirimu tahun ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "A little reward before the final chapter.",
        "unlock": "Unlocks 1 Nov",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_11_november",
    },
    {
        "num": 12,
        "name": "December",
        "abbr": "Dec",
        "theme": "A Year Worth Remembering",
        "tagline": "Some chapters deserve to be celebrated.",
        "note": "Kita sampai di penghujung tahun! Terima kasih sudah terus berusaha dan bertumbuh. Aku senang bisa menyaksikan perjalananmu, dan semoga tahun depan membawa lebih banyak hal baik untukmu.",
        "goal_q": "Apa yang ingin kamu wujudkan sebelum tahun berakhir?",
        "review_q": "Apa judul yang akan kamu berikan untuk tahun ini?",
        "qr_kicker": "Monthly Surprise",
        "qr_sub": "",
        "qr_teaser": "The final surprise of the year. Save this one.",
        "unlock": "Unlocks 1 Dec",
        "doodle": DOODLE_SPARKLE,
        "photo_prefix": "cal_12_december",
    },
]


def find_photo_uri(prefix: str) -> str:
    matches = sorted(glob.glob(os.path.join(ART_DIR, f"{prefix}_*.jpg")))
    if not matches:
        raise FileNotFoundError(f"Missing generated image for {prefix}")
    path = matches[-1]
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
    days_hdr = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    html = [f'<div class="cal-grid {row_cls}">']
    html.append('<div class="cal-row cal-head">')
    for i, d in enumerate(days_hdr):
        sun_cls = " sun" if i == 6 else ""
        html.append(f'<div class="cal-dow{sun_cls}">{d}</div>')
    html.append("</div>")

    for week in cal:
        html.append('<div class="cal-row">')
        for i, day in enumerate(week):
            if day == 0:
                html.append('<div class="cal-cell empty"></div>')
                continue
            classes = ["cal-cell"]
            if i == 6:
                classes.append("sun")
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
    return "\n".join(html)


def build_month_page(m: dict) -> str:
    num = m["num"]
    qr_uri = qr_data_uri(f"{BASE_URL}{num:02d}.html")
    photo_uri = find_photo_uri(m["photo_prefix"])
    cal_html = build_calendar_grid(num)
    tilt_cls = "tilt-right" if num % 2 == 1 else "tilt-left"
    reminder_html = ""
    if m.get("reminder"):
        reminder_html = f"""
        <div class="reminder-box">
          <div class="reminder-label">A LITTLE REMINDER</div>
          <p class="reminder-text">{m['reminder']}</p>
        </div>
        """
    qr_sub_html = f'<div class="qr-sub">{m["qr_sub"]}</div>' if m["qr_sub"] else ""

    return f"""
    <section class="page month-page">
      <div class="spiral-zone"></div>
      <div class="page-inner">
        <!-- LEFT COLUMN: Header + Calendar Grid + Goals & Review -->
        <div class="col-left">
          <header class="month-header">
            <div class="mh-top">
              <h1 class="month-name">{m['name']}</h1>
              <span class="year-pill">2027</span>
            </div>
            <div class="mh-theme">{m['theme']} <span class="theme-heart">♡</span></div>
            <div class="mh-tagline">{m['tagline']}</div>
          </header>

          <div class="calendar-wrap">
            {cal_html}
          </div>

          <div class="prompts-row">
            <div class="prompt-col">
              <div class="prompt-head">
                <span class="prompt-date">01 {m['abbr']}</span>
                <span class="prompt-title">Monthly Goals</span>
              </div>
              <div class="prompt-q">{m['goal_q']}</div>
              <div class="prompt-lines">
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
              </div>
            </div>

            <div class="prompt-divider"></div>

            <div class="prompt-col">
              <div class="prompt-head">
                <span class="prompt-date">28 {m['abbr']}</span>
                <span class="prompt-title">Monthly Review</span>
              </div>
              <div class="prompt-q">{m['review_q']}</div>
              <div class="prompt-lines">
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
                <div class="p-line"><span class="p-dot">○</span><span class="p-rule"></span></div>
              </div>
            </div>
          </div>
        </div>

        <!-- RIGHT COLUMN: Tilted Polaroid + Personal Note + Navy QR Surprise -->
        <div class="col-right">
          <div class="polaroid-area">
            <div class="doodle-accent">{m['doodle']}</div>
            <div class="polaroid {tilt_cls}">
              <div class="polaroid-img-wrap">
                <img src="{photo_uri}" alt="{m['name']}" />
              </div>
            </div>
          </div>

          <div class="note-area">
            <div class="note-label">A little note from me</div>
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
    </section>
    """


COVER_HTML = """
<section class="page cover-page">
  <div class="spiral-zone dark"></div>
  <div class="cover-frame">
    <div class="cover-top">
      <span>DESK CALENDAR · 12 CHAPTERS</span>
      <span>EDITION 2027</span>
    </div>

    <div class="cover-center">
      <div class="cover-year">2027</div>
      <div class="cover-rule"></div>
      <h1 class="cover-title">The Raymond Calendar</h1>
      <p class="cover-sub">12 months of becoming, growing, and little surprises.</p>
    </div>

    <div class="cover-skyline">
      <svg viewBox="0 0 600 68" fill="none" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
        <line x1="0" y1="66" x2="600" y2="66" stroke="#F5F2EA" stroke-opacity="0.25" stroke-width="1"/>
        <rect x="28" y="40" width="24" height="26" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="58" y="24" width="32" height="42" stroke="#F5F2EA" stroke-opacity="0.3" stroke-width="1"/>
        <rect x="98" y="14" width="26" height="52" stroke="#8B6874" stroke-opacity="0.6" stroke-width="1"/>
        <line x1="111" y1="4" x2="111" y2="14" stroke="#8B6874" stroke-opacity="0.6" stroke-width="1"/>
        <rect x="132" y="32" width="36" height="34" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="176" y="44" width="22" height="22" stroke="#F5F2EA" stroke-opacity="0.18" stroke-width="1"/>
        <rect x="260" y="34" width="28" height="32" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="296" y="18" width="34" height="48" stroke="#F5F2EA" stroke-opacity="0.3" stroke-width="1"/>
        <rect x="338" y="28" width="24" height="38" stroke="#8B6874" stroke-opacity="0.55" stroke-width="1"/>
        <rect x="424" y="38" width="30" height="28" stroke="#F5F2EA" stroke-opacity="0.2" stroke-width="1"/>
        <rect x="462" y="20" width="36" height="46" stroke="#F5F2EA" stroke-opacity="0.28" stroke-width="1"/>
        <rect x="506" y="32" width="28" height="34" stroke="#8B6874" stroke-opacity="0.55" stroke-width="1"/>
        <rect x="542" y="44" width="26" height="22" stroke="#F5F2EA" stroke-opacity="0.2" stroke-width="1"/>
        <circle cx="228" cy="22" r="1.5" fill="#F5F2EA" fill-opacity="0.55"/>
        <circle cx="388" cy="16" r="1.8" fill="#8B6874" fill-opacity="0.85"/>
        <circle cx="520" cy="14" r="1.3" fill="#F5F2EA" fill-opacity="0.45"/>
      </svg>
    </div>

    <div class="cover-bottom">
      <span>FOR RAYMOND MAULANA</span>
      <span>FROM AIDA · 19 JANUARY 2027</span>
    </div>
  </div>
</section>
"""

CLOSING_HTML = """
<section class="page closing-page">
  <div class="spiral-zone"></div>
  <div class="closing-frame">
    <div class="closing-kicker">THE RAYMOND CALENDAR · 2027</div>
    <div class="closing-ornament">✦</div>
    <h2 class="closing-quote">“One year. Twelve chapters.<br/>Countless little things worth remembering.”</h2>
    <div class="closing-rule"></div>
    <div class="closing-sign">With love, Aida</div>
  </div>
</section>
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,400;1,500;1,600&family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap');

:root {
  --navy: #040426;
  --ivory: #F5F2EA;
  --silver: #D5D6DC;
  --white: #FFFFFF;
  --burgundy: #8B6874;
  --ink-soft: #434659;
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
  font-family: 'Plus Jakarta Sans', 'Liberation Sans', sans-serif;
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

/* Safe zone for top spiral binding */
.spiral-zone {
  height: 11.5mm;
  width: 100%;
  border-bottom: 0.2mm solid rgba(4, 4, 38, 0.06);
}
.spiral-zone.dark {
  border-bottom: 0.2mm solid rgba(245, 242, 234, 0.12);
}

/* ==================== COVER PAGE ==================== */
.cover-page {
  background: var(--navy);
  color: var(--ivory);
}

.cover-frame {
  height: calc(148mm - 11.5mm);
  padding: 6.5mm 11mm 8.5mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}

.cover-frame::before {
  content: "";
  position: absolute;
  inset: 4mm 7.5mm 5.5mm;
  border: 0.35mm solid rgba(245, 242, 234, 0.24);
  pointer-events: none;
}

.cover-top, .cover-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 6.8pt;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--silver);
  padding: 0 2mm;
}

.cover-center {
  text-align: center;
  margin-top: 2mm;
}

.cover-year {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 46pt;
  font-weight: 600;
  line-height: 0.9;
  letter-spacing: 0.12em;
  color: var(--ivory);
}

.cover-rule {
  width: 24mm;
  height: 0.5mm;
  background: var(--burgundy);
  margin: 4.5mm auto 4.5mm;
}

.cover-title {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 25pt;
  font-weight: 500;
  letter-spacing: 0.05em;
  color: var(--white);
  margin-bottom: 2.5mm;
}

.cover-sub {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 12.5pt;
  color: var(--silver);
}

.cover-skyline {
  width: 100%;
  height: 21mm;
  padding: 0 2mm;
}
.cover-skyline svg {
  width: 100%;
  height: 100%;
}

/* ==================== MONTH PAGES (Reference Mockup Inspired) ==================== */
.page-inner {
  height: calc(148mm - 11.5mm);
  padding: 4.5mm 9.5mm 7mm;
  display: grid;
  grid-template-columns: 112mm 1fr;
  gap: 6.5mm;
}

/* LEFT COLUMN */
.col-left {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 0;
}

.month-header {
  padding-bottom: 2.2mm;
}

.mh-top {
  display: flex;
  align-items: center;
  gap: 3mm;
}

.month-name {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 27pt;
  font-weight: 700;
  line-height: 0.88;
  color: var(--navy);
}

.year-pill {
  background: var(--navy);
  color: var(--ivory);
  font-size: 7.5pt;
  font-weight: 700;
  letter-spacing: 0.12em;
  padding: 1.1mm 3mm;
  border-radius: 99px;
  margin-top: 1mm;
}

.mh-theme {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 12pt;
  font-weight: 600;
  color: var(--navy);
  margin-top: 1.4mm;
  line-height: 1.1;
}

.theme-heart {
  color: var(--burgundy);
  font-style: normal;
  font-size: 10pt;
}

.mh-tagline {
  font-size: 6.6pt;
  font-style: italic;
  color: var(--burgundy);
  margin-top: 0.7mm;
}

/* Calendar Grid */
.calendar-wrap {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 1mm 0 2mm;
}

.cal-grid {
  display: flex;
  flex-direction: column;
  width: 100%;
}

.cal-row {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  align-items: center;
}

.cal-head {
  padding-bottom: 1.5mm;
  margin-bottom: 1.2mm;
  border-bottom: 0.45mm solid var(--navy);
}

.cal-dow {
  text-align: center;
  font-size: 6.8pt;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: var(--navy);
}

.cal-dow.sun {
  color: var(--burgundy);
}

.cal-cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 10.6mm;
  border-radius: 1.6mm;
}

.rows-6 .cal-cell {
  height: 8.8mm;
}

.rows-4 .cal-cell {
  height: 12.2mm;
}

.day-num {
  font-size: 10.8pt;
  font-weight: 600;
  color: var(--navy);
  line-height: 1;
}

.cal-cell.sun .day-num {
  color: var(--burgundy);
}

.cal-cell.special-bday {
  background: var(--navy);
}
.cal-cell.special-bday .day-num {
  color: var(--white);
  font-size: 9.5pt;
  margin-top: -0.6mm;
}

.cal-cell.special-anniv {
  background: rgba(139, 104, 116, 0.16);
  border: 0.35mm solid var(--burgundy);
}
.cal-cell.special-anniv .day-num {
  color: var(--navy);
  font-size: 9pt;
  margin-top: -0.5mm;
}

.date-tag {
  font-size: 3.4pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  line-height: 1.05;
  text-align: center;
  margin-top: 0.5mm;
}

.bday-tag {
  color: var(--ivory);
}

.anniv-tag {
  color: var(--burgundy);
  font-size: 3pt;
  letter-spacing: 0.01em;
}

/* Bottom Left: Monthly Goals & Monthly Review Side-by-Side */
.prompts-row {
  display: grid;
  grid-template-columns: 1fr 0.3mm 1fr;
  gap: 3.5mm;
  padding-top: 2.5mm;
  border-top: 0.3mm solid var(--silver);
}

.prompt-divider {
  background: var(--silver);
  width: 0.3mm;
  height: 100%;
}

.prompt-col {
  display: flex;
  flex-direction: column;
}

.prompt-head {
  display: flex;
  align-items: baseline;
  gap: 1.8mm;
  margin-bottom: 0.8mm;
}

.prompt-date {
  font-size: 6.8pt;
  font-weight: 700;
  color: var(--navy);
}

.prompt-title {
  font-size: 6.4pt;
  font-weight: 600;
  color: var(--burgundy);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.prompt-q {
  font-size: 5.9pt;
  line-height: 1.3;
  color: var(--ink-soft);
  font-style: italic;
  min-height: 5.6mm;
  margin-bottom: 1.5mm;
}

.prompt-lines {
  display: flex;
  flex-direction: column;
  gap: 3.8mm;
}

.p-line {
  display: flex;
  align-items: flex-end;
  gap: 1.5mm;
}

.p-dot {
  font-size: 5.5pt;
  color: var(--navy);
  line-height: 1;
  margin-bottom: -0.3mm;
}

.p-rule {
  flex: 1;
  border-bottom: 0.3mm solid #B8BAC4;
  height: 2.2mm;
}

/* RIGHT COLUMN */
.col-right {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 2.8mm;
  min-height: 0;
}

/* Polaroid Frame */
.polaroid-area {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 1.5mm 2mm 1mm;
}

.doodle-accent {
  position: absolute;
  left: 0.5mm;
  top: 2mm;
  width: 7mm;
  height: 7mm;
  z-index: 2;
}
.doodle-accent svg {
  width: 100%;
  height: 100%;
}

.polaroid {
  width: 56mm;
  background: var(--white);
  padding: 2mm 2mm 4.2mm 2mm;
  box-shadow: 0 2.2mm 5.5mm rgba(4, 4, 38, 0.14), 0 0.4mm 1mm rgba(4, 4, 38, 0.08);
  border: 0.2mm solid rgba(213, 214, 220, 0.7);
}

.polaroid.tilt-right {
  transform: rotate(2deg);
}

.polaroid.tilt-left {
  transform: rotate(-1.8deg);
}

.polaroid-img-wrap {
  width: 100%;
  height: 36mm;
  overflow: hidden;
  background: var(--silver);
}

.polaroid-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Personal Note Area */
.note-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 0 1mm;
}

.note-label {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 9pt;
  font-weight: 600;
  color: var(--burgundy);
  margin-bottom: 1mm;
}

.note-body {
  font-size: 6.7pt;
  line-height: 1.48;
  color: var(--navy);
  font-weight: 400;
}

.reminder-box {
  margin-top: 2mm;
  padding-top: 1.6mm;
  border-top: 0.25mm dashed var(--burgundy);
}

.reminder-label {
  font-size: 5.2pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--burgundy);
  margin-bottom: 0.5mm;
}

.reminder-text {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 7.8pt;
  line-height: 1.28;
  color: var(--navy);
}

/* Midnight Navy QR Surprise Box */
.qr-card {
  background: var(--navy);
  color: var(--ivory);
  border-radius: 2.5mm;
  padding: 2.8mm 3mm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2.8mm;
}

.qr-text {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 0.8mm;
}

.qr-kicker {
  font-size: 5.8pt;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ivory);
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
  font-size: 9pt;
  line-height: 1.2;
  color: var(--white);
}

.qr-unlock {
  display: inline-block;
  align-self: flex-start;
  margin-top: 0.8mm;
  font-size: 5pt;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ivory);
  background: rgba(139, 104, 116, 0.5);
  padding: 0.6mm 1.8mm;
  border-radius: 99px;
}

.qr-box {
  width: 22mm;
  height: 22mm;
  background: var(--white);
  border-radius: 1.5mm;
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

.closing-frame {
  height: calc(148mm - 11.5mm);
  padding: 12mm 18mm;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  position: relative;
}

.closing-frame::before {
  content: "";
  position: absolute;
  inset: 4.5mm 8mm 6mm;
  border: 0.35mm solid var(--silver);
  pointer-events: none;
}

.closing-kicker {
  font-size: 6.8pt;
  font-weight: 600;
  letter-spacing: 0.24em;
  color: var(--burgundy);
  margin-bottom: 4mm;
}

.closing-ornament {
  font-size: 12pt;
  color: var(--navy);
  margin-bottom: 4mm;
}

.closing-quote {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 21pt;
  font-weight: 500;
  font-style: italic;
  line-height: 1.32;
  color: var(--navy);
  max-width: 145mm;
}

.closing-rule {
  width: 22mm;
  height: 0.45mm;
  background: var(--burgundy);
  margin: 6mm auto 5.5mm;
}

.closing-sign {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 13pt;
  font-style: italic;
  color: var(--navy);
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
