import re
src=open("make_banners.py").read().split("def verified")[0]   # reuse font() and contour_bg()
exec(src)
from PIL import Image, ImageDraw
W,H=1640,624   # Facebook cover at 2x (shows as 820x312 on desktop)
bg=contour_bg(W,H,21).convert("RGB")
# soft dark vignette behind the text so it stays readable over the lines
import numpy as np
a=np.asarray(bg,np.float32); h,w=a.shape[:2]
yy,xx=np.mgrid[0:h,0:w]; cx,cy=w/2,h*0.5
m=np.exp(-(((xx-cx)/(w*0.30))**2+((yy-cy)/(h*0.34))**2))[...,None]
a=a*(1-0.78*m)
bg=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(bg)
def spaced(text,f,y,track,fill):
    widths=[d.textlength(c,font=f) for c in text]; total=sum(widths)+track*S*(len(text)-1)
    x=(w-total)/2
    for c,wd in zip(text,widths):
        d.text((x,y),c,font=f,fill=fill); x+=wd+track*S
name=font(True,104); web=font(False,36)
y0=H*S*0.5-150*S
spaced("ABYAN HAMMAD",name,y0,9,(255,255,255))
d.rectangle([w/2-48*S,y0+158*S,w/2+48*S,y0+163*S],fill=(163,230,53))
spaced("WWW.ABYANHAMMAD.COM",web,y0+190*S,6,(200,205,215))
im=bg.resize((W,H),Image.LANCZOS); im.save("Facebook_Cover_1640x624.png",optimize=True); print(im.size)
