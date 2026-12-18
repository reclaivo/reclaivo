import sys,os,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from photocards import *
import photocards as PC
EM="For enquiries: connect@abyanhammad.com"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def h1(t): return ("**"+t+"**",50,False)
def p1(t): return (t,44,False)
def ref(t): return (t,32,"i")
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JOBS={
19:("post19","Post19_Support_Bot_Invented_A_Rule_Answer_From_Policies","Keep your support bot to your written rules","violet",
 [[h1("Make your support bot answer only from your written rules."),p1("In April 2025 a support bot at the software firm Cursor told customers of a one device limit. No such rule existed."),ref("The Register and WinBuzzer, April 2025")],
  [h("Give the bot a rule book."),p("**1. One policy page.** Its only source."),p("**2. Quote the line.** Show where it says so."),p("**3. No line, no rule.** It says none is written."),p("**I would make the bot quote my policy page** because a guess can sound official, and I would want an alert for every question the page misses.")],
  [h("One case, not a trend."),p("This was one widely reported case, so it does not show how often it happens. A good set up says nothing is written when the page has no answer."),p("Comment the rule your bot must get right."),(EM,32,True)]]),
20:("post20","Post20_Workers_Want_AI_Agents_On_46_1_Percent_Of_Tasks","Which tasks to give an AI agent first","blue",
 [[h1("Workers welcomed an AI agent for 46.1% of tasks."),p1("Stanford University researchers asked 1,500 workers about 844 tasks across 104 occupations."),ref("Shao and others, Stanford University, 2025")],
  [h("Sort tasks by two questions."),p("**Wanted and doable?** Green light. Start."),p("**Doable, not wanted?** Red light. Ask why."),p("**Wanted, not ready?** Test again later."),p("**I would start with a green light task** because the team already wants it gone, and I would want to test the agent on past examples first.")],
  [h("Opinions, not results."),p("These were views gathered in 2025, not measured savings. A task that is both wanted and doable is the safest place to begin."),p("Comment the task your team would hand over."),(EM,32,True)]]),
21:("post21","Post21_Top_10_Companies_Hold_41_Percent_Of_The_S_and_P_500","Where AI investment is heading","lime",
 [[h1("10 companies now hold 41% of the S&P 500."),p1("Most are big tech names tied to AI. Nvidia alone is about 8% of the whole index."),ref("The Kobeissi Letter, May 2026")],
  [h("What that tells a small business."),p("**Investors are betting on AI.** About 41 cents of every dollar in the index goes into these 10 firms."),p("**The tools reach you next.** Booking, invoicing and follow ups are jobs an AI agent can already take on."),p("**I would not wait for the market to settle** because one small task can be tested at low cost, and I would want to review its work first.")],
  [h("A snapshot, not proof."),p("Market size does not prove a tool will suit your business. A small test on one repeat job costs little."),p("Comment the task you would hand over."),(EM,32,True)]]),
22:("post22","Post22_Most_Callers_Do_Not_Leave_A_Voicemail","Missed calls need a safety net","violet",
 [[h1("Most callers will not leave a voicemail."),p1("A 2025 US survey found 58% of consumers did not leave one. A 2026 UK YouGov poll found only 6% would leave one rather than wait."),ref("CallRail, 2025, and YouGov for Answer4u, 2026")],
  [h("Give missed calls a safety net."),p("**1. Reply fast.** An instant text says you got the call."),p("**2. Ask one question.** What do they need, and when?"),p("**3. Book or flag it.** Add it to the diary or send it to you."),p("**I would text back every missed call** because most callers leave nothing, and I would read the first replies myself to check the wording.")],
  [h("Surveys, not sales."),p("These surveys show what people say they do, in 2 countries and 2 different years, so your own callers may differ."),p("Comment how you handle missed calls."),(EM,32,True)]]),
23:("post23","Post23_Admin_Takes_7_To_11_Hours_A_Week","Where small business hours go","blue",
 [[h1("Small business owners say admin takes 7 to 11 hours a week."),p1("UK owners estimated 11 hours of admin and finance tasks in one survey, and 7.3 hours in another."),ref("American Express and Small Business Saturday UK, 2026; NerdWallet UK, 2025")],
  [h("Where the hours go."),p("**11 hours a week** is about 572 hours a year."),p("**7.3 hours a week** is about 380 hours a year."),p("**I would automate one admin task first** because the hours come back every week, and I would pick a task with clear steps.")],
  [h("Estimates, not measured."),p("Owners estimated these hours, and the 2 surveys count admin differently, so the figures are a range."),p("Comment the admin job you would hand over first."),(EM,32,True)]]),
}
if __name__=="__main__":
    ph=dict(a.split("=") for a in sys.argv[1:])
    for n,(d,name,title,pal,S) in JOBS.items():
        if str(n) not in ph: continue
        os.makedirs(f"{ROOT}/{d}",exist_ok=True)
        for f in os.listdir(f"{ROOT}/{d}"):
            if f.startswith(name): os.remove(f"{ROOT}/{d}/{f}")
        pdf=f"{ROOT}/{d}/{name}_Carousel.pdf"
        build_photo(pdf,title,S,pal,f"{ROOT}/photos/{ph[str(n)]}")
        subprocess.run(['pdftoppm','-png','-r','72',pdf,f"{ROOT}/{d}/{name}_Slide"],check=True)
