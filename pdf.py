import calendar, qrcode, random
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
BASE="https://rahmawatiaida26-gif.github.io/raymond-2027-k7x/"
B=["JANUARI","FEBRUARI","MARET","APRIL","MEI","JUNI","JULI","AGUSTUS","SEPTEMBER","OKTOBER","NOVEMBER","DESEMBER"]
Q=["Level up, Raymond. Umur nambah, sambel tetap harus pedes.","Kalau kangen, ingat aku juga lagi mikirin kamu.","Capek boleh. Nyerah jangan. Aku temenin.","Bete? Tarik napas, minum, makan enak.","Satu kenangan baru bulan ini, kamu yang pilih filmnya.","Kamu lucu banget, apalagi kalau nggak sadar lagi ngelucu.","Tiga tahun. Dan aku tetap pilih kamu.","Percaya sama dirimu, kayak aku percaya sama kamu.","Kulineran random. Ikut perut aja.","Bulan ini kamu raja sehari.","Pelan-pelan, step by step, sambil makan enak.","Makasih sudah buka satu per satu. Sampai ketemu di 2028."]
SP={(1,19):"BIRTHDAY",(7,21):"ANNIV #3"}
W,H=landscape(A4)
BG="#0a0e1a";PAN="#121a2e";LN="#2a3656";YEL="#ffd84d";CY="#3de0ff";TX="#e8ecf5";DIM="#7c88a8";PK="#ff6b8b"
c=canvas.Canvas("Kalender-2027-Raymond.pdf",pagesize=(W,H))
def bg(): c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0)
def skyline(seed,y0,h,alpha=1):
    r=random.Random(seed);x=0
    cols=["#101830","#16223f","#1c2a4d"]
    while x<W:
        bw=r.randint(24,60);bh=r.randint(int(h*.3),h)
        c.setFillColor(cols[r.randint(0,2)]);c.rect(x,y0,bw,bh,fill=1,stroke=0)
        if r.random()<.25:
            c.setFillColor(cols[2]);c.rect(x+bw/2-1,y0+bh,2,r.randint(8,18),fill=1,stroke=0)
        wy=y0+8
        while wy<y0+bh-8:
            wx=x+5
            while wx<x+bw-8:
                if r.random()<.28:
                    c.setFillColor(YEL if r.random()<.75 else CY);c.rect(wx,wy,4,5,fill=1,stroke=0)
                wx+=9
            wy+=11
        x+=bw+r.randint(0,4)
def qr(url):
    qrcode.make(url,border=1).save("/tmp/q.png");return ImageReader("/tmp/q.png")
# cover
bg();skyline(1,0,330)
c.setFillColor(CY);c.setFont("Helvetica-Bold",11);c.drawString(60,H-70,"C A L E N D A R   &   B O O K")
c.setFillColor(TX);c.setFont("Helvetica-Bold",120);c.drawString(55,H-190,"2027")
c.setFillColor(YEL);c.rect(60,H-215,90,4,fill=1,stroke=0)
c.setFillColor(TX);c.setFont("Helvetica",16);c.drawString(60,H-250,"RAYMOND MAULANA")
c.setFillColor(DIM);c.setFont("Helvetica",10);c.drawString(60,H-270,"12 bulan. 12 pesan rahasia. 12 voucher. Scan QR tiap tanggal 1.")
c.setFont("Helvetica",9);c.setFillColor(YEL);c.drawRightString(W-50,H-70,"FROM AIDA")
c.showPage()
# intro
bg();c.setFillColor(CY);c.setFont("Helvetica-Bold",11);c.drawString(60,H-70,"CARA PAKAI")
y=H-130
for n,t in [("01","Tiap tanggal 1: scan QR bulan itu, baca pesan, klaim voucher."),("02","Tanggal 1: tulis GOALS bulan ini di kolom yang tersedia."),("03","Tanggal 29: isi EVALUASI. (Februari: tanggal 28.)"),("04","Screenshot voucher yang diklaim, kirim ke Aida.")]:
    c.setFillColor(YEL);c.setFont("Helvetica-Bold",30);c.drawString(60,y,n)
    c.setFillColor(TX);c.setFont("Helvetica",15);c.drawString(120,y+6,t);y-=75
