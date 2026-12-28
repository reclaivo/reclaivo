"""THE THREE APPROVED SINGLE IMAGE STYLES (Abyan, 27 Dec 2026). Every image is ONE 1080x1350 PNG.
1 twitter_card(out, paras, palette)  white tweet card on the topo background. Palette alternates violet, blue, lime in that order.
   paras is a list of (text, size, grey) like cardlib. Use **bold** for the one key phrase. No subheading, no page counter.
2 quote_image(out, text)  text only on the faint mono topo background, size 104, lines at 45 percent strength. **bold** key phrase.
3 imessage_image(out, messages, stamp)  cropped screenshot of a message thread. messages is a list of ('r' or 's', text).
   Received messages carry the profile picture (brand-posts/templates/pfp.png). Sent bubbles are blue. No status bar, no header,
   no input bar. A cut off bubble at the top, a time stamp such as today 2:37 pm (this is the ONE place a colon is allowed).
Samples are in brand-posts/templates. Check every PNG with the Read tool before scheduling."""
import os, subprocess, tempfile
from reportlab.pdfgen import canvas
import cardlib as CL
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); PFP=os.path.join(os.path.dirname(HERE),"templates","pfp.png")
R="/usr/share/fonts/opentype/inter/Inter-Regular.otf"

def _pdf_to_png(pdf,png):
    base=png[:-4]; subprocess.run(["pdftoppm","-png","-r","72","-singlefile",pdf,base],check=True)

def twitter_card(out,paras,palette):
    paras=[(t.lower(),sz,g) for t,sz,g in paras]   # ALL LOWERCASE forever (Abyan, 28 Dec 2026), only his name in the header keeps capitals
    keep=canvas.Canvas.drawRightString; canvas.Canvas.drawRightString=lambda *a,**k: None
    try:
        pdf=out[:-4]+"_tmp.pdf"; CL.build(pdf,"card",[paras],palette); _pdf_to_png(pdf,out); os.remove(pdf)
    finally: canvas.Canvas.drawRightString=keep

def quote_image(out,text,size=104):
    text=text.lower()   # ALL LOWERCASE forever (Abyan, 28 Dec 2026)
    orig=CL.topo
    CL.topo=lambda b,l,seed=11: orig(b,tuple(bb+(ll-bb)*0.45 for bb,ll in zip(b,l)),seed)
    try:
        pdf=out[:-4]+"_tmp.pdf"; CL.quote_card(pdf,"quote",text,size=size); _pdf_to_png(pdf,out); os.remove(pdf)
    finally: CL.topo=orig

def imessage_image(out,messages,stamp="today 2"+chr(58)+"37 pm",top_cut="sure, send it"):
    messages=[(w,t.lower()) for w,t in messages]   # ALL LOWERCASE forever (Abyan, 28 Dec 2026)
    S=2; W,H=1080*S,1350*S
    s=lambda v:int(v*S)
    src=Image.open(PFP).convert("RGB")
    im=Image.new("RGB",(W,H),(255,255,255)); d=ImageDraw.Draw(im)
    F=ImageFont.truetype(R,s(46)); FG=ImageFont.truetype(R,s(32))
    BLUE=(0,122,255); GREY=(233,233,235)
    def avatar(cx,cy,r):
        n=s(2*r); a=src.resize((n,n),Image.LANCZOS); m=Image.new("L",(n,n),0); ImageDraw.Draw(m).ellipse((0,0,n-1,n-1),fill=255)
        im.paste(a,(s(cx-r),s(cy-r)),m)
    def wrap(t,maxw):
        o=[];cur=""
        for w in t.split():
            x=(cur+" "+w).strip()
            if d.textlength(x,font=F)>maxw and cur: o.append(cur);cur=w
            else: cur=x
        return o+[cur]
    pad=s(30); mw=s(660); lh=s(60)
    def bubble(who,t,y,tail=True):
        L=wrap(t,mw); w=int(max(d.textlength(l,font=F) for l in L))+2*pad; h=len(L)*lh+2*pad-s(8)
        if who=="s": x0=s(1030)-w; fill=BLUE; tc=(255,255,255); c=(True,True,not tail,True)
        else: x0=s(150); fill=GREY; tc=(0,0,0); c=(True,True,True,not tail)
        d.rounded_rectangle((x0,y,x0+w,y+h),radius=s(42),fill=fill,corners=c)
        if tail:
            if who=="s": d.polygon([(x0+w-s(38),y+h-s(28)),(x0+w+s(14),y+h),(x0+w-s(18),y+h)],fill=fill)
            else: d.polygon([(x0+s(38),y+h-s(28)),(x0-s(14),y+h),(x0+s(18),y+h)],fill=fill)
        for j,l in enumerate(L): d.text((x0+pad,y+pad-s(6)+j*lh),l,font=F,fill=tc)
        if who=="r" and tail: avatar(75,(y+h)/S-44,44)
        return y+h
    bubble("s",top_cut,-s(100))
    d.text((s(540),s(150)),stamp,font=FG,fill=(130,130,138),anchor="mm")
    y=s(215)
    for who,t in messages: y=bubble(who,t,y)+s(28)
    if y/S>1330: raise ValueError(f"iMessage thread too tall ({y/S:.0f}), shorten the messages")
    im.resize((1080,1350),Image.LANCZOS).save(out)
