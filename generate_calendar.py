import base64
import calendar
import io
import os
import qrcode

BASE_URL = "https://rahmawatiaida26-gif.github.io/raymond-2027-k7x/"

# 12 custom minimalist editorial SVG illustrations (viewBox 0 0 120 120)
# Palette: Navy #040426, Burgundy #8B6874, Silver #D5D6DC, Ivory #F5F2EA
SVGS = {
    1: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Confetti & stars -->
      <circle cx="24" cy="24" r="2" fill="#8B6874"/>
      <circle cx="95" cy="22" r="2.2" fill="#040426"/>
      <circle cx="62" cy="18" r="1.5" fill="#8B6874"/>
      <path d="M40 28l2-5 2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#8B6874"/>
      <path d="M84 36l1.5-3.5 1.5 3.5 3.5 1.5-3.5 1.5-1.5 3.5-1.5-3.5-3.5-1.5 3.5-1.5z" fill="#040426"/>
      <line x1="28" y1="38" x2="33" y2="34" stroke="#8B6874" stroke-width="1.3" stroke-linecap="round"/>
      <line x1="74" y1="24" x2="78" y2="29" stroke="#040426" stroke-width="1.3" stroke-linecap="round"/>
      <!-- City skyline -->
      <rect x="16" y="70" width="14" height="32" fill="#D5D6DC"/>
      <rect x="32" y="54" width="16" height="48" fill="#040426"/>
      <rect x="50" y="42" width="18" height="60" fill="#040426"/>
      <line x1="59" y1="34" x2="59" y2="42" stroke="#040426" stroke-width="1.5"/>
      <rect x="70" y="58" width="15" height="44" fill="#8B6874"/>
      <rect x="87" y="66" width="17" height="36" fill="#040426"/>
      <!-- Minimalist windows -->
      <rect x="36" y="60" width="3" height="3" fill="#F5F2EA"/><rect x="41" y="60" width="3" height="3" fill="#F5F2EA"/>
      <rect x="36" y="68" width="3" height="3" fill="#F5F2EA"/><rect x="41" y="76" width="3" height="3" fill="#F5F2EA"/>
      <rect x="54" y="49" width="3" height="3" fill="#F5F2EA"/><rect x="61" y="49" width="3" height="3" fill="#F5F2EA"/>
      <rect x="54" y="57" width="3" height="3" fill="#F5F2EA"/><rect x="61" y="65" width="3" height="3" fill="#F5F2EA"/>
      <rect x="54" y="73" width="3" height="3" fill="#F5F2EA"/>
      <rect x="74" y="65" width="3" height="3" fill="#F5F2EA"/><rect x="79" y="73" width="3" height="3" fill="#F5F2EA"/>
      <rect x="91" y="73" width="3" height="3" fill="#F5F2EA"/><rect x="97" y="81" width="3" height="3" fill="#F5F2EA"/>
      <line x1="12" y1="102" x2="108" y2="102" stroke="#040426" stroke-width="1.4"/>
    </svg>""",

    2: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Crescent moon -->
      <path d="M36 22a13 13 0 1 0 13 18 10 10 0 1 1-13-18z" fill="#040426"/>
      <!-- Hanging lantern -->
      <line x1="86" y1="6" x2="86" y2="26" stroke="#040426" stroke-width="1.2"/>
      <path d="M81 26h10l3 8-3 14H81l-3-14 3-8z" stroke="#040426" stroke-width="1.4" fill="#FFFFFF"/>
      <circle cx="86" cy="37" r="3" fill="#8B6874"/>
      <line x1="86" y1="48" x2="86" y2="54" stroke="#8B6874" stroke-width="1.2"/>
      <!-- Stars -->
      <circle cx="58" cy="24" r="1.5" fill="#8B6874"/>
      <circle cx="70" cy="34" r="1.2" fill="#040426"/>
      <!-- Mosque silhouette -->
      <path d="M22 102V82h14v20" fill="#D5D6DC"/>
      <path d="M24 82c0-7 5-12 5-12s5 5 5 12" fill="#D5D6DC"/>
      <path d="M38 102V78h44v24" fill="#040426"/>
      <path d="M44 78c0-14 16-22 16-22s16 8 16 22" fill="#040426"/>
      <line x1="60" y1="50" x2="60" y2="56" stroke="#040426" stroke-width="1.5"/>
      <rect x="86" y="66" width="8" height="36" fill="#040426"/>
      <path d="M85 66l5-8 5 8h-10z" fill="#8B6874"/>
      <path d="M55 102v-11a5 5 0 0 1 10 0v11" fill="#F5F2EA"/>
      <line x1="14" y1="102" x2="106" y2="102" stroke="#040426" stroke-width="1.4"/>
    </svg>""",

    3: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Ketupat -->
      <line x1="60" y1="14" x2="60" y2="28" stroke="#040426" stroke-width="1.4"/>
      <path d="M60 28l24 24-24 24-24-24 24-24z" fill="#FFFFFF" stroke="#040426" stroke-width="1.8"/>
      <!-- Woven lattice -->
      <line x1="48" y1="40" x2="72" y2="64" stroke="#040426" stroke-width="1.2"/>
      <line x1="72" y1="40" x2="48" y2="64" stroke="#040426" stroke-width="1.2"/>
      <line x1="54" y1="34" x2="78" y2="58" stroke="#D5D6DC" stroke-width="1.2"/>
      <line x1="42" y1="46" x2="66" y2="70" stroke="#D5D6DC" stroke-width="1.2"/>
      <line x1="66" y1="34" x2="42" y2="58" stroke="#D5D6DC" stroke-width="1.2"/>
      <line x1="78" y1="46" x2="54" y2="70" stroke="#D5D6DC" stroke-width="1.2"/>
      <!-- Ribbons bottom -->
      <path d="M56 76c-4 10-10 16-14 22" stroke="#040426" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M64 76c4 10 10 16 14 22" stroke="#8B6874" stroke-width="1.5" stroke-linecap="round"/>
      <!-- Floral accents -->
      <circle cx="26" cy="40" r="4" stroke="#8B6874" stroke-width="1.3"/>
      <circle cx="26" cy="40" r="1.5" fill="#8B6874"/>
      <circle cx="94" cy="44" r="4" stroke="#8B6874" stroke-width="1.3"/>
      <circle cx="94" cy="44" r="1.5" fill="#8B6874"/>
      <path d="M22 92c6-4 12-4 18 0" stroke="#D5D6DC" stroke-width="1.3" stroke-linecap="round"/>
      <path d="M80 92c6-4 12-4 18 0" stroke="#D5D6DC" stroke-width="1.3" stroke-linecap="round"/>
    </svg>""",

    4: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Left tulip -->
      <path d="M40 98c0-18 2-34 2-46" stroke="#040426" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M40 82c-10-4-15-12-13-22 6 6 11 12 13 22z" fill="#D5D6DC"/>
      <path d="M33 44c0 9 4 13 9 13s9-4 9-13c-3 2-6 5-9 5s-6-3-9-5z" fill="#8B6874"/>
      <path d="M37 47c2-6 5-9 5-9s3 3 5 9" stroke="#040426" stroke-width="1.2"/>
      <!-- Center tall tulip -->
      <path d="M64 100c0-24-1-44-1-60" stroke="#040426" stroke-width="1.7" stroke-linecap="round"/>
      <path d="M63 86c12-6 18-16 16-28-8 8-14 16-16 28z" fill="#040426" opacity="0.16"/>
      <path d="M52 30c0 12 5 17 11 17s11-5 11-17c-4 3-7 6-11 6s-7-3-11-6z" fill="#040426"/>
      <path d="M57 34c3-7 6-11 6-11s3 4 6 11" fill="#8B6874"/>
      <!-- Right small bud -->
      <path d="M84 98c0-14-2-26-2-36" stroke="#040426" stroke-width="1.4" stroke-linecap="round"/>
      <path d="M77 56c0 7 3 10 5 10s5-3 5-10l-5 4-5-4z" fill="#FFFFFF" stroke="#040426" stroke-width="1.3"/>
      <line x1="22" y1="100" x2="98" y2="100" stroke="#040426" stroke-width="1.2"/>
    </svg>""",

    5: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Arch sky window -->
      <path d="M26 98V56a34 34 0 0 1 68 0v42H26z" fill="#FFFFFF" stroke="#040426" stroke-width="1.5"/>
      <!-- Sun -->
      <circle cx="60" cy="48" r="11" fill="#8B6874" opacity="0.85"/>
      <!-- Soft layered clouds -->
      <path d="M28 74h42a8 8 0 0 0-3-15 12 12 0 0 0-22-3 9 9 0 0 0-17 4v14z" fill="#D5D6DC"/>
      <path d="M54 88h38v-9a7 7 0 0 0-10-6 10 10 0 0 0-18 2 6 6 0 0 0-10 5v8z" fill="#040426"/>
      <!-- Horizon lines -->
      <line x1="26" y1="98" x2="94" y2="98" stroke="#040426" stroke-width="1.5"/>
      <circle cx="80" cy="36" r="1.5" fill="#040426"/>
      <circle cx="40" cy="34" r="1.3" fill="#8B6874"/>
    </svg>""",

    6: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Main daisy -->
      <path d="M56 102c-2-18 0-34 2-46" stroke="#040426" stroke-width="1.6" stroke-linecap="round"/>
      <g transform="translate(58,48)">
        <ellipse cx="0" cy="-12" rx="4" ry="8" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="0" cy="12" rx="4" ry="8" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="-12" cy="0" rx="8" ry="4" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="12" cy="0" rx="8" ry="4" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="-8.5" cy="-8.5" rx="4" ry="7.5" transform="rotate(-45 -8.5 -8.5)" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="8.5" cy="-8.5" rx="4" ry="7.5" transform="rotate(45 8.5 -8.5)" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="-8.5" cy="8.5" rx="4" ry="7.5" transform="rotate(45 -8.5 8.5)" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <ellipse cx="8.5" cy="8.5" rx="4" ry="7.5" transform="rotate(-45 8.5 8.5)" fill="#FFFFFF" stroke="#040426" stroke-width="1.2"/>
        <circle cx="0" cy="0" r="5.5" fill="#8B6874"/>
      </g>
      <!-- Secondary smaller daisy -->
      <path d="M84 102c-2-12-2-22-1-30" stroke="#040426" stroke-width="1.3" stroke-linecap="round"/>
      <g transform="translate(83,68) scale(0.62)">
        <ellipse cx="0" cy="-12" rx="4" ry="8" fill="#FFFFFF" stroke="#040426" stroke-width="1.5"/>
        <ellipse cx="0" cy="12" rx="4" ry="8" fill="#FFFFFF" stroke="#040426" stroke-width="1.5"/>
        <ellipse cx="-12" cy="0" rx="8" ry="4" fill="#FFFFFF" stroke="#040426" stroke-width="1.5"/>
        <ellipse cx="12" cy="0" rx="8" ry="4" fill="#FFFFFF" stroke="#040426" stroke-width="1.5"/>
        <circle cx="0" cy="0" r="5.5" fill="#040426"/>
      </g>
      <!-- Subtle spark -->
      <path d="M32 30l1.5-4 1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" fill="#8B6874"/>
      <circle cx="88" cy="28" r="1.8" fill="#D5D6DC"/>
    </svg>""",

    7: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Intertwined ribbon -->
      <path d="M20 84c14-16 26-20 40-10s26 6 40-12" stroke="#040426" stroke-width="1.6" stroke-linecap="round"/>
      <path d="M20 74c16 14 28 16 40 4s24-12 40 6" stroke="#D5D6DC" stroke-width="1.6" stroke-linecap="round"/>
      <!-- Paired hearts -->
      <path d="M46 58c-10-8-16-14-16-21a9 9 0 0 1 16-5.5A9 9 0 0 1 62 37c0 7-6 13-16 21z" fill="#040426"/>
      <path d="M74 64c-9-7-14-12-14-18.5a8 8 0 0 1 14-5A8 8 0 0 1 88 45.5c0 6.5-5 11.5-14 18.5z" fill="#8B6874" opacity="0.92"/>
      <!-- Tiny III numeral -->
      <text x="60" y="102" text-anchor="middle" font-family="Georgia, serif" font-size="11" letter-spacing="3" fill="#040426">III</text>
    </svg>""",

    8: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Flight path -->
      <path d="M18 76c16-24 38-34 62-38" stroke="#8B6874" stroke-width="1.3" stroke-dasharray="3 3" stroke-linecap="round"/>
      <!-- Minimalist airplane -->
      <g transform="translate(84,36) rotate(-14)">
        <path d="M-12 0l24-5-16 12-2-5-6-2z" fill="#040426"/>
        <path d="M-4 2l16-7-11 10-5-3z" fill="#8B6874"/>
      </g>
      <!-- Open landscape / mountains -->
      <path d="M14 98l24-28 18 18 16-22 34 32H14z" fill="#D5D6DC"/>
      <path d="M46 98l26-32 34 32H46z" fill="#040426"/>
      <circle cx="32" cy="30" r="7" fill="#FFFFFF" stroke="#040426" stroke-width="1.3"/>
      <line x1="14" y1="98" x2="106" y2="98" stroke="#040426" stroke-width="1.4"/>
    </svg>""",

    9: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Steam lines -->
      <path d="M52 24c-3 5 3 8 0 13" stroke="#8B6874" stroke-width="1.4" stroke-linecap="round"/>
      <path d="M62 21c-3 5 3 8 0 13" stroke="#8B6874" stroke-width="1.4" stroke-linecap="round"/>
      <!-- Coffee cup -->
      <path d="M40 44h34v18a17 17 0 0 1-34 0V44z" fill="#040426"/>
      <path d="M74 49h7a6 6 0 0 1 0 12h-7" stroke="#040426" stroke-width="2"/>
      <line x1="34" y1="79" x2="80" y2="79" stroke="#040426" stroke-width="1.6" stroke-linecap="round"/>
      <!-- Closed/stacked book below -->
      <rect x="24" y="83" width="72" height="12" rx="2" fill="#FFFFFF" stroke="#040426" stroke-width="1.4"/>
      <line x1="32" y1="89" x2="88" y2="89" stroke="#D5D6DC" stroke-width="1.2"/>
      <path d="M80 83v15l-4-3-4 3V83" fill="#8B6874"/>
    </svg>""",

    10: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Minimalist teddy bear -->
      <circle cx="42" cy="34" r="9" fill="#040426"/>
      <circle cx="78" cy="34" r="9" fill="#040426"/>
      <circle cx="42" cy="34" r="4.5" fill="#D5D6DC"/>
      <circle cx="78" cy="34" r="4.5" fill="#D5D6DC"/>
      <!-- Head -->
      <circle cx="60" cy="48" r="20" fill="#FFFFFF" stroke="#040426" stroke-width="1.7"/>
      <circle cx="53" cy="45" r="2.2" fill="#040426"/>
      <circle cx="67" cy="45" r="2.2" fill="#040426"/>
      <ellipse cx="60" cy="54" rx="7" ry="5.5" fill="#F5F2EA"/>
      <ellipse cx="60" cy="51.5" rx="2.8" ry="2" fill="#040426"/>
      <path d="M57 55.5c1.5 1.5 4.5 1.5 6 0" stroke="#040426" stroke-width="1.2" stroke-linecap="round"/>
      <!-- Body -->
      <ellipse cx="60" cy="84" rx="20" ry="18" fill="#FFFFFF" stroke="#040426" stroke-width="1.7"/>
      <!-- Bowtie -->
      <path d="M60 69l-8-4v8l8-4zm0 0l8-4v8l-8-4z" fill="#8B6874"/>
      <circle cx="60" cy="69" r="2" fill="#040426"/>
      <!-- Paws -->
      <circle cx="41" cy="82" r="6" fill="#D5D6DC"/>
      <circle cx="79" cy="82" r="6" fill="#D5D6DC"/>
    </svg>""",

    11: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Sunset semicircle -->
      <path d="M36 66a24 24 0 0 1 48 0H36z" fill="#8B6874" opacity="0.85"/>
      <!-- Distant skyline -->
      <rect x="20" y="54" width="10" height="12" fill="#D5D6DC"/>
      <rect x="32" y="48" width="11" height="18" fill="#040426"/>
      <rect x="78" y="50" width="12" height="16" fill="#040426"/>
      <rect x="92" y="56" width="10" height="10" fill="#D5D6DC"/>
      <!-- Horizon & winding road -->
      <line x1="14" y1="66" x2="106" y2="66" stroke="#040426" stroke-width="1.5"/>
      <path d="M56 66L32 104h56L64 66h-8z" fill="#040426"/>
      <line x1="60" y1="71" x2="60" y2="77" stroke="#F5F2EA" stroke-width="1.5" stroke-linecap="round"/>
      <line x1="60" y1="83" x2="60" y2="90" stroke="#F5F2EA" stroke-width="1.7" stroke-linecap="round"/>
      <line x1="60" y1="96" x2="60" y2="102" stroke="#F5F2EA" stroke-width="2" stroke-linecap="round"/>
    </svg>""",

    12: """<svg viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="6" y="6" width="108" height="108" rx="8" fill="#F5F2EA"/>
      <!-- Top star -->
      <path d="M60 16l2.2 5.5 5.8.5-4.4 3.8 1.3 5.7L60 28.5l-4.9 3 1.3-5.7-4.4-3.8 5.8-.5L60 16z" fill="#8B6874"/>
      <!-- Minimalist geometric festive tree -->
      <path d="M60 32L38 62h44L60 32z" fill="#040426"/>
      <path d="M60 50L32 82h56L60 50z" fill="#040426"/>
      <path d="M60 68L26 98h68L60 68z" fill="#040426"/>
      <rect x="56" y="98" width="8" height="8" fill="#8B6874"/>
      <!-- Warm glowing lights on tree -->
      <circle cx="60" cy="46" r="2.2" fill="#F5F2EA"/>
      <circle cx="50" cy="58" r="2" fill="#D5D6DC"/>
      <circle cx="69" cy="60" r="2.2" fill="#F5F2EA"/>
      <circle cx="44" cy="76" r="2.2" fill="#F5F2EA"/>
      <circle cx="60" cy="78" r="2" fill="#8B6874"/>
      <circle cx="75" cy="76" r="2.2" fill="#F5F2EA"/>
      <circle cx="40" cy="92" r="2" fill="#D5D6DC"/>
      <circle cx="56" cy="91" r="2.2" fill="#F5F2EA"/>
      <circle cx="78" cy="92" r="2" fill="#8B6874"/>
      <!-- Subtle outer lights -->
      <circle cx="24" cy="34" r="1.6" fill="#8B6874"/>
      <circle cx="96" cy="38" r="1.6" fill="#040426"/>
      <circle cx="26" cy="64" r="1.4" fill="#D5D6DC"/>
      <circle cx="94" cy="62" r="1.4" fill="#8B6874"/>
    </svg>""",
}

MONTHS = [
    {
        "num": 1,
        "name": "January",
        "theme": "A New Chapter",
        "tagline": "Fresh start, same favorite person",
        "note": "Happy 22nd birthday, ayang. Umur nambah, tapi tetep jadi kamu yang manja dan bikin hari-hariku selalu rame ya. Semoga semua rencanamu tahun ini lancar—and yes, aku bakal selalu di sini nemenin.",
        "qr_title": "Birthday Surprise",
        "qr_teaser": "Pesan ultah & undangan dinner buat kamu",
        "unlock": "Unlocks 19 Jan 2027",
    },
    {
        "num": 2,
        "name": "February",
        "theme": "A Month to Reflect",
        "tagline": "Slow down, breathe, and feel grounded",
        "note": "Bulan Ramadan ini pelan-pelan aja ya, sayang. Kalau capek, istirahat dulu—jangan sok kuat. Semoga hati kamu selalu tenang, dan kalau lagi kangen, tinggal bilang aja.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Feb 2027",
    },
    {
        "num": 3,
        "name": "March",
        "theme": "A Time to Celebrate",
        "tagline": "Warmth, gratitude, and good food",
        "note": "Selamat menyambut Lebaran, ayang. Semoga bulan ini penuh tawa, kumpul bareng orang-orang tersayang, dan makanan enak di mana-mana. Sisain ruang buat makan SS bareng aku juga ya.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Mar 2027",
    },
    {
        "num": 4,
        "name": "April",
        "theme": "Progress Over Perfection",
        "tagline": "Small steps still count",
        "note": "Nggak harus langsung sempurna kok, yang penting kamu jalan terus. Aku lihat usaha kamu tiap hari, dan aku bangga banget sama kamu. Keep going, sayang—aku tim hore paling depan.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Apr 2027",
    },
    {
        "num": 5,
        "name": "May",
        "theme": "The Bigger Picture",
        "tagline": "Dream wide, enjoy today",
        "note": "Mimpi kamu boleh setinggi langit, tapi jangan lupa nikmatin hari ini juga ya. Bareng kamu, hal-hal simpel aja selalu kerasa spesial. Pelan-pelan kita kejar satu per satu.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 May 2027",
    },
    {
        "num": 6,
        "name": "June",
        "theme": "Halfway, Still Growing",
        "tagline": "Six months in, still moving forward",
        "note": "Udah setengah tahun jalan, keren banget kamu. Oh iya—some moments make an ordinary month feel a little more special. I wonder if you remember why.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Jun 2027",
    },
    {
        "num": 7,
        "name": "July",
        "theme": "Three Years, Still Choosing You",
        "tagline": "Since 2024, still you",
        "note": "Tiga tahun bareng kamu rasanya cepet banget, tapi penuh momen yang nggak mau aku lupain—dari hal receh sampai pas kamu beliin cincin. Makasih ya udah tetep di sini. I'd still choose you, every time.",
        "qr_title": "Anniversary Surprise",
        "qr_teaser": "Surat buka 1 Jul · Voucher buka 21 Jul",
        "unlock": "1 Jul & 21 Jul 2027",
    },
    {
        "num": 8,
        "name": "August",
        "theme": "Room to Explore",
        "tagline": "Curiosity and new experiences",
        "note": "Bulan ini waktunya cari pengalaman baru, kulineran random, atau ke tempat yang belum pernah kita coba. Kamu suka nakalll bikin gemes, tapi tetep partner jalan paling seru.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Aug 2027",
    },
    {
        "num": 9,
        "name": "September",
        "theme": "Stay Grounded",
        "tagline": "Rest is part of the journey",
        "note": "Kalau pikiran lagi penuh, berhenti sebentar, minum kopi, tarik napas. Makasih ya udah selalu inget small things about me—sekarang giliran kamu juga jaga diri baik-baik.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Sep 2027",
    },
    {
        "num": 10,
        "name": "October",
        "theme": "The Things That Matter",
        "tagline": "Simple joys and favorite people",
        "note": "Di tengah sibuknya hari, inget hal-hal kecil yang bikin kamu senyum. Kadang kamu bilang 'tak jual', tapi aku tau ujung-ujungnya tetep balik nyariin aku kan. Jangan jauh-jauh ya.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Oct 2027",
    },
    {
        "num": 11,
        "name": "November",
        "theme": "Look How Far You've Come",
        "tagline": "Pause and be proud",
        "note": "Coba lihat ke belakang sebentar—udah jauh banget langkahmu dari awal tahun. Apa pun yang belum tercapai nggak apa-apa, kamu udah hebat banget sampai di titik ini.",
        "qr_title": "Monthly Surprise",
        "qr_teaser": "Surat bulan ini + voucher spesial",
        "unlock": "Unlocks 1 Nov 2027",
    },
    {
        "num": 12,
        "name": "December",
        "theme": "A Year Worth Remembering",
        "tagline": "Grateful for every chapter",
        "note": "Satu tahun penuh udah kita lewatin bareng. Makasih udah jadi rumah paling nyaman buat aku—aku nggak mau kehilangan kamu, mau kamu ada terus sama aku. Ready for 2028?",
        "qr_title": "Final Surprise",
        "qr_teaser": "Surat penutup + voucher spesial akhir tahun",
        "unlock": "Unlocks 1 Dec 2027",
    },
]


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
    # Pad to 5 or 6 rows cleanly; use class for row count so vertical spacing stays balanced
    row_cls = "rows-6" if len(cal) == 6 else ("rows-4" if len(cal) == 4 else "rows-5")
    days_hdr = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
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
                badge = '<span class="date-tag bday-tag">RAYMOND\'S DAY</span>'
            elif month_num == 7 and day == 21:
                classes.append("special-anniv")
                badge = '<span class="date-tag anniv-tag">♥ OUR THIRD<br/>ANNIVERSARY</span>'
            # Note: 30 June is intentionally NOT marked per brief!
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
    cal_html = build_calendar_grid(num)
    svg = SVGS[num]
    bday_banner = ""
    if num == 1:
        bday_banner = '<span class="header-pill">19 JAN · HAPPY 22ND BIRTHDAY</span>'
    elif num == 7:
        bday_banner = '<span class="header-pill burgundy">21 JUL · ♥ OUR THIRD ANNIVERSARY</span>'

    return f"""
    <section class="page month-page">
      <div class="spiral-zone"></div>
      <div class="page-inner">
        <header class="month-header">
          <div class="mh-left">
            <div class="mh-kicker">2027 &nbsp;·&nbsp; CHAPTER {num:02d} OF 12 &nbsp;·&nbsp; {m['theme'].upper()}</div>
            <div class="mh-title-row">
              <h1 class="month-name">{m['name']}</h1>
              <span class="mh-tagline">{m['tagline']}</span>
            </div>
          </div>
          <div class="mh-right">
            {bday_banner}
            <div class="mh-year">2027</div>
          </div>
        </header>

        <div class="content-grid">
          <div class="col-left">
            <div class="calendar-card">
              {cal_html}
            </div>

            <div class="note-card">
              <div class="note-text-wrap">
                <div class="section-label">NOTE FROM AIDA</div>
                <p class="note-body">{m['note']}</p>
              </div>
              <div class="note-visual">
                {svg}
              </div>
            </div>
          </div>

          <div class="col-right">
            <div class="write-card">
              <div class="write-head">
                <span class="section-label">MONTHLY GOALS</span>
                <span class="write-hint">Fill on the 1st</span>
              </div>
              <div class="write-lines">
                <div class="w-line"></div>
                <div class="w-line"></div>
                <div class="w-line"></div>
              </div>
            </div>

            <div class="write-card">
              <div class="write-head">
                <span class="section-label">MONTHLY REVIEW</span>
                <span class="write-hint">Fill on the 28th</span>
              </div>
              <div class="write-lines">
                <div class="w-line"></div>
                <div class="w-line"></div>
                <div class="w-line"></div>
              </div>
            </div>

            <div class="qr-card">
              <div class="qr-box">
                <img src="{qr_uri}" alt="QR {m['name']}" />
              </div>
              <div class="qr-info">
                <div class="qr-kicker">{m['qr_title'].upper()}</div>
                <div class="qr-teaser">{m['qr_teaser']}</div>
                <div class="qr-unlock">{m['unlock']}</div>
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
  <div class="cover-frame">
    <div class="cover-top">
      <span class="cover-kicker">DESK CALENDAR · 12 CHAPTERS</span>
      <span class="cover-kicker">EDITION 2027</span>
    </div>

    <div class="cover-center">
      <div class="cover-year">2027</div>
      <div class="cover-rule"></div>
      <h1 class="cover-title">The Raymond Calendar</h1>
      <p class="cover-sub">12 months of becoming, growing, and little surprises.</p>
    </div>

    <div class="cover-skyline">
      <svg viewBox="0 0 600 72" fill="none" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
        <line x1="0" y1="70" x2="600" y2="70" stroke="#F5F2EA" stroke-opacity="0.25" stroke-width="1"/>
        <rect x="28" y="42" width="24" height="28" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="58" y="26" width="32" height="44" stroke="#F5F2EA" stroke-opacity="0.3" stroke-width="1"/>
        <rect x="98" y="14" width="26" height="56" stroke="#8B6874" stroke-opacity="0.55" stroke-width="1"/>
        <line x1="111" y1="4" x2="111" y2="14" stroke="#8B6874" stroke-opacity="0.55" stroke-width="1"/>
        <rect x="132" y="34" width="36" height="36" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="176" y="46" width="22" height="24" stroke="#F5F2EA" stroke-opacity="0.18" stroke-width="1"/>
        <rect x="260" y="36" width="28" height="34" stroke="#F5F2EA" stroke-opacity="0.22" stroke-width="1"/>
        <rect x="296" y="18" width="34" height="52" stroke="#F5F2EA" stroke-opacity="0.3" stroke-width="1"/>
        <rect x="338" y="30" width="24" height="40" stroke="#8B6874" stroke-opacity="0.5" stroke-width="1"/>
        <rect x="424" y="40" width="30" height="30" stroke="#F5F2EA" stroke-opacity="0.2" stroke-width="1"/>
        <rect x="462" y="22" width="36" height="48" stroke="#F5F2EA" stroke-opacity="0.28" stroke-width="1"/>
        <rect x="506" y="34" width="28" height="36" stroke="#8B6874" stroke-opacity="0.5" stroke-width="1"/>
        <rect x="542" y="46" width="26" height="24" stroke="#F5F2EA" stroke-opacity="0.2" stroke-width="1"/>
        <circle cx="228" cy="24" r="1.5" fill="#F5F2EA" fill-opacity="0.55"/>
        <circle cx="388" cy="18" r="1.8" fill="#8B6874" fill-opacity="0.8"/>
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
    <p class="closing-note">Happy 22nd birthday, Raymond. Terima kasih sudah selalu jadi bagian terbaik dari hari-hariku.</p>
    <div class="closing-sign">With love, Aida</div>
  </div>
</section>
"""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,400;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
  --navy: #040426;
  --ivory: #F5F2EA;
  --silver: #D5D6DC;
  --white: #FFFFFF;
  --burgundy: #8B6874;
  --ink-muted: #55586B;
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

/* Safe zone for top spiral binding (11.5mm) */
.spiral-zone {
  height: 11.5mm;
  width: 100%;
  border-bottom: 0.25mm solid rgba(4, 4, 38, 0.08);
}
.spiral-zone.dark {
  border-bottom: 0.25mm solid rgba(245, 242, 234, 0.12);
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
  letter-spacing: 0.02em;
}

.cover-skyline {
  width: 100%;
  height: 22mm;
  padding: 0 2mm;
}
.cover-skyline svg {
  width: 100%;
  height: 100%;
}

/* ==================== MONTH PAGES ==================== */
.page-inner {
  height: calc(148mm - 11.5mm);
  padding: 4.5mm 9.5mm 7.5mm;
  display: flex;
  flex-direction: column;
  gap: 3.5mm;
}

.month-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  padding-bottom: 2.8mm;
  border-bottom: 0.5mm solid var(--navy);
  min-height: 16.5mm;
}

.mh-kicker {
  font-size: 6.3pt;
  font-weight: 600;
  letter-spacing: 0.18em;
  color: var(--burgundy);
  margin-bottom: 1mm;
}

.mh-title-row {
  display: flex;
  align-items: baseline;
  gap: 3.5mm;
}

.month-name {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 24pt;
  font-weight: 700;
  line-height: 0.92;
  color: var(--navy);
  letter-spacing: 0.01em;
}

.mh-tagline {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 10.5pt;
  color: var(--ink-muted);
}

.mh-right {
  display: flex;
  align-items: center;
  gap: 3mm;
}

.header-pill {
  background: var(--navy);
  color: var(--ivory);
  font-size: 5.8pt;
  font-weight: 600;
  letter-spacing: 0.14em;
  padding: 1.3mm 2.8mm;
  border-radius: 99px;
}

.header-pill.burgundy {
  background: var(--burgundy);
  color: var(--white);
}

.mh-year {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 15pt;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--navy);
}

/* Main 2-column content area */
.content-grid {
  flex: 1;
  display: grid;
  grid-template-columns: 112mm 1fr;
  gap: 5.5mm;
  min-height: 0;
}

.col-left {
  display: flex;
  flex-direction: column;
  gap: 3.5mm;
  min-height: 0;
}

.col-right {
  display: flex;
  flex-direction: column;
  gap: 3.2mm;
  min-height: 0;
}

/* Calendar Grid (Primary Functional Element) */
.calendar-card {
  background: var(--white);
  border: 0.3mm solid var(--silver);
  border-radius: 2.2mm;
  padding: 3mm 3.5mm 2.8mm;
  flex: 1.58;
  display: flex;
  flex-direction: column;
}

.cal-grid {
  display: flex;
  flex-direction: column;
  height: 100%;
  justify-content: space-between;
}

.cal-row {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  align-items: center;
}

.cal-head {
  padding-bottom: 1.6mm;
  margin-bottom: 0.8mm;
  border-bottom: 0.25mm solid var(--silver);
}

.cal-dow {
  text-align: center;
  font-size: 6.2pt;
  font-weight: 700;
  letter-spacing: 0.14em;
  color: var(--ink-muted);
}

.cal-dow.sun {
  color: var(--burgundy);
}

.cal-cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 9.8mm;
  position: relative;
  border-radius: 1.6mm;
}

.rows-6 .cal-cell {
  height: 8.2mm;
}

.day-num {
  font-size: 10.5pt;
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
  margin-top: -1.2mm;
}

.cal-cell.special-anniv {
  background: rgba(139, 104, 116, 0.14);
  border: 0.35mm solid var(--burgundy);
}
.cal-cell.special-anniv .day-num {
  color: var(--navy);
  font-size: 9pt;
  margin-top: -0.6mm;
}

.date-tag {
  font-size: 3.7pt;
  font-weight: 700;
  letter-spacing: 0.04em;
  line-height: 1.05;
  text-align: center;
  margin-top: 0.5mm;
  white-space: nowrap;
}

.bday-tag {
  color: var(--ivory);
  font-size: 3.5pt;
}

.anniv-tag {
  color: var(--burgundy);
  font-size: 3.1pt;
  letter-spacing: 0.02em;
  line-height: 1.08;
  white-space: normal;
}

/* Personal Note + Editorial Vector Illustration */
.note-card {
  background: var(--white);
  border: 0.3mm solid var(--silver);
  border-left: 1.1mm solid var(--navy);
  border-radius: 2.2mm;
  padding: 3mm 3.2mm 3mm 4mm;
  flex: 1;
  display: grid;
  grid-template-columns: 1fr 29mm;
  gap: 3mm;
  align-items: center;
}

.section-label {
  font-size: 6pt;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: var(--navy);
  text-transform: uppercase;
}

.note-text-wrap {
  display: flex;
  flex-direction: column;
  gap: 1.5mm;
}

.note-body {
  font-size: 7.4pt;
  line-height: 1.5;
  color: #22243A;
  font-weight: 400;
}

.note-visual {
  width: 29mm;
  height: 29mm;
  display: flex;
  align-items: center;
  justify-content: center;
}

.note-visual svg {
  width: 100%;
  height: 100%;
}

/* Writable Goals & Review Cards */
.write-card {
  background: var(--white);
  border: 0.3mm solid var(--silver);
  border-radius: 2.2mm;
  padding: 2.8mm 3.5mm 3mm;
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.write-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 1.5mm;
}

.write-hint {
  font-size: 5.8pt;
  color: var(--burgundy);
  font-weight: 500;
  font-style: italic;
}

.write-lines {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding-top: 2mm;
}

.w-line {
  width: 100%;
  border-bottom: 0.3mm solid var(--silver);
  height: 6.2mm;
}

/* Monthly Surprise Navy QR Card */
.qr-card {
  background: var(--navy);
  color: var(--ivory);
  border-radius: 2.4mm;
  padding: 3mm 3.5mm;
  flex: 1.02;
  display: flex;
  align-items: center;
  gap: 3.5mm;
}

.qr-box {
  width: 25.5mm;
  height: 25.5mm;
  background: var(--white);
  border-radius: 1.6mm;
  padding: 1.2mm;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.qr-box img {
  width: 100%;
  height: 100%;
  display: block;
}

.qr-info {
  display: flex;
  flex-direction: column;
  gap: 1.3mm;
  min-width: 0;
}

.qr-kicker {
  font-size: 5.8pt;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: var(--silver);
}

.qr-teaser {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 10pt;
  line-height: 1.22;
  color: var(--white);
  font-weight: 500;
}

.qr-unlock {
  display: inline-block;
  align-self: flex-start;
  margin-top: 0.6mm;
  font-size: 5.6pt;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ivory);
  background: rgba(139, 104, 116, 0.45);
  border: 0.25mm solid rgba(245, 242, 234, 0.28);
  padding: 0.8mm 2mm;
  border-radius: 99px;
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

.closing-note {
  font-size: 8.5pt;
  line-height: 1.6;
  color: var(--ink-muted);
  max-width: 115mm;
  margin-bottom: 5mm;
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