skyline(2,0,110);c.showPage()
for m in range(1,13):
    bg();skyline(10+m,H-120,95)
    c.setFillColor(BG);c.rect(0,H-125,W,6,fill=1,stroke=0)
    c.setFillColor(CY);c.setFont("Helvetica-Bold",10);c.drawString(40,H-148,f"2027  /  {m:02d}")
    c.setFillColor(TX);c.setFont("Helvetica-Bold",46);c.drawString(38,H-196,B[m-1])
    c.setFillColor(YEL);c.rect(40,H-206,60,3,fill=1,stroke=0)
    # calendar
    cal=calendar.Calendar(0).monthdayscalendar(2027,m)
    x0,y0,cw,rh=40,H-235,52,36
    c.setFont("Helvetica-Bold",8)
    for i,d in enumerate(["SEN","SEL","RAB","KAM","JUM","SAB","MIN"]):
        c.setFillColor(PK if i==6 else DIM);c.drawCentredString(x0+i*cw+cw/2,y0,d)
    last=28 if m==2 else 29
    for r,wk in enumerate(cal):
        for i,d in enumerate(wk):
            if not d:continue
            cx=x0+i*cw+cw/2;cy=y0-28-r*rh
            special=d in (1,last) or (m,d) in SP
            if special:
                c.setFillColor(PAN);c.setStrokeColor(YEL if d==1 else (CY if d==last else PK))
                c.roundRect(cx-22,cy-9,44,30,5,fill=1,stroke=1)
            c.setFillColor(PK if i==6 else TX);c.setFont("Helvetica-Bold",14);c.drawCentredString(cx,cy+3,str(d))
            tag=SP.get((m,d)) or ("GOALS" if d==1 else ("EVAL" if d==last else None))
            if tag:
                c.setFont("Helvetica-Bold",5.5);c.setFillColor(YEL if d==1 else CY);c.drawCentredString(cx,cy-6,tag)
    # pesan
    c.setFillColor(PAN);c.roundRect(40,40,318,72,8,fill=1,stroke=0)
    c.setFillColor(YEL);c.setFont("Helvetica-Bold",7);c.drawString(54,98,"MESSAGE")
    c.setFillColor(TX);c.setFont("Helvetica-Oblique",11)
    words=Q[m-1].split();line="";yy=82
    for w in words:
        if c.stringWidth(line+" "+w,"Helvetica-Oblique",11)>290:c.drawString(54,yy,line);line=w;yy-=15
        else:line=(line+" "+w).strip()
    c.drawString(54,yy,line)
    # kanan: QR
    rx=392;rw=W-rx-40
    c.setFillColor(PAN);c.roundRect(rx,H-345,rw,200,8,fill=1,stroke=0)
    c.setFillColor("#ffffff");c.roundRect(rx+14,H-325,110,110,6,fill=1,stroke=0)
    c.drawImage(qr(f"{BASE}{m:02d}.html"),rx+19,H-320,100,100)
    c.setFillColor(CY);c.setFont("Helvetica-Bold",8);c.drawString(rx+140,H-240,"SECRET MESSAGE")
    c.setFillColor(TX);c.setFont("Helvetica-Bold",14);c.drawString(rx+140,H-262,"Scan tanggal 1")
    c.setFillColor(DIM);c.setFont("Helvetica",9);c.drawString(rx+140,H-278,"Isi: surat + voucher bulan ini")
    c.setFillColor(YEL);c.setFont("Helvetica-Bold",9);c.drawString(rx+140,H-300,f"1 {B[m-1].title()} 2027")
    # goals & eval
    bh=(H-345-40-12)/2
    for k,(lab,sub,col,yb) in enumerate([("GOALS BULAN INI","diisi tanggal 1",YEL,H-345-12-bh),("EVALUASI GOALS","diisi tanggal "+str(last),CY,40)]):
        c.setFillColor(PAN);c.roundRect(rx,yb,rw,bh,8,fill=1,stroke=0)
        c.setFillColor(col);c.setFont("Helvetica-Bold",9);c.drawString(rx+14,yb+bh-20,lab)
        c.setFillColor(DIM);c.setFont("Helvetica",7);c.drawRightString(rx+rw-14,yb+bh-20,sub)
        c.setStrokeColor(LN);yl=yb+bh-44
        while yl>yb+8:c.line(rx+14,yl,rx+rw-14,yl);yl-=19
    c.showPage()
bg();skyline(99,0,260)
c.setFillColor(TX);c.setFont("Helvetica-Bold",34);c.drawCentredString(W/2,H-170,"HAPPY BIRTHDAY, RAYMOND.")
c.setFillColor(YEL);c.rect(W/2-40,H-190,80,4,fill=1,stroke=0)
c.setFillColor(DIM);c.setFont("Helvetica",13);c.drawCentredString(W/2,H-225,"Semoga 2027 baik sama kamu. Aku selalu di sini.")
c.save()
