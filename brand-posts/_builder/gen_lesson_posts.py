import sys,os,subprocess,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from photocards import *
import gen_lesson_samples as G
EM=G.EM; h=G.h; p=G.p; cov=G.cov
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J=dict(G.J)
J['G']=('blue',None,[cov("Your AI agent is failing because you gave it 10 jobs.","How to scope an agent in 4 lines"),
 [h("The 4 lines."),p("**1. One job:** say it in one sentence."),p("**2. Inputs:** what it receives each time."),p("**3. A good result:** what a correct answer looks like."),p("**4. Never do:** what it must never touch or promise.")],
 [h("Why it works."),p("A narrow job is easier to test and easier to fix."),p("Add a second job only after the first one works."),p("Comment the one job you would give your agent."),(EM,30,True)]])
J['H']=('lime',None,[cov("Why your AI automation suddenly stops working.","5 things to check, fastest first"),
 [h("The 5 checks."),p("**1. A login or key expired.**"),p("**2. An app changed.** A field or button moved."),p("**3. The input changed.** A new format or an empty field."),p("**4. A limit was hit.** Usage or rate limits."),p("**5. Nobody was alerted.** It failed quietly.")],
 [h("Why it works."),p("Checking what changed is faster than rebuilding."),p("Add an alert so a failure reaches you first."),p("Comment the failure that has hit you most."),(EM,30,True)]])
# post number, key, folder name
PLAN=[(24,'E','Post24_Do_Not_Automate_Until_It_Passes_3_Tests'),(25,'D','Post25_Why_Your_AI_Agent_Keeps_Getting_It_Wrong'),
      (26,'B','Post26_Your_AI_Agent_Will_Make_A_Mistake_Find_It_First'),(27,'F','Post27_Your_AI_Will_Send_A_Wrong_Message_Catch_It_First'),
      (28,'G','Post28_Your_AI_Agent_Has_Too_Many_Jobs'),(29,'H','Post29_Why_Your_AI_Automation_Stops_Working')]
if __name__=="__main__":
    used=set(open(f'{ROOT}/photos/USED.md').read().split())
    pool=[f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used and f not in ('photo_026.jpg','photo_146.jpg','photo_122.jpg','photo_278.jpg')]
    random.shuffle(pool)
    newused=[]
    for n,k,name in PLAN:
        pal,ph,S=J[k]
        if ph is None: ph=pool.pop()
        newused.append(ph)
        d=f'{ROOT}/post{n}'; os.makedirs(d,exist_ok=True)
        pdf=f'{d}/{name}_tmp.pdf'
        build_photo(pdf,name,S,pal,f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm','-png','-r','72',pdf,f'{d}/{name}_Slide'],check=True); os.remove(pdf)
        print(n,k,ph,flush=True)
    with open(f'{ROOT}/photos/USED.md','a') as f:
        for ph in newused: f.write(ph+'\n')
