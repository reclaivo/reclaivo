import numpy as np
from PIL import Image, ImageDraw, ImageFont
src=open("make_banners.py").read().split("def verified")[0]
src=(src.replace("BLUE=(21,112,239)","BLUE=(235,235,235)").replace("[109,40,217]","[235,235,235]").replace("[15,150,140]","[235,235,235]")
        .replace("step=0.07","step=0.10").replace("alpha=(m*0.5)","alpha=(m*0.24)").replace("lw=1.6*S/2","lw=1.8*S/2"))
ns={}; exec(src,ns)
W,H=1640,624; S=ns["S"]
bg=ns["contour_bg"](W,H,5).convert("RGB")
a=np.asarray(bg,np.float32); h,w=a.shape[:2]
yy,xx=np.mgrid[0:h,0:w]
# gentle dark pad behind the name so it stays readable
m=np.exp(-(((xx-w/2)/(w*0.22))**2+((yy-142*S)/(70*S))**2))[...,None]
pass   # no text, so no dark pad
im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
im.resize((W,H),Image.LANCZOS).save("Facebook_Cover_1640x624.png",optimize=True)
