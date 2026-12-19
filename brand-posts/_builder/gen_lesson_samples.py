import sys,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from photocards import *
EM="For enquiries: connect@abyanhammad.com"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def cov(t,s): return [("**"+t+"**",120,False),(s,38,"i")]
J={
'B':('lime','photo_026.jpg',[cov("Your AI agent will make a mistake. Find it first.","The 4 step test, done in one afternoon"),
 [h("The 4 steps."),p("**1. Collect 20 real questions** your customers have asked before."),p("**2. Add 5 tricky ones,** like a refund demand or a question it should not answer."),p("**3. Run all 25** and mark each answer right or wrong."),p("**4. Fix and repeat** until the wrong answers are gone, then start with a small group.")],
 [h("Why it works."),p("You find the mistakes yourself, before a customer does."),p("Keep a human check on the tricky topics, even after launch."),p("Comment the question your agent must never get wrong."),(EM,30,True)]]),
'D':('violet','photo_146.jpg',[cov("Why your AI agent keeps getting it wrong.","The 4 parts to check, in order"),
 [h("The 4 parts."),p("**1. A goal:** the one job it should get done."),p("**2. Tools:** the apps it can use, like email or a calendar."),p("**3. Memory:** your rules and what it already did."),p("**4. A check:** when it must stop and ask a person.")],
 [h("Why it matters."),p("When an agent goes wrong, the cause is usually one of these 4 parts, so you know where to look."),p("Give it fewer tools than you think it needs."),p("Comment the part you would check first."),(EM,30,True)]]),
'E':('blue','photo_122.jpg',[cov("Do not automate anything until it passes these 3 tests.","Takes 2 minutes to check any task"),
 [h("The 3 tests."),p("**1. Does it repeat?** Weekly or more is a good start."),p("**2. Are the steps the same every time?** If you can write them down, a tool can follow them."),p("**3. Is a mistake cheap to fix?** Start where a slip costs little.")],
 [h("Why it works."),p("Tasks that repeat, have clear steps and carry low risk are the safest to hand over first."),p("Review its first results before adding more."),p("Comment a task that passes all 3 tests."),(EM,30,True)]]),
'F':('violet','photo_278.jpg',[cov("Your AI will send a wrong message one day. Catch it first.","The one approval step that stops it"),
 [h("The approval step."),p("**1. AI drafts.** It writes the reply, report or update."),p("**2. It asks you.** The draft comes to you before it goes out."),p("**3. One tap.** Approve, edit or reject in seconds."),p("**4. Earn trust.** After about 20 drafts you would send unchanged, let it send the low risk ones alone.")],
 [h("Why it works."),p("A person catches wrong or odd drafts before they leave."),p("Keep approval on anything with money, promises or private data."),p("Comment the automation you would keep in approval mode longest."),(EM,30,True)]]),
}
if __name__=="__main__":
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","_preview","v5"); os.makedirs(d,exist_ok=True)
    for k,(pal,ph,S) in J.items():
        out=f'{d}/{k}.pdf'
        build_photo(out,k,S,pal,os.path.join(d,"..","..","photos",ph))
        subprocess.run(['pdftoppm','-png','-r','60',out,f'{d}/{k}'],check=True); os.remove(out)
