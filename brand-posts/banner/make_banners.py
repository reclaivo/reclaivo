import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
L="/usr/share/fonts/truetype/liberation/"
S=3  # supersample
BLUE=(21,112,239); INK=(15,20,25); SUB=(83,100,113)
def font(b,px): return ImageFont.truetype(L+("LiberationSans-Bold.ttf" if b else "LiberationSans-Regular.ttf"),int(px*S))
def contour_bg(W,H,seed):
    rng=np.random.default_rng(seed); w,h=W*S,H*S
    f=np.zeros((h,w),np.float32)
    for sc,wt in ((420,1.0),(210,0.45),(110,0.18)):
        gh,gw=h//sc+4,w//sc+4
        g=rng.random((gh,gw)).astype(np.float32)
        big=np.asarray(Image.fromarray(g).resize((gw*sc,gh*sc),Image.BICUBIC),np.float32)[sc:sc+h,sc:sc+w]
        f+=wt*big
    f=gaussian_filter(f,6)
    step=0.07
    gy,gx=np.gradient(f); mag=np.sqrt(gx**2+gy**2)+1e-6
    frac=(f/step)%1.0
    d=np.abs(frac-0.5)*step/mag   # distance in px from the line centre at frac 0.5
    lw=1.6*S/2
    m=np.clip(1-(d-lw*0.4)/ (lw*0.8),0,1)
    xs=np.linspace(0,1,w)[None,:]
    # colour drifts violet -> blue -> teal across the banner
    c0=np.array([109,40,217],np.float32); c1=np.array(BLUE,np.float32); c2=np.array([15,150,140],np.float32)
    t=xs[...,None]
    col=np.where(t<0.5,c0+(c1-c0)*(t/0.5),c1+(c2-c1)*((t-0.5)/0.5))
    col=np.broadcast_to(col,(h,w,3))
    alpha=(m*0.5)[...,None]
    base=np.full((h,w,3),5,np.float32)
    out=base*(1-alpha)+col*alpha
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def verified(d,cx,cy,r):
    pts=[(cx+r*(1+0.07*math.cos(8*a))*math.cos(a),cy+r*(1+0.07*math.cos(8*a))*math.sin(a)) for a in [i*2*math.pi/240 for i in range(240)]]
    d.polygon(pts,fill=(29,155,240))
    d.line([(cx-0.42*r,cy+0.02*r),(cx-0.1*r,cy+0.36*r),(cx+0.46*r,cy-0.3*r)],fill="white",width=int(r*0.26),joint="curve")
def li_icon(d,x,y,s):
    d.rounded_rectangle([x,y,x+s,y+s],radius=s*0.22,fill=(10,102,194))
    f=font(True,s/S*0.62); d.text((x+s/2,y+s/2+s*0.02),"in",font=f,fill="white",anchor="mm")
def x_icon(d,x,top,s):
    d.polygon([(x,top),(x+.28*s,top),(x+s,top+s),(x+.72*s,top+s)],fill=INK)
    wd=max(2,int(s*0.11))
    d.line([(x+.04*s,top+.98*s),(x+.43*s,top+.5*s)],fill=INK,width=wd)
    d.line([(x+.57*s,top+.36*s),(x+.96*s,top+.02*s)],fill=INK,width=wd)
def banner(W,H,out,card,sz,seed):
    bg=contour_bg(W,H,seed).convert("RGBA")
    x0,y0,x1,y1=[v*S for v in card]
    # soft blue glow behind the card
    glow=Image.new("RGBA",bg.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.rounded_rectangle([x0,y0,x1,y1],radius=36*S,fill=(21,112,239,110))
    glow=glow.filter(ImageFilter.GaussianBlur(38*S)); bg=Image.alpha_composite(bg,glow)
    # black fade so lines stay behind the card softly
    d=ImageDraw.Draw(bg)
    d.rounded_rectangle([x0,y0,x1,y1],radius=36*S,fill=(255,255,255,255),outline=(225,232,237,255),width=2*S)
    content=(sz['name']*1.28+sz['hand']*1.55+sz['head']*1.26*2+sz['head']*0.12+sz['body']*1.2)*S
    px=x0+sz['pad']*S; y=y0+((y1-y0)-content)/2
    nf=font(True,sz["name"]); d.text((px,y),"Abyan Hammad",font=nf,fill=INK)
    nw=d.textlength("Abyan Hammad",font=nf); verified(d,px+nw+sz["name"]*0.52*S,y+sz["name"]*0.62*S,sz["name"]*0.30*S)
    # three dots top right
    for i in range(3):
        cx=x1-sz["pad"]*S-(2-i)*22*S; cy=y+sz["name"]*0.55*S; d.ellipse([cx-5*S,cy-5*S,cx+5*S,cy+5*S],fill=SUB)
    y+=sz["name"]*1.28*S
    hf=font(False,sz["hand"]); ic=sz["hand"]*0.95*S
    li_icon(d,px,y+sz["hand"]*0.05*S,ic); tx=px+ic+10*S
    d.text((tx,y),"abyanhammad",font=hf,fill=SUB)
    tx+=d.textlength("abyanhammad",font=hf)+sz["gap"]*S
    x_icon(d,tx,y+sz["hand"]*0.08*S,ic*0.9); tx+=ic*0.9+10*S
    d.text((tx,y),"abyanhammad_",font=hf,fill=SUB)
    y+=sz["hand"]*1.55*S
    h1=font(True,sz["head"])
    for line in ("AI automation and AI agents","for small business, backed by real research."):
        d.text((px,y),line,font=h1,fill=BLUE); y+=sz["head"]*1.26*S
    y+=sz["head"]*0.12*S
    d.text((px,y),"One verified number, one idea, and what I would do with it.",font=font(False,sz["body"]),fill=INK)
    im=bg.convert("RGB").resize((W,H),Image.LANCZOS); im.save(out,optimize=True); print(out,im.size)
# X: 1500x500, avatar sits bottom left so the card starts at x 330
banner(1500,500,"X_Header_1500x500.png",(330,64,1440,436),dict(pad=44,name=46,hand=28,gap=28,head=46,body=33),7)
# LinkedIn: 1584x396, avatar and edge crop on the left, card starts at x 390
banner(1584,396,"LinkedIn_Banner_1584x396.png",(390,34,1548,362),dict(pad=36,name=40,hand=25,gap=24,head=40,body=29),11)
