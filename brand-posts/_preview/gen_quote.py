import sys,subprocess
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from reportlab.pdfgen import canvas as _cv
_orig=_cv.Canvas.drawRightString
def _skip(self,x,y,t,*a,**k):
    if '/' in str(t) and len(str(t))<=5: return   # hide page counter on single quote cards
    return _orig(self,x,y,t,*a,**k)
_cv.Canvas.drawRightString=_skip
import cardlib
cardlib.PALS["mono"]=dict(base=(238,238,238),line=(150,150,150),acc="#0A0A0A",pg="#555555")
from cardlib import build
S=[[(" ",56,False),("**Automate the job you repeat,** not the job that needs judgement.",76,True)]]
out='/home/claude/reclaivo/brand-posts/_preview/Quote_Preview_V6_Mono.pdf'
build(out,"Quote preview v2",S,"mono")
subprocess.run(['pdftoppm','-png','-r','72','-singlefile',out,out[:-4]],check=True)
