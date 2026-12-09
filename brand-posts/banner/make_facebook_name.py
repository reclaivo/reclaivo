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
a=a*(1-0.92*m)
im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
anton=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",int(61*S))
bb=d.textbbox((0,0),"A",font=anton); TOP=115*S-bb[1]
text="ABYAN HAMMAD"; track=6*S
widths=[d.textlength(c,font=anton) for c in text]; x=(w-(sum(widths)+track*(len(text)-1)))/2
for c,wd in zip(text,widths):
    d.text((x,TOP),c,font=anton,fill=(250,250,250)); x+=wd+track
im.resize((W,H),Image.LANCZOS).save("Facebook_Cover_1640x624.png",optimize=True)
# phone preview with Facebook's overlays
p=Image.open("Facebook_Cover_1640x624.png").convert("RGB").crop((351,0,1279,562)).resize((1206,731)); dd=ImageDraw.Draw(p,"RGBA")
dd.rectangle([0,60,1206,125],fill=(255,0,0,70)); dd.rounded_rectangle([675,215,1170,320],radius=50,fill=(255,0,0,90))
dd.ellipse([345,470,860,980],fill=(0,120,255,90)); dd.rounded_rectangle([420,375,785,540],radius=60,fill=(255,160,0,90))
p.save("/tmp/phone_preview.png")
