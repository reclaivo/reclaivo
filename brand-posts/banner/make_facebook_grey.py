import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
src=cv2.imread("orig_grey_banner.png")
mask=np.zeros(src.shape[:2],np.uint8)
mask[88:380,688:1425]=255                      # all the text: handle, website, name, underline, tagline
clean=cv2.inpaint(src,mask,9,cv2.INPAINT_TELEA)
# smooth the filled area a little so it blends with the faint lines
blur=cv2.GaussianBlur(clean,(0,0),6); m=cv2.GaussianBlur(mask,(0,0),12)[...,None]/255.0
smooth=cv2.GaussianBlur(clean,(0,0),22).astype(np.float32)
clean=(clean.astype(np.float32)*(1-m)+smooth*m).astype(np.uint8)   # smooth empty text area, new lines are added later
art=Image.fromarray(cv2.cvtColor(clean,cv2.COLOR_BGR2RGB))
W,H=1640,624
sc=H/500                                       # 1.248
big=art.resize((round(1500*sc),H),Image.LANCZOS)   # 1872 x 624
big=big.crop((big.width-W,0,big.width,H))      # keep the right side so the torus and spheres stay

# ---- stronger, more visible pattern ----
import numpy as np
src2=open("make_banners.py").read().split("def verified")[0]
src2=src2.replace("step=0.07","step=0.20").replace("(420,1.0),(210,0.45),(110,0.18)","(900,1.0),(450,0.45),(220,0.18)").replace("lw=1.6*S/2","lw=2.6*S/2")
ns={}; exec(src2,ns)
lines=np.asarray(ns["contour_bg"](W,H,5).convert("L"),np.float32)   # synthetic contour lines at 3x size, 0..255
lines=np.asarray(Image.fromarray(lines.astype(np.uint8)).resize((W,H),Image.LANCZOS),np.float32)
lines=np.clip((lines-8)*2.0,0,255)
arr=np.asarray(big.convert("L"),np.float32)
# 1) lift the faint existing lines (dark values only, so spheres and torus keep their look)
obj=(arr>95).astype(np.uint8)*255
obj=cv2.dilate(obj,np.ones((61,61),np.uint8)); obj=cv2.GaussianBlur(obj,(0,0),14).astype(np.float32)/255.0
hp=np.clip(arr-cv2.GaussianBlur(arr,(0,0),7),0,None)   # only the thin lines, not the soft haze
arr=arr+2.8*hp*(1-obj)
# 2) restore patterns where the old text was removed (right side behind the name)
mk=np.zeros((500,1500),np.float32); mk[84:384,684:1430]=1
mk=cv2.GaussianBlur(mk,(0,0),18); mk=cv2.resize(mk,(round(1500*sc),H))[:,-W:]
arr=np.maximum(arr, lines*mk*1.0)
arr=np.clip(arr,0,255).astype(np.uint8)
big=Image.fromarray(arr).convert("RGB")
S=3; hi=big.resize((W*S,H*S),Image.LANCZOS); d=ImageDraw.Draw(hi)
anton=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",int(132*S))
inter=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",int(32*S))
RIGHT=(W-125)*S
def right_spaced(text,f,y,track,fill):
    widths=[d.textlength(c,font=f) for c in text]; x=RIGHT-(sum(widths)+track*S*(len(text)-1))
    for c,wd in zip(text,widths): d.text((x,y),c,font=f,fill=fill); x+=wd+track*S
right_spaced("WWW.ABYANHAMMAD.COM",inter,226*S,5,(232,232,232))
right_spaced("ABYAN HAMMAD",anton,247*S,4,(250,250,250))
nb=d.textbbox((0,0),"ABYAN HAMMAD",font=anton)
x_left=RIGHT-(sum(d.textlength(c,font=anton) for c in "ABYAN HAMMAD")+4*S*11)
d.rectangle([x_left,433*S,x_left+54*S,436*S],fill=(250,250,250))
out=hi.resize((W,H),Image.LANCZOS); out.save("Facebook_Cover_1640x624.png",optimize=True); print(out.size)
