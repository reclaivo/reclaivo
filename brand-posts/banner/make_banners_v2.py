import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
L="/usr/share/fonts/truetype/liberation/"
S=3
INK=(15,20,25); SUB=(83,100,113); LIME=(77,124,15)
def font(b,px): return ImageFont.truetype(L+("LiberationSans-Bold.ttf" if b else "LiberationSans-Regular.ttf"),int(round(px*S)))
src=Image.open("orig_x_screenshot.jpg").convert("RGB").crop((0,205,1200,605))   # the 1500x500 banner as seen at 0.8 scale
art_x=src.resize((1500,500),Image.LANCZOS)
def verified(d,cx,cy,r):
    pts=[(cx+r*(1+0.07*math.cos(8*a))*math.cos(a),cy+r*(1+0.07*math.cos(8*a))*math.sin(a)) for a in [i*2*math.pi/240 for i in range(240)]]
    d.polygon(pts,fill=(29,155,240))
    d.line([(cx-0.42*r,cy+0.02*r),(cx-0.1*r,cy+0.36*r),(cx+0.46*r,cy-0.3*r)],fill="white",width=int(r*0.26),joint="curve")
def make(art,W,H,card,k,out):
    base=art.resize((W*S,H*S),Image.LANCZOS).convert("RGBA")
    x0,y0,x1,y1=[v*S for v in card]
    glow=Image.new("RGBA",base.size,(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle([x0,y0,x1,y1],radius=34*S,fill=(109,60,217,90))
    base=Image.alpha_composite(base,glow.filter(ImageFilter.GaussianBlur(30*S)))
    d=ImageDraw.Draw(base)
    d.rounded_rectangle([x0,y0,x1,y1],radius=34*S,fill=(255,255,255,255),outline=(225,232,237,255),width=2*S)
    pad=34*k*S; px=x0+pad
    sizes=dict(small=26*k,name=58*k,tag=27*k)
    heights=sizes['small']*1.4*2+6*k+sizes['name']*1.2+12*k+3*k+16*k+sizes['tag']*1.3*2
    y=y0+((y1-y0)-heights*S)/2
    # three dots top right (carousel style)
    for i in range(3):
        cx=x1-pad-(2-i)*20*k*S; cy=y0+40*k*S; d.ellipse([cx-5*k*S,cy-5*k*S,cx+5*k*S,cy+5*k*S],fill=SUB)
    f=font(False,sizes['small'])
    d.text((px,y),"connect@abyanhammad.com",font=f,fill=SUB); y+=sizes['small']*1.4*S
    d.text((px,y),"www.abyanhammad.com",font=f,fill=(29,155,240)); y+=(sizes['small']*1.4+6*k)*S
    nf=font(True,sizes['name']); d.text((px,y),"Abyan Hammad",font=nf,fill=INK)
    nw=d.textlength("Abyan Hammad",font=nf); verified(d,px+nw+sizes['name']*0.5*S,y+sizes['name']*0.66*S,sizes['name']*0.3*S)
    y+=(sizes['name']*1.2+12*k)*S
    d.rectangle([px,y,px+54*k*S,y+3*k*S],fill=LIME); y+=(3*k+16*k)*S
    tf=font(False,sizes['tag']); tb=font(True,sizes['tag'])
    d.text((px,y),"Helping small businesses get ",font=tf,fill=SUB)
    tx=px+d.textlength("Helping small businesses get ",font=tf)
    d.text((tx,y),"time back",font=tb,fill=LIME)
    y+=sizes['tag']*1.3*S
    d.text((px,y),"with AI automation.",font=tf,fill=SUB)
    im=base.convert("RGB").resize((W,H),Image.LANCZOS); im.save(out,optimize=True); print(out,im.size)
make(art_x,1500,500,(585,112,1168,442),1.0,"X_Header_1500x500.png")
# LinkedIn 4:1: centre crop of the same artwork, card kept in the same place
li=art_x.crop((0,62,1500,437)).resize((1584,396),Image.LANCZOS)
make(li,1584,396,(610,40,1262,360),0.86,"LinkedIn_Banner_1584x396.png")
