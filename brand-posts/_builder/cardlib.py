import sys, re
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.utils import ImageReader
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
import textures
L="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("R",L+"LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("B",L+"LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("I",L+"LiberationSans-Italic.ttf"))
W,H=1080,1350
PALS={"violet":dict(base=(240,235,250),line=(130,105,205),acc="#6D28D9",pg="#4B3A8F"),
      "blue":dict(base=(232,243,254),line=(80,140,225),acc="#1570EF",pg="#2C5A94"),
      "lime":dict(base=(243,249,224),line=(120,165,45),acc="#4D7C0F",pg="#4F6B1C"),
      "rose":dict(base=(253,236,242),line=(215,95,140),acc="#BE185D",pg="#9D2A5C"),
      "teal":dict(base=(225,245,243),line=(50,150,140),acc="#0F766E",pg="#2A6B66"),
      "amber":dict(base=(254,243,224),line=(225,150,40),acc="#B45309",pg="#8A5A1E"),
      "mono":dict(base=(238,238,238),line=(150,150,150),acc="#0A0A0A",pg="#555555")}
INK=HexColor("#0F1419"); SUB=HexColor("#536471"); EDGE=HexColor("#E1E8ED"); DIV=HexColor("#EFF3F4")
CX,CW,PAD=70,940,52; TW=CW-2*PAD
MAXCH=1190  # card must stay fully inside the 1080x1350 frame with margin
def tokenize(text):
    toks=[]; pending=False
    for idx,seg in enumerate(text.split("**")):
        hi=(idx%2==1); first=True
        for m in re.finditer(r"(\s*)(\S+)",seg):
            lead,word=m.group(1),m.group(2)
            sb=bool(lead) or (first and pending)
            if not toks: sb=False
            toks.append((word,hi,sb)); first=False
        pending=seg.endswith(" ") or (seg=="" and pending)
    return toks
def wrap(text,size):
    lines=[[]];cur=0;sp=pdfmetrics.stringWidth(" ","R",size)
    for w,hi,sb in tokenize(text):
        ww=pdfmetrics.stringWidth(w,"B" if hi else "R",size)
        add=ww+(sp if (sb and lines[-1]) else 0)
        if lines[-1] and cur+add>TW: lines.append([]);cur=0;add=ww;sb=False
        cur+=add; lines[-1].append((w,hi,sb))
    return lines
def icons(c,y,i=99,n=10):
    T=(3,5,7,9) if n>5 else ((3,4,5,5) if n>3 else (2,3,3,3))
    c.setStrokeColor(SUB); c.setLineWidth(4); c.setLineCap(1); c.setLineJoin(1)
    xs=[CX+PAD+20, CX+PAD+240, CX+PAD+460, CX+PAD+680]
    c.setStrokeColor(HexColor("#1D9BF0") if i>=T[2] else SUB); x=xs[0]; c.roundRect(x-22,y-16,44,32,10,fill=0,stroke=1); c.line(x-8,y-16,x-14,y-28); c.line(x-14,y-28,x+2,y-16)
    c.setStrokeColor(HexColor("#00A870") if i>=T[1] else SUB); x=xs[1]; c.line(x-20,y+14,x+16,y+14); c.line(x+16,y+14,x+8,y+22); c.line(x+16,y+14,x+8,y+6)
    c.line(x+20,y-14,x-16,y-14); c.line(x-16,y-14,x-8,y-6); c.line(x-16,y-14,x-8,y-22)
    lk=i>=T[0]; c.setStrokeColor(HexColor("#F91880") if lk else SUB); c.setFillColor(HexColor("#F91880")); x=xs[2]; p=c.beginPath(); s=22
    p.moveTo(x,y-0.9*s); p.curveTo(x-1.5*s,y-0.1*s,x-0.8*s,y+1.1*s,x,y+0.4*s)
    p.curveTo(x+0.8*s,y+1.1*s,x+1.5*s,y-0.1*s,x,y-0.9*s); c.drawPath(p,stroke=1,fill=1 if lk else 0)
    c.setStrokeColor(HexColor("#1D9BF0") if i>=T[3] else SUB); x=xs[3]; c.line(x,y+22,x,y-8); c.line(x,y+22,x-9,y+13); c.line(x,y+22,x+9,y+13)
    c.line(x-18,y-4,x-18,y-20); c.line(x-18,y-20,x+18,y-20); c.line(x+18,y-20,x+18,y-4)
def _sq(c,x,y,s,col):
    c.setFillColor(HexColor(col)); c.roundRect(x,y,s,s,s*0.22,fill=1,stroke=0)
def li_logo(c,x,y,s):
    c.saveState(); _sq(c,x,y,s,"#0A66C2"); c.setFillColor(HexColor("#FFFFFF"))
    c.circle(x+s*0.25,y+s*0.73,s*0.075,fill=1,stroke=0)
    c.rect(x+s*0.19,y+s*0.22,s*0.12,s*0.37,fill=1,stroke=0)
    c.rect(x+s*0.40,y+s*0.22,s*0.12,s*0.37,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineWidth(s*0.12); c.setLineCap(0)
    p=c.beginPath(); p.moveTo(x+s*0.46,y+s*0.50); p.curveTo(x+s*0.52,y+s*0.66,x+s*0.76,y+s*0.66,x+s*0.76,y+s*0.44); p.lineTo(x+s*0.76,y+s*0.22); c.drawPath(p,stroke=1,fill=0)
    c.restoreState()
def x_logo(c,x,y,s):
    c.saveState(); _sq(c,x,y,s,"#000000"); c.setStrokeColor(HexColor("#FFFFFF")); c.setLineCap(0)
    c.setLineWidth(s*0.13); c.line(x+s*0.24,y+s*0.78,x+s*0.76,y+s*0.22)
    c.setLineWidth(s*0.07); c.line(x+s*0.24,y+s*0.22,x+s*0.76,y+s*0.78)
    c.restoreState()
def threads_logo(c,x,y,s):
    """Threads mark: one looping stroke (outer swirl, inner bowl, hooked tail) on a black rounded square"""
    c.saveState(); _sq(c,x,y,s,"#000000")
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineCap(1); c.setLineJoin(1); c.setLineWidth(s*0.092)
    def P(u,v): return (x+s*u, y+s*v)
    # outer swirl: starts at the bowl on the right, rises over the top, down the left, round the bottom and ends in a hooked tail
    p=c.beginPath(); p.moveTo(*P(0.745,0.545))
    p.curveTo(*P(0.74,0.80),*P(0.60,0.84),*P(0.50,0.84))
    p.curveTo(*P(0.32,0.84),*P(0.21,0.69),*P(0.21,0.50))
    p.curveTo(*P(0.21,0.30),*P(0.31,0.16),*P(0.50,0.16))
    p.curveTo(*P(0.66,0.16),*P(0.77,0.25),*P(0.795,0.355))
    c.drawPath(p,stroke=1,fill=0)
    # inner bowl, joined to the swirl on its right side
    p=c.beginPath(); p.moveTo(*P(0.745,0.545))
    p.curveTo(*P(0.70,0.62),*P(0.43,0.62),*P(0.40,0.42))
    p.curveTo(*P(0.38,0.28),*P(0.56,0.26),*P(0.64,0.33))
    p.curveTo(*P(0.71,0.39),*P(0.745,0.46),*P(0.745,0.545))
    c.drawPath(p,stroke=1,fill=0)
    c.restoreState()
def x_badge(c,x,y,s):
    import math
    c.saveState(); c.setFillColor(HexColor("#1D9BF0"))
    p=c.beginPath(); n=8
    for k in range(n*2):
        a=math.pi*k/n; r=s/2*(1.0 if k%2==0 else 0.80)
        px,py=x+s/2+r*math.cos(a),y+s/2+r*math.sin(a)
        (p.moveTo if k==0 else p.lineTo)(px,py)
    p.close(); c.drawPath(p,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineWidth(s*0.11); c.setLineCap(1); c.setLineJoin(1)
    c.line(x+s*0.28,y+s*0.5,x+s*0.44,y+s*0.34); c.line(x+s*0.44,y+s*0.34,x+s*0.73,y+s*0.67)
    c.restoreState()
def li_badge(c,x,y,s):
    c.saveState(); c.setFillColor(HexColor("#0A66C2"))
    p=c.beginPath(); p.moveTo(x+s*0.5,y); p.curveTo(x+s*0.2,y+s*0.1,x,y+s*0.12,x,y+s*0.35)
    p.lineTo(x,y+s*0.72); p.curveTo(x,y+s*0.9,x+s*0.2,y+s*0.96,x+s*0.5,y+s); 
    p.curveTo(x+s*0.8,y+s*0.96,x+s,y+s*0.9,x+s,y+s*0.72); p.lineTo(x+s,y+s*0.35)
    p.curveTo(x+s,y+s*0.12,x+s*0.8,y+s*0.1,x+s*0.5,y); p.close(); c.drawPath(p,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineWidth(s*0.11); c.setLineCap(1); c.setLineJoin(1)
    c.line(x+s*0.27,y+s*0.5,x+s*0.43,y+s*0.34); c.line(x+s*0.43,y+s*0.34,x+s*0.74,y+s*0.68)
    c.restoreState()
HEAD_H=200; FOOT_H=130; TARGET_CH=1010   # every slide of a post gets the same card height
def card_h(paras,scale):
    blocks=[(wrap(t,s*scale),s*scale,g) for t,s,g in paras]
    body_h=sum(len(l)*s*1.32 for l,s,g in blocks)+34*(len(blocks)-1)
    return HEAD_H+body_h+FOOT_H+90,blocks,body_h
def shine(top,ch,pal):
    """subtle liquid glass touch on the white card: faint colour at the rim, a soft sheen, a thin highlight. Centre stays pure white."""
    import numpy as np
    from PIL import Image
    w,h=CW,int(round(ch)); R=40.0
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); xx+=0.5; yy+=0.5
    qx=np.abs(xx-w/2)-(w/2-R); qy=np.abs(yy-h/2)-(h/2-R)
    sd=np.sqrt(np.maximum(qx,0)**2+np.maximum(qy,0)**2)+np.minimum(np.maximum(qx,qy),0)-R   # <0 inside
    d=np.maximum(-sd,0)                                   # distance in from the edge
    acc=np.array([int(pal["acc"][k:k+2],16) for k in (1,3,5)],np.float32)
    rgb=np.zeros((h,w,3),np.float32); al=np.zeros((h,w),np.float32)
    # 1 coloured lens edge, strongest along the top left and bottom right
    edge=np.exp(-d/16.0); tl=np.clip(1.15-((xx/w)*0.8+(yy/h)*0.9),0,1); br=np.clip(((xx/w)*0.8+(yy/h)*0.9)-0.75,0,1)
    a1=edge*(0.05+0.09*tl+0.08*br)
    # 2 soft diagonal sheen across the top left corner
    sheen=np.clip(1-(((xx/w)*0.75+(yy/h)*1.0)/0.62),0,1)**2*0.05
    # 3 thin inner highlight just inside the edge (reads as a glass bevel)
    rim=np.clip(1-np.abs(d-2.5)/1.6,0,1)*0.18
    # 4 tiny specular arc near the top
    spec=np.exp(-(((yy-14)/5.0)**2))*np.clip(1-np.abs(xx/w-0.30)/0.20,0,1)*(d>10)*0.10
    rgb=acc[None,None,:]*np.ones((h,w,1),np.float32)
    A=np.clip(a1+sheen,0,1)
    out=np.zeros((h,w,4),np.float32); out[...,:3]=rgb; out[...,3]=A
    # white highlights composited over the colour layer
    hl=np.clip(rim+spec,0,1)
    out[...,:3]=out[...,:3]*(1-hl[...,None])+255*hl[...,None]
    out[...,3]=np.clip(A+hl-A*hl,0,1)
    out[...,3]*=(sd<0)
    out[...,3]*=255
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8),"RGBA")
def tweet(c,first,bg,pal,i,n,paras,scale=1.0,ch=None):
    if not first: c.showPage()
    c.drawImage(ImageReader(bg),0,0,W,H)
    need,blocks,body_h=card_h(paras,scale)
    if ch is None: ch=need
    if need>ch+0.5 or ch>MAXCH: raise ValueError(f'SLIDE {i} TOO TALL: card {need:.0f} > {ch:.0f} (max {MAXCH}). Cut text or split. Card would leave the frame.')
    top=H/2+ch/2+20; bot=top-ch
    for k in range(18):
        c.setFillColor(Color(0.15,0.1,0.3,alpha=0.011)); e=k*5
        c.roundRect(CX-e,bot-e-20,CW+2*e,ch+2*e,40+e,fill=1,stroke=0)
    c.setFillColor(HexColor("#FFFFFF")); c.roundRect(CX,bot,CW,ch,40,fill=1,stroke=0)
    c.drawImage(ImageReader(shine(top,ch,pal)),CX,bot,CW,ch,mask='auto')
    c.setStrokeColor(EDGE); c.setLineWidth(2); c.roundRect(CX,bot,CW,ch,40,fill=0,stroke=1)
    c.setFillColor(INK); c.setFont("B",42); c.drawString(CX+PAD,top-90,"Abyan Hammad")
    nw=pdfmetrics.stringWidth("Abyan Hammad","B",42); x_badge(c,CX+PAD+nw+14,top-90-4,38)
    c.setFillColor(SUB); c.setFont("R",32)
    li_logo(c,CX+PAD,top-146,28); c.drawString(CX+PAD+42,top-146,"abyanhammad")
    x_logo(c,CX+PAD,top-190,28); threads_logo(c,CX+PAD+36,top-190,28); c.drawString(CX+PAD+76,top-190,"abyanhammad_")
    for k in range(3): c.circle(CX+CW-PAD-60+k*22,top-84,4.5,fill=1,stroke=0)
    free=ch-need
    y=top-HEAD_H-30-free*0.40
    for lines,size,grey in blocks:
        for ln in lines:
            x=CX+PAD; sp=pdfmetrics.stringWidth(" ","R",size)
            for k,(w,hi,sb) in enumerate(ln):
                if k>0 and sb: x+=sp
                f="B" if hi else ("I" if grey=="i" else "R"); c.setFont(f,size); c.setFillColor(HexColor(pal["acc"]) if hi else (SUB if grey else INK))
                c.drawString(x,y-size*0.9,w); x+=pdfmetrics.stringWidth(w,f,size)
            y-=size*1.32
        y-=34*scale
    c.setStrokeColor(DIV); c.setLineWidth(2); c.line(CX+PAD,bot+FOOT_H,CX+CW-PAD,bot+FOOT_H)
    icons(c,bot+FOOT_H/2,i,n)
    c.setFillColor(HexColor(pal["pg"])); c.setFont("R",28); c.drawRightString(W-70,60,f"{i}/{n}")


def topo(base_c,line_c,seed=11):
    textures.W,textures.H=W,H
    textures.rng=np.random.default_rng(seed)
    f=textures.field([140,320,700],[0.7,1.0,1.2])
    f=gaussian_filter(f.astype(np.float32),6)
    f=(f-f.min())/(f.max()-f.min())
    lines=np.abs(((f*14)%1.0)-0.5)
    m=np.clip(1-lines/0.035,0,1)[...,None]**1.5
    base=np.zeros((H,W,3),np.float32); base[...]=base_c
    base=base*(1-0.5*m)+np.array(line_c,np.float32)*0.5*m
    textures.rng=np.random.default_rng(seed+1)
    return textures.grain(Image.fromarray(np.clip(base,0,255).astype(np.uint8)),1.8)

def build(out,title,slides,palette):
    c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle(title); c.setAuthor("Abyan Hammad")
    p=PALS[palette]; n=len(slides); bgs=[topo(p["base"],p["line"],seed=11+7*k) for k in range(n)]
    scale=1.0   # one text scale for the whole post so every card is the same height
    while scale>0.84 and max(card_h(sl,scale)[0] for sl in slides)>TARGET_CH: scale=round(scale-0.02,2)
    ch=max(TARGET_CH,max(card_h(sl,scale)[0] for sl in slides))
    for i,paras in enumerate(slides,1): tweet(c,i==1,bgs[i-1],p,i,n,paras,scale,ch)
    c.showPage(); c.save()


def quote_card(out,title,text,size=78,x0=90):
    """Approved quote card (Abyan, 14 Dec 2026): TEXT ONLY on the mono (black and gray) topo background.
    No white card, no name, no logos, no icons, no page counter. Use **bold** for the key phrase (black bold);
    the rest is slate gray regular. Single page, 1080x1350. Start from the next batch only (rule BB)."""
    p=PALS["mono"]; maxw=W-2*x0; lh=1.28
    sp=pdfmetrics.stringWidth(" ","R",size); lines=[[]]; cur=0
    for w,hi,sb in tokenize(text):
        ww=pdfmetrics.stringWidth(w,"B" if hi else "R",size); add=ww+(sp if (sb and lines[-1]) else 0)
        if lines[-1] and cur+add>maxw: lines.append([]); cur=0; add=ww; sb=False
        cur+=add; lines[-1].append((w,hi,sb))
    c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle(title); c.setAuthor("Abyan Hammad")
    c.drawImage(ImageReader(topo(p["base"],p["line"],seed=11)),0,0,W,H)
    y=H/2+len(lines)*size*lh/2
    for ln in lines:
        x=x0
        for k,(w,hi,sb) in enumerate(ln):
            if k>0 and sb: x+=sp
            f="B" if hi else "R"; c.setFont(f,size); c.setFillColor(HexColor(p["acc"]) if hi else HexColor("#4A5560"))
            c.drawString(x,y-size*0.9,w); x+=pdfmetrics.stringWidth(w,f,size)
        y-=size*lh
    c.showPage(); c.save()
