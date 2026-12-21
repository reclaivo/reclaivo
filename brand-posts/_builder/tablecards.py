"""Table and marked up slides for photocards (Abyan 21 Dec 2026). Same card, header, footer and photo as photocards.py.
A slide is either the usual list of paras, or a dict: {"title":str, "cols":[widths], "head":[str], "rows":[[cell,...]], "note":str|None}
Cell types: "text" | ("ok","text") tick | ("no","text") cross | ("mark","line","highlight text") quote with the highlight marked |
("flag","text") amber warning pill. **bold** is not parsed here; first column is bold automatically."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import photocards as P
from photocards import *
from reportlab.lib.colors import Color
TS=30   # table text size
def _wrap(text,font,size,maxw):
    out=[];cur=""
    for w in text.split():
        t=(cur+" "+w).strip()
        if pdfmetrics.stringWidth(t,font,size)<=maxw: cur=t
        else:
            if cur: out.append(cur)
            cur=w
    if cur: out.append(cur)
    return out or [""]
def _cell_lines(cell,font,w):
    if isinstance(cell,str): return _wrap(cell,font,TS,w-28),None
    kind=cell[0]
    if kind=="text": return _wrap(cell[1],font,TS,w-28),None
    if kind in("ok","no"): return _wrap(cell[1],font,TS,w-28-44),kind
    if kind=="flag": return _wrap(cell[1],"B",TS,w-28-44),kind
    if kind=="mark": return _wrap(cell[1],"I",TS,w-28),kind
def _tick(c,x,y,col):
    c.setFillColor(col); c.circle(x,y,15,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineWidth(4); c.setLineCap(1); c.setLineJoin(1)
    c.line(x-7,y,x-2,y-6); c.line(x-2,y-6,x+8,y+7)
def _cross(c,x,y,col):
    c.setFillColor(col); c.circle(x,y,15,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#FFFFFF")); c.setLineWidth(4); c.setLineCap(1)
    c.line(x-6,y-6,x+6,y+6); c.line(x-6,y+6,x+6,y-6)
def _flag(c,x,y,col):
    c.setFillColor(col); c.circle(x,y,15,fill=1,stroke=0)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("B",24); c.drawCentredString(x,y-8,"!")
def draw_table(c,x,y_top,spec,acc):
    widths=spec["cols"]; head=spec["head"]; rows=spec["rows"]; LH=TS*1.3; PADY=16
    ACC=HexColor(acc); INK=HexColor("#0A0A0A"); GRY=HexColor("#3A4249"); RED=HexColor("#B42318"); AMB=HexColor("#B45309")
    # header
    hh=LH+2*PADY; tint=Color(*[int(acc[k:k+2],16)/255 for k in (1,3,5)],alpha=0.14)
    c.setFillColor(tint); c.roundRect(x,y_top-hh,sum(widths),hh,14,fill=1,stroke=0)
    cx=x
    for w,t in zip(widths,head):
        c.setFillColor(ACC); c.setFont("B",TS-2); c.drawString(cx+14,y_top-PADY-TS*0.9,t); cx+=w
    y=y_top-hh
    for r,row in enumerate(rows):
        cells=[_cell_lines(cell,"B" if k==0 else "R",widths[k]) for k,cell in enumerate(row)]
        n=max(len(l) for l,_ in cells); rh=n*LH+2*PADY
        cx=x
        for k,(cell,(lines_,kind)) in enumerate(zip(row,cells)):
            w=widths[k]; tx=cx+14; ty=y-PADY-TS*0.9
            if kind=="mark":
                # highlight the marked words on the line they sit in
                hl=cell[2]; 
                for li,ln in enumerate(lines_):
                    pos=ln.find(hl)
                    if pos>=0:
                        x0=tx+pdfmetrics.stringWidth(ln[:pos],"I",TS); x1=x0+pdfmetrics.stringWidth(hl,"I",TS)
                        c.setFillColor(Color(*[int((ACC.hexval() if hasattr(ACC,'hexval') else '0')[0:0] or 0)]*0,alpha=0) if False else Color(1,0.84,0.2,alpha=0.55))
                        c.roundRect(x0-4,ty-li*LH-6,x1-x0+8,TS+6,6,fill=1,stroke=0)
                for li,ln in enumerate(lines_): c.setFillColor(GRY); c.setFont("I",TS); c.drawString(tx,ty-li*LH,ln)
            else:
                off=0
                if kind:
                    iy=y-rh/2
                    {"ok":_tick,"no":_cross,"flag":_flag}[kind](c,tx+15,iy,{"ok":ACC,"no":RED,"flag":AMB}[kind]); off=44
                ty2=y-rh/2+(len(lines_)*LH)/2-TS*0.9 if kind else ty
                for li,ln in enumerate(lines_):
                    f="B" if (k==0 or kind=="flag") else "R"; c.setFont(f,TS); c.setFillColor(INK if k==0 else (AMB if kind=="flag" else GRY)); c.drawString(tx+off,ty2-li*LH,ln)
            cx+=w
        y-=rh
        c.setStrokeColor(Color(0,0,0,alpha=0.12)); c.setLineWidth(2); c.line(x,y,x+sum(widths),y)
    return y
def table_slide(c,first,bgbase,lines,i,n,spec,pal):
    P.PAL=PALS[pal]; PALX=P.PAL
    if not first: c.showPage()
    ch=CARD_H; top=H/2+ch/2+20; bot=top-ch
    img=bgbase.copy(); ln=lines[...,None]
    img=(img.astype(np.float32)*(1-0.9*ln)+(np.array(PALX['line'][::-1],np.float32)*0.55+255*0.45)*0.9*ln).astype(np.uint8)
    img=glass_card(img,lines,CX,H-top,CW,ch)
    path=f"{OUT}/_tb{i}.png"; cv2.imwrite(path,img); c.drawImage(ImageReader(path),0,0,W,H)
    c.drawImage(ImageReader(shine(top,ch,PALX)),CX,bot,CW,ch,mask='auto')
    WHT=HexColor("#0A0A0A"); GRY=HexColor("#3A4249"); ACC=HexColor(PALX["acc"])
    c.setFillColor(WHT); c.setFont("B",42); c.drawString(CX+PAD,top-90,"Abyan Hammad")
    nw=pdfmetrics.stringWidth("Abyan Hammad","B",42); x_badge(c,CX+PAD+nw+14,top-90-4,38)
    c.setFillColor(GRY); c.setFont("R",32)
    li_logo(c,CX+PAD,top-146,28); c.drawString(CX+PAD+42,top-146,"abyanhammad")
    x_logo(c,CX+PAD,top-190,28); threads_logo(c,CX+PAD+36,top-190,28); c.drawString(CX+PAD+76,top-190,"abyanhammad_")
    for k in range(3): c.circle(CX+CW-PAD-60+k*22,top-84,4.5,fill=1,stroke=0)
    y=top-HEAD_H-30
    c.setFillColor(WHT); c.setFont("B",50); c.drawString(CX+PAD,y-50*0.9,spec["title"]); y-=50*1.32+26
    yend=draw_table(c,CX+PAD,y,spec,PALX["acc"])
    if spec.get("note"):
        c.setFillColor(GRY); c.setFont("I",30)
        for li,t in enumerate(_wrap(spec["note"],"I",30,TW)): c.drawString(CX+PAD,yend-44-li*40,t)
    c.setStrokeColor(Color(0,0,0,alpha=0.18)); c.setLineWidth(2); c.line(CX+PAD,bot+FOOT_H,CX+CW-PAD,bot+FOOT_H)
    C.SUB=GRY; icons(c,bot+FOOT_H/2,i,n)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("R",28); c.drawRightString(W-70,60,f"{i}/{n}")
    return yend-bot-FOOT_H
def build_mixed(out,title,slides,pal,photo):
    """slides: list of para lists (normal) or dicts (table slides). Normal slides use photocards.tweet_glass."""
    P.PAL=PALS[pal]; bg=photo_bg(photo); lines=lines_layer()
    c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle(title); n=len(slides)
    paras=[s for s in slides if not isinstance(s,dict)]
    def fit(group):
        sc=1.5
        while sc>0.7 and max(card_h(sl,sc)[0] for sl in group)>CARD_H: sc=round(sc-0.01,2)
        return sc
    cscale=fit(paras[:1]) if not isinstance(slides[0],dict) else 1.0
    rest=[s for s in slides[1:] if not isinstance(s,dict)]; scale=fit(rest) if rest else cscale
    for i,s in enumerate(slides,1):
        if isinstance(s,dict): spare=table_slide(c,i==1,bg,lines,i,n,s,pal); print("table slide",i,"spare px",round(spare))
        else: P.tweet_glass(c,i==1,bg,lines,i,n,s,cscale if i==1 else scale,CARD_H)
    c.showPage(); c.save()
