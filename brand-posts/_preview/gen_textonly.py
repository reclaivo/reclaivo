import sys,subprocess
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
import cardlib as C
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
W,H=C.W,C.H
pal=dict(base=(238,238,238),line=(150,150,150))
TEXT="**The first hour decides the enquiry,** so automate the first reply."
SIZE=78; X0=90; MAXW=W-2*X0; LH=1.28
toks=C.tokenize(TEXT)
lines=[[]];cur=0;sp=pdfmetrics.stringWidth(" ","R",SIZE)
for w,hi,sb in toks:
    ww=pdfmetrics.stringWidth(w,"B" if hi else "R",SIZE); add=ww+(sp if (sb and lines[-1]) else 0)
    if lines[-1] and cur+add>MAXW: lines.append([]);cur=0;add=ww;sb=False
    cur+=add; lines[-1].append((w,hi,sb))
out='/home/claude/reclaivo/brand-posts/_preview/Quote_TextOnly_Example.pdf'
c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle("Quote text only example")
c.drawImage(ImageReader(C.topo(pal["base"],pal["line"],seed=11)),0,0,W,H)
total=len(lines)*SIZE*LH
y=H/2+total/2
for ln in lines:
    x=X0
    for k,(w,hi,sb) in enumerate(ln):
        if k>0 and sb: x+=sp
        f="B" if hi else "R"; c.setFont(f,SIZE); c.setFillColor(HexColor("#0A0A0A") if hi else HexColor("#4A5560"))
        c.drawString(x,y-SIZE*0.9,w); x+=pdfmetrics.stringWidth(w,f,SIZE)
    y-=SIZE*LH
c.showPage(); c.save()
subprocess.run(['pdftoppm','-png','-r','72','-singlefile',out,out[:-4]],check=True)
print(len(lines),'lines; block',round(total),'of',H)
