"""Rebuild the C2 posts (Days 2, 3, 7, 12, 17) with table and marked up slides (Abyan 21 Dec 2026).
Run: python3 gen_tables.py  -> rebuilds every carousel post (37 to 48; 38, 39, 41, 44, 47 with tables), cards fully opaque + PDFs and prints alt text lists."""
import sys,os,subprocess,json,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tablecards as T
import gen_playbook_week as W1, gen_playbook_week2 as W2
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS={p['n']:p for p in W1.POSTS+W2.POSTS}
h,p,END,EM=W1.h,W1.p,W2.END,W1.EM
def S(post,idx): return POSTS[post]['slides'][idx]
TAB={
38:[S(38,0),
 {"title":"The input.","cols":[70,490,276],"head":["Ad","The line in the extract","Closing date"],
  "rows":[["A",("mark","Closes 12 May.","12 May"),("ok","12 May")],
          ["B",("mark","Interviews start 8 May.","8 May"),("flag","Not stated")],
          ["C",("mark","Closes 10 May.","10 May"),("ok","10 May")]],
  "note":"Fictional extracts. An interview date is not a deadline."},
 S(38,2),S(38,3),S(38,4),S(38,5)],
39:[S(39,0),S(39,1),
 {"title":"The criteria.","cols":[300,268,268],"head":["Question","A: Instant","B: Check again"],
  "rows":[["Does the customer hear the truth?",("no","No, a wrong yes"),("ok","Yes")],
          ["Is anyone double booked?",("no","Yes, one chair twice"),("ok","No")],
          ["What does the second customer hear?",("flag","Yes, then no"),("ok","No, or a waiting list")]],
  "note":"Fictional barber, one slot left at 4 pm. B is a few seconds slower."},
 S(39,5)],
41:[S(41,0),S(41,1),
 {"title":"Before and after.","cols":[250,293,293],"head":["Handover","Before","After"],
  "rows":[["Order number",("no","Asked for twice"),("ok","Carried across")],
          ["Reason for contact",("no","Lost"),("ok","Carried across")],
          ["Agent first line",("no","Your order number?"),("ok","I can see order 48213.")]],
  "note":"Fictional returns chat. The number never travelled with the request."},
 S(41,4),S(41,5)],
44:[S(44,0),
 {"title":"What is missing.","cols":[330,150,196,160],"head":["Message","Who","Next step","When"],
  "rows":[["Your request is being processed.",("no",""),("no",""),("no","")],
          ["Refund pending.",("no",""),("no",""),("no","")],
          ["We are looking into it.",("no",""),("no",""),("no","")]],
  "note":"Fictional messages. None says who has it, what happens next or when."},
 {"title":"Rewritten.","cols":[70,766],"head":["No.","The rewrite"],
  "rows":[["1",("mark","Your refund was approved on 3 June. Your bank usually shows it within 5 working days.","within 5 working days")],
          ["2",("mark","We need a photo of the damaged item. Reply by Friday and we will refund it the same day.","Reply by Friday")],
          ["3",("mark","A colleague named Sam is checking with the courier. You will hear from us by 5 pm tomorrow.","by 5 pm tomorrow")]],
  "note":"Each one now names an owner, a next step and a time."},
 S(44,6)],
47:[S(47,0),S(47,1),
 {"title":"The flow.","cols":[170,370,296],"head":["Step","What happens","The check"],
  "rows":[["1. Offer",("text","Message the first person on the list only."),("ok","Nobody is double booked")],
          ["2. Confirm",("text","Hold the slot for a short, fixed time."),("ok","The slot is not lost")],
          ["3. Move on",("text","No reply in time? Offer it to the next person and tell the first it has gone."),("ok","Everyone hears the truth")]],
  "note":"Fictional barber. A 4 pm customer cancels at 2 pm, three people are waiting."},
 S(47,5)],
}
TAB[42]=[S(42,0),S(42,1),
 {"title":"The delay check.","cols":[300,268,268],"head":["Case","Time to spare","Verdict"],
  "rows":[["As written",("text","100 minutes"),("ok","Looks safe")],
          ["With the 35 minute transfer",("text","65 minutes"),("flag","Tighter")],
          ["Flight 60 minutes late",("text","5 minutes"),("flag","Barely")],
          ["Flight 90 minutes late",("text","None"),("no","Train gone")]],
  "note":"Fictional trip. Lands at 21:00, last train at 22:40."},
 S(42,5)]
TAB[45]=[S(45,0),S(45,1),
 {"title":"The criteria.","cols":[300,268,268],"head":["Question","A: Refusal","B: Handover"],
  "rows":[["Is the customer treated fairly?",("no","No, stuck"),("ok","Yes")],
          ["Is the shop protected?",("ok","Yes"),("ok","Yes, a person decides")],
          ["Is the next step clear?",("no","No"),("ok","Yes, by tomorrow")]],
  "note":"Fictional shop. A gift, no receipt. Policy says no receipt, no refund."},
 S(45,5),S(45,6)]
TAB[48]=[S(48,0),S(48,1),
 {"title":"The scores.","cols":[190,216,216,214],"head":["Test","Manual","Chatbot","Agent"],
  "rows":[["Is it fast?",("no","Slow"),("ok","Fast"),("ok","Fast")],
          ["Is it correct?",("ok","Yes"),("flag","Cannot change it"),("flag","If caught")],
          ["Easy to check?",("ok","Yes"),("ok","Yes"),("no","Only if you look")]],
  "note":"Thought experiment. A customer asks to change a booking date."},
 S(48,6),S(48,7)]

PHOTO={37:'photo_356.jpg',38:'photo_127.jpg',39:'photo_097.jpg',40:'photo_076.jpg',41:'photo_113.jpg',42:'photo_273.jpg',43:'photo_062.jpg',44:'photo_040.jpg',45:'photo_263.jpg',46:'photo_285.jpg',47:'photo_203.jpg',48:'photo_012.jpg'}
if __name__=="__main__":
    used=set(open(f'{ROOT}/photos/USED.md').read().split())
    pool=[f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used]
    random.shuffle(pool); new=[]
    ALL={n:TAB.get(n,POSTS[n]['slides']) for n in sorted(POSTS) if n in PHOTO}
    for n,slides in ALL.items():
        P=POSTS[n]; ph=PHOTO.get(n)
        if not ph: ph=pool.pop(); new.append(ph)
        d=f"{ROOT}/post{n}"
        for f in os.listdir(d):
            if f.endswith('.png'): os.remove(f'{d}/{f}')
        tmp=f"{d}/{P['name']}_tmp.pdf"
        T.build_mixed(tmp,P['name'],slides,P['pal'],f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm','-png','-r','72',tmp,f"{d}/{P['name']}_Slide"],check=True); os.remove(tmp)
        pngs=sorted(f for f in os.listdir(d) if f.endswith('.png'))
        ims=[Image.open(f'{d}/{f}').convert('RGB') for f in pngs]
        ims[0].save(f"{ROOT}/pdf/{P['pdf']}.pdf",save_all=True,append_images=ims[1:],resolution=72)
        print(n,ph,len(pngs),ims[0].size,flush=True)
    with open(f'{ROOT}/photos/USED.md','a') as f:
        for ph in new: f.write(ph+'\n')
