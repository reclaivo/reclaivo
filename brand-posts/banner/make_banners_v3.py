import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
src=cv2.imread("orig_grey_banner.png")
mask=np.zeros(src.shape[:2],np.uint8); mask[88:380,688:1425]=255
clean=cv2.inpaint(src,mask,9,cv2.INPAINT_TELEA)
m=cv2.GaussianBlur(mask,(0,0),12)[...,None]/255.0
smooth=cv2.GaussianBlur(clean,(0,0),22).astype(np.float32)
clean=(clean.astype(np.float32)*(1-m)+smooth*m).astype(np.uint8)
art=Image.fromarray(cv2.cvtColor(clean,cv2.COLOR_BGR2RGB))
A="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
S=3
def wrap(d,text,f,maxw):
    lines=[];cur=""
    for w in text.split():
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=maxw*S: cur=t
        else: lines.append(cur);cur=w
    lines.append(cur);return lines
def spaced(d,x,y,text,f,track,fill):
    for c in text:
        d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+track*S
def make(base,W,H,x0,maxw,name_px,tag_px,mail_px,headline,out):
    hi=base.resize((W*S,H*S),Image.LANCZOS); d=ImageDraw.Draw(hi)
    an=ImageFont.truetype(A,name_px*S); tf=ImageFont.truetype(IM,tag_px*S); mf=ImageFont.truetype(IM,mail_px*S)
    lines=wrap(d,headline,tf,maxw)
    lh=tag_px*1.4
    total=name_px*1.25+14+4+22+len(lines)*lh+18+mail_px*1.3
    y=(H-total)/2
    spaced(d,x0*S,y*S,"ABYAN HAMMAD",an,4,(250,250,250)); y+=name_px*1.25+14
    d.rectangle([x0*S,y*S,(x0+54)*S,(y+4)*S],fill=(250,250,250)); y+=4+22
    for l in lines:
        d.text((x0*S,y*S),l,font=tf,fill=(225,225,225)); y+=lh
    y+=18
    spaced(d,x0*S,y*S,"BUSINESS ENQUIRIES: CONNECT@ABYANHAMMAD.COM",mf,2,(170,170,170))
    hi.resize((W,H),Image.LANCZOS).save(out,optimize=True); print(out)
X="Simplifying work and everyday life through better systems, practical technology and AI agents."
L="Improving Business Efficiency & Customer Experience Through Smarter Processes and AI Agents"
make(art,1500,500,710,680,66,27,17,X,"X_Header_1500x500.png")
li=art.crop((0,62,1500,437)).resize((1584,396),Image.LANCZOS)
make(li,1584,396,760,760,60,26,17,L,"LinkedIn_Banner_1584x396.png")
