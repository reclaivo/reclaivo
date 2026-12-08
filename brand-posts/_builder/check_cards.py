"""FRAME CHECK. Run on every carousel PDF before saving, uploading or posting.
usage: python3 check_cards.py file1.pdf [file2.pdf ...]
Fails (exit 1) if any page has the white card touching or leaving the frame edge."""
import sys,subprocess,tempfile,glob,os
from PIL import Image
bad=0
for pdf in sys.argv[1:]:
    d=tempfile.mkdtemp()
    subprocess.run(["pdftoppm","-png","-r","72",pdf,d+"/p"],check=True)
    for f in sorted(glob.glob(d+"/p*.png")):
        im=Image.open(f).convert("RGB"); w,h=im.size
        def white(x,y): return im.getpixel((x,y))>=(250,250,250)
        # card is pure white; background is pastel. Probe edges.
        top=any(white(x,y) for x in range(300,800,50) for y in (0,5,20,35))
        bottom=any(white(x,y) for x in range(300,800,50) for y in (h-1,h-6,h-20,h-35))
        # also find card vertical extent at x=540
        col=[y for y in range(h) if white(540,y)]
        ext=(min(col),max(col)) if col else None
        tight = ext is None or ext[0]<60 or ext[1]>1260
        status="OK" if not(top or bottom or tight) else "OUT OF FRAME OR TOO TIGHT (card must sit within y 60..1260)"
        if status!="OK": bad+=1
        print(f"{os.path.basename(pdf)} {os.path.basename(f)} card y-extent {ext} of {h} -> {status}")
sys.exit(1 if bad else 0)
