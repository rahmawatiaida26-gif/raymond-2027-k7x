import json, os
M = [
("Januari","Buka kalau butuh semangat tahun baru","Happy birthday, Raymond Maulana! 🎂 Cowok kelahiran Solo 2005 ini resmi naik level jadi 22 tahun. Makasih sudah jadi orang yang sabar banget ngadepin aku. Semoga tahun ini rezekimu lancar, badan sehat, dan sambelmu selalu pedes. Level up ya, bukan cuma umur, tapi juga bagian jajanin aku 😝","Special Sambel (SS) 1x","Pilih menu SS favoritmu, aku yang bayar 🌶️"),
("Februari","Buka kalau kangen","Bulan ini katanya bulan kasih sayang, tapi buatku tiap hari juga. Kalau lagi kangen, ingat aja aku lagi mikirin kamu juga, kadang sambil laper. Jangan lupa makan, jangan lupa istirahat, dan jangan lupa kabarin aku ya 🫶","Es krim pilihan","Es krim rasa apa aja, aku traktir 🍦"),
("Maret","Buka kalau lagi capek","Kamu sudah berusaha keras, dan aku bangga banget. Capek itu boleh, nyerah jangan. Kalau perlu, istirahat dulu, nanti aku temenin. Anggap saja ini pelukan jarak jauh dari aku (dan dari Nailong 🐲)","Seblak endes","Seblak level bebas, aku yang bayar 🔥"),
("April","Buka kalau lagi bete","Katanya kalau bete jangan ambil keputusan penting dulu. Ambil napas, minum air, makan enak. Dan ingat, aku masih di sini, mau kamu lagi senyum atau lagi manyun 😌","Traktir minuman","Boba, kopi, atau apa pun yang kamu mau 🧋"),
("Mei","Buka kalau mau kencan","Aku suka banget momen simple bareng kamu, kayak makan di pinggir jalan sambil ngobrol hal nggak penting. Bulan ini kita bikin satu kenangan baru, ya. Kamu yang pilih filmnya, tapi jangan horor-horor banget 🙏","Movie night","Kamu pilih filmnya, aku siapin cemilannya 🍿"),
("Juni","Buka kalau butuh ketawa","Fakta: kamu lucu banget, apalagi kalau nggak sadar lagi ngelucu. Fakta lain: aku sayang kamu, apalagi kalau kamu lagi nggak sadar lagi ngapain. Dua-duanya valid ya 😂","Special Sambel (SS) 1x","Ronde kedua, siap-siap kepedesan 🌶️🌶️"),
("Juli","Buka di anniversary kita 💛","21 Juli 2027, tahun ketiga kita. Dari jadian di 2024 sampai sekarang, kita sudah lewat banyak hal, dan aku tetap pilih kamu. Makasih sudah bertahan dan terus tumbuh bareng aku. Happy 3rd anniversary, sayang ❤️","Dinner anniversary","Kamu pilih tempatnya, aku siapin hatinya 🍽️"),
("Agustus","Buka kalau lagi ragu sama diri sendiri","Kamu mungkin sering nggak sadar, tapi kamu orang baik yang kerja kerasnya nyata. Aku lihat kok. Jadi kalau lagi ragu, percaya aja sama dirimu, kayak aku percaya sama kamu 💪","Pijat 15 menit","Tukang pijat amatir siap bertugas 💆"),
("September","Buka kalau lagi laper tengah malam","Aku tahu kamu doyan makan apa aja, tapi tetap ada yang spesial. Bulan ini kita kulineran random, tanpa rencana, ikut perut saja. Kalau enak, kita catat. Kalau nggak, ya ketawain bareng 🤭","Seblak endes","Seblak lagi, karena kamu nggak bakal nolak 😎"),
("Oktober","Buka kalau mau dimanja","Bulan ini kamu raja sehari. Kamu yang atur, aku ikut. Mau rebahan, mau jalan, mau ke mana pun, aku ikut. Anggap ini hadiah karena kamu sudah sabar sama aku 👑","Hari bebas","Seharian aku nurut sama kamu (maksimal wajar ya) 😆"),
("November","Buka kalau lagi mikirin masa depan","Aku nggak tahu persis apa yang ada di depan, tapi aku tahu aku mau lewatin bareng kamu. Pelan-pelan, step by step, sambil makan enak. Semoga mimpimu satu per satu tercapai 🌟","Es krim 2 scoop","Boleh tambah topping, tapi jangan kebanyakan 😝"),
("Desember","Buka di akhir tahun","Satu tahun penuh sudah kita lewati, dan makasih sudah buka satu per satu pesanku. Semoga tiap bulannya terasa spesial. Siap-siap, tahun depan aku punya ide baru lagi ya. Love you, Raymond 💛","Combo spesial","SS + es krim + seblak, paket lengkap akhir tahun 🎁"),
]
tpl=open('tpl.html').read()
for i,(b,t,msg,v,vd) in enumerate(M,1):
    h=tpl
    for k,val in {"{{N}}":str(i),"{{BULAN}}":b,"{{TITLE}}":t,"{{MSG}}":msg,"{{VT}}":v,"{{VD}}":vd,"{{DATE}}":f"2027-{i:02d}-01"}.items():
        h=h.replace(k,val)
    open(f"{i:02d}.html","w").write(h)
open("index.html","w").write('<meta http-equiv="refresh" content="0;url=01.html">')
