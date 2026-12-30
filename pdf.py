import calendar, qrcode
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
BASE="https://rahmawatiaida26-gif.github.io/raymond-2027-k7x/"
B=["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
T=["Buka kalau butuh semangat","Buka kalau kangen","Buka kalau lagi capek","Buka kalau lagi bete","Buka kalau mau kencan","Buka kalau butuh ketawa","Buka di anniversary kita","Buka kalau lagi ragu","Buka kalau laper tengah malam","Buka kalau mau dimanja","Buka kalau mikirin masa depan","Buka di akhir tahun"]
SP={(1,19):"Ultah Raymond",(7,21):"Anniv ke-3"}
W,H=landscape(A4);G="#b59a5b";INK="#3d3a35";BG="#f6f1e9"
c=canvas.Canvas("Kalender-2027-Raymond.pdf",pagesize=(W,H))
def bg(): c.setFillColor(BG);c.rect(0,0,W,H,fill=1,stroke=0)
bg();c.setFillColor(INK);c.setFont("Times-Roman",60);c.drawCentredString(W/2,H/2+20,"2027")
c.setFillColor(G);c.setFont("Times-Roman",14);c.drawCentredString(W/2,H/2+70,"K A L E N D E R   &   B U K U")
c.setFillColor(INK);c.setFont("Times-Italic",20);c.drawCentredString(W/2,H/2-30,"untuk Raymond Maulana")
c.setFont("Times-Roman",12);c.drawCentredString(W/2,H/2-60,"Scan QR tiap bulan. Pesannya terbuka tanggal 1.")
c.setFillColor(G);c.drawCentredString(W/2,60,"dari Aida")
c.showPage()
for m in range(1,13):
    bg()
    # kiri
    c.setFillColor(G);c.setFont("Times-Roman",11);c.drawString(50,H-55,"2027")
    c.setFillColor(INK);c.setFont("Times-Roman",44);c.drawString(50,H-100,B[m-1])
    cal=calendar.Calendar(0).monthdayscalendar(2027,m)
    x0,y0,cw,rh=50,H-160,58,52
    c.setFont("Times-Roman",11);c.setFillColor(G)
    for i,d in enumerate(["SEN","SEL","RAB","KAM","JUM","SAB","MIN"]):c.drawCentredString(x0+i*cw+cw/2,y0,d)
    for r,wk in enumerate(cal):
        for i,d in enumerate(wk):
            if not d:continue
            cx=x0+i*cw+cw/2;cy=y0-30-r*rh
            if (m,d) in SP:
                c.setFillColor("#ffd84d");c.circle(cx,cy+4,17,fill=1,stroke=0)
                c.setFillColor(INK);c.setFont("Times-Roman",8);c.drawCentredString(cx,cy-24,SP[(m,d)])
            c.setFillColor("#c0554f" if i==6 else INK);c.setFont("Times-Roman",17);c.drawCentredString(cx,cy,str(d))
    # kanan
    qx=W-250
    c.setStrokeColor(G);c.line(qx-30,60,qx-30,H-60)
    q=qrcode.make(f"{BASE}{m:02d}.html");q.save("/tmp/q.png")
    c.drawImage(ImageReader("/tmp/q.png"),qx,H/2-30,150,150)
    c.setFillColor(INK);c.setFont("Times-Italic",15);c.drawString(qx,H/2-55,T[m-1])
    c.setFont("Times-Roman",11);c.setFillColor(G);c.drawString(qx,H/2-80,f"Scan setelah tgl 1 {B[m-1]}")
    c.setFillColor(INK);c.setFont("Times-Roman",11);c.drawString(qx,H/2-110,"+ ada voucher spesial di dalamnya")
    c.showPage()
bg();c.setFillColor(INK);c.setFont("Times-Italic",24);c.drawCentredString(W/2,H/2+10,"Selamat ulang tahun, Raymond.")
c.setFont("Times-Roman",13);c.drawCentredString(W/2,H/2-25,"Semoga 2027 baik sama kamu. Aku selalu di sini. 💛".replace("💛",""))
c.save()
