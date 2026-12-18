import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import cardlib as C
from cardlib import *
import cv2, numpy as np
from PIL import Image
PHOTO="/mnt/user-data/uploads/b4ba8988-image.jpg"
OUT="../glass_test"
def photo_bg(mode="blue"):
    im=cv2.imread(PHOTO); h,w=im.shape[:2]
    s=max(W/w,H/h); im=cv2.resize(im,(int(w*s)+1,int(h*s)+1),interpolation=cv2.INTER_AREA)
    y0=(im.shape[0]-H)//2; x0=(im.shape[1]-W)//2; im=im[y0:y0+H,x0:x0+W]
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    g=np.clip((g-0.02)*1.0,0,1)**1.3
    # duotone: deep near-black navy shadows to cool blue highlights (B&W base, blue tint), darkened for text
    lo=np.array([6,6,6],np.float32); hi=np.array([185,185,185],np.float32)  # BGR
    out=lo+(hi-lo)*g[...,None]*1.0
    return np.clip(out,0,255).astype(np.uint8)
def lines_layer():
    t=topo((0,0,0),(255,255,255),seed=21)  # PIL RGB; lines are lighter than base
    a=np.asarray(t).astype(np.float32).mean(axis=2)/255
    a=np.clip((a-0.03)*3,0,1)
    return np.clip(a*1.0,0,1)
def glass_card(bg,lines,x,y_top,w,h,R=40):
    """bg BGR uint8 full frame; returns full-frame bg with a frosted dark glass card composited"""
    out=bg.copy().astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    cx0,cy0=x+w/2,y_top+h/2
    qx=np.abs(xx-cx0)-(w/2-R); qy=np.abs(yy-cy0)-(h/2-R)
    sd=np.sqrt(np.maximum(qx,0)**2+np.maximum(qy,0)**2)+np.minimum(np.maximum(qx,qy),0)-R
    inside=(sd<0).astype(np.float32)
    mask=np.clip(0.5-sd,0,1)
    blur=cv2.GaussianBlur(bg,(0,0),28).astype(np.float32)
    glass=blur*0.02+np.array([255,255,255],np.float32)*0.98
    ln=lines[...,None]
        # bevel highlight and coloured edge
    d=np.maximum(-sd,0)
    rim=np.clip(1-np.abs(d-2.0)/1.8,0,1)*0.55
    tl=np.clip(1.1-((xx-x)/w*0.8+(yy-y_top)/h*0.9),0,1)
    edge=np.exp(-d/18.0)*(0.10+0.22*tl)
    sheen=np.clip(1-(((xx-x)/w*0.75+(yy-y_top)/h*1.0)/0.6),0,1)**2*0.10
    glass=glass+255*(rim[...,None]*0.5+sheen[...,None]*0.6)
    m=mask[...,None]
    # soft shadow outside
    sh=cv2.GaussianBlur((1-inside)*0,(0,0),1)
    out=out*(1-m)+np.clip(glass,0,255)*m
    return np.clip(out,0,255).astype(np.uint8)
PAL=PALS['lime']
def tweet_glass(c,first,bgbase,lines,i,n,paras,scale,ch):
    if not first: c.showPage()
    need,blocks,body_h=card_h(paras,scale)
    top=H/2+ch/2+20; bot=top-ch
    img=bgbase.copy()
    # topo lines over the open photo too, softer
    ln=lines[...,None]; img=(img.astype(np.float32)*(1-0.9*ln)+(np.array(PAL['line'][::-1],np.float32)*0.55+255*0.45)*0.9*ln).astype(np.uint8)
    img=glass_card(img,lines,CX,H-top,CW,ch)
    path=f"{OUT}/_bg{i}.png"; cv2.imwrite(path,img)
    c.drawImage(ImageReader(path),0,0,W,H)
    c.drawImage(ImageReader(shine(top,ch,PAL)),CX,bot,CW,ch,mask='auto')
    WHT=HexColor("#0A0A0A"); GRY=HexColor("#3A4249"); ACC=HexColor(PAL["acc"])
    c.setFillColor(WHT); c.setFont("B",42); c.drawString(CX+PAD,top-90,"Abyan Hammad")
    nw=pdfmetrics.stringWidth("Abyan Hammad","B",42); x_badge(c,CX+PAD+nw+14,top-90-4,38)
    c.setFillColor(GRY); c.setFont("R",32)
    li_logo(c,CX+PAD,top-146,28); c.drawString(CX+PAD+42,top-146,"abyanhammad")
    x_logo(c,CX+PAD,top-190,28); threads_logo(c,CX+PAD+36,top-190,28); c.drawString(CX+PAD+76,top-190,"abyanhammad_")
    for k in range(3): c.circle(CX+CW-PAD-60+k*22,top-84,4.5,fill=1,stroke=0)
    free=ch-need; y=top-HEAD_H-30-free*0.40
    for lines_,size,grey in blocks:
        for ln_ in lines_:
            x=CX+PAD; sp=pdfmetrics.stringWidth(" ","R",size)
            for k,(w,hi,sb) in enumerate(ln_):
                if k>0 and sb: x+=sp
                f="B" if hi else ("I" if grey=="i" else "R"); c.setFont(f,size); c.setFillColor(ACC if hi else (GRY if grey else WHT))
                c.drawString(x,y-size*0.9,w); x+=pdfmetrics.stringWidth(w,f,size)
            y-=size*1.32
        y-=34*scale
    c.setStrokeColor(Color(0,0,0,alpha=0.18)); c.setLineWidth(2); c.line(CX+PAD,bot+FOOT_H,CX+CW-PAD,bot+FOOT_H)
    C.SUB=GRY; icons(c,bot+FOOT_H/2,i,n)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("R",28); c.drawRightString(W-70,60,f"{i}/{n}")
def build_glass(out,title,slides,pal="lime"):
    global PAL; PAL=PALS[pal]
    bg=photo_bg(); lines=lines_layer()
    c=canvas.Canvas(out,pagesize=(W,H)); c.setTitle(title); n=len(slides)
    scale=1.0
    while scale>0.84 and max(card_h(sl,scale)[0] for sl in slides)>TARGET_CH: scale=round(scale-0.02,2)
    ch=max(TARGET_CH,max(card_h(sl,scale)[0] for sl in slides))
    for i,paras in enumerate(slides,1): tweet_glass(c,i==1,bg,lines,i,n,paras,scale,ch)
    c.showPage(); c.save()
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def ref(t): return (t,32,"i")
EM="For enquiries: connect@abyanhammad.com"
S=[[h("Workers welcomed an AI agent for 46.1% of tasks."),p("Stanford University researchers asked 1,500 workers about 844 tasks across 104 occupations."),ref("Shao and others, Stanford University, 2025")],
 [h("Sort tasks by two questions."),p("**Wanted and doable?** Green light. Start."),p("**Doable, not wanted?** Red light. Ask why."),p("**Wanted, not ready?** Test again later."),p("**I would start with a green light task** because the team already wants it gone, and I would want to test the agent on past examples first.")],
 [h("Ask your team first."),p("List 10 repeat tasks. Ask who would gladly hand each one over, then check whether an agent can do it well."),p("These were views gathered in 2025, not measured results."),p("Comment the task your team would hand over."),(EM,32,True)]]
if __name__=="__main__":
    for pal in ("violet","blue","lime"):
        f=f"{OUT}/Glass_Test_{pal}.pdf"; build_glass(f,"Glass test",S,pal)
        os.system(f"pdftoppm -png -r 50 {f} {OUT}/g_{pal}")
