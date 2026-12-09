import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
src=cv2.imread("orig_grey_banner.png")
mask=np.zeros(src.shape[:2],np.uint8)
mask[88:380,688:1425]=255                      # all the text: handle, website, name, underline, tagline
clean=cv2.inpaint(src,mask,9,cv2.INPAINT_TELEA)
# smooth the filled area a little so it blends with the faint lines
blur=cv2.GaussianBlur(clean,(0,0),6); m=cv2.GaussianBlur(mask,(0,0),12)[...,None]/255.0
clean=(clean*(1-m*0.6)+blur*(m*0.6)).astype(np.uint8)
art=Image.fromarray(cv2.cvtColor(clean,cv2.COLOR_BGR2RGB))
W,H=1640,624
sc=H/500                                       # 1.248
big=art.resize((round(1500*sc),H),Image.LANCZOS)   # 1872 x 624
big=big.crop((big.width-W,0,big.width,H))      # keep the right side so the torus and spheres stay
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
