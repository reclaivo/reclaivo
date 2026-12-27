"""AI agents content, 1 to 14 Jan 2027 (Abyan approved the 3 styles and the order on 27 Dec 2026).
Order Twitter card, text, quote, text, iMessage, text, repeat. Facts are checked against two or more sources, see FACTS in brand-posts/AI_FACTS.md."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import styles as ST
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # brand-posts
OUT=os.path.join(ROOT,"new")

POSTS=[
 dict(id="post44-thu01",due="2027-01-01",kind="card",pal="violet",file="N01_Gartner_40_Percent",tag="N01-GARTNER40",
  card=[("Gartner predicts over **40% of agentic AI projects** will be cancelled by the end of 2027.",64,False)],
  alt="Card reading Gartner predicts over 40% of agentic AI projects will be cancelled by the end of 2027.",
  text="""Gartner predicted in June 2025 that over 40% of agentic AI projects will be cancelled by the end of 2027.

The reasons it gave were rising costs, unclear business value and weak risk controls. Cost, value and risk are business questions as much as technical ones.

I would be happy to see teams try ambitious agents, because that is how a field learns. However, I would prefer a first agent with one job, one owner and one number to improve, because a project with a clear return is easier to defend when budgets are reviewed.

Lesson learned, an agent project may last longer when its value can be measured in the first month.

Which of the three reasons would worry you most in your own team?"""),
 dict(id="text01-sat02",due="2027-01-02",kind="text",file="N02_Agent_Washing",tag="N02-AGENTWASH",
  text="""Gartner estimates that only about 130 of the thousands of agentic AI vendors are real.

It calls the rest agent washing, which means rebranding chatbots, assistants and older automation tools as agents without real agentic features.

I would be happy to try any tool that saves time, because the label matters less than the result. However, I would prefer to ask three questions before paying for an agent, because the answers may show what it really does.

Can it take an action in another tool, or does it only write text? Can it plan more than one step on its own? Can I see what it did afterwards?

Lesson learned, three questions before buying may save a lot of disappointment later.

Which question would you add to the list?"""),
 dict(id="post45-fri02",due="2027-01-03",kind="quote",file="N03_Clear_Job_Clear_Return",tag="N03-CLEARJOB",
  quote="An AI agent may do best with **a clear job** and a clear return.",
  alt="An AI agent may do best with a clear job and a clear return.",
  text="""Klarna said in 2024 that its AI assistant was doing the work of 700 customer service agents.

In May 2025 its CEO told Bloomberg that cost had been too predominant a factor and that quality had suffered. Klarna began hiring people for support again and called it a dual approach, not a step back from automation.

I would be happy to see an agent judged on money saved, because that is simple to track. However, I would prefer a clear return that also includes quality, such as repeat contacts or customer ratings, because savings alone may hide a weaker experience.

Lesson learned, a clear job and a clear return can include quality as well as cost.

Which quality number would you add to your agent project?"""),
 dict(id="ai04-mon04",due="2027-01-04",kind="text",file="N04_MCP_Open_Standard",tag="N04-MCPSTANDARD",
  text="""Rivals rarely share a standard, yet in December 2025 Anthropic, OpenAI and Block founded the Agentic AI Foundation under the Linux Foundation, with support from Google, Microsoft and AWS.

Its first projects were MCP, a standard way to connect AI models to tools and data, goose from Block and AGENTS.md from OpenAI.

I would be happy to pick the tool with the best features today, because results matter. However, I would prefer one that supports open standards such as MCP, because it may be easier to switch later.

Lesson learned, asking how a tool connects to other tools may matter as much as asking what it can do.

Which tool in your stack would be hardest to replace?"""),
 dict(id="ai05-tue05",due="2027-01-05",kind="imessage",file="N05_Carnegie_Mellon_Test",tag="N05-CMUTEST",
  msgs=[("r","Did you see the Carnegie Mellon test where AI agents ran a fake company?"),("s","No, how did they do?"),
        ("r","The best one fully finished 24% of its tasks."),("s","That sounds low."),
        ("r","That was 2025, so a small test on your own work may tell you more.")],
  alt="Message thread about a Carnegie Mellon test where the best AI agent fully finished 24% of its office tasks.",
  text="""In 2025, Carnegie Mellon researchers built a simulated software company staffed only by AI agents. The best agent fully completed 24% of the office tasks it was given.

One of the researchers later said a newer version reached 34%. Models improve quickly, so I would read these numbers as a snapshot, not a verdict.

I would be happy to let an agent take over a task it passed in a public test, because that is useful evidence. However, I would prefer to run a small test on my own work first, because my tasks may differ from a benchmark.

Lesson learned, a one week test on real tasks may teach me more than a launch demo.

What task would you test first?"""),
 dict(id="ai06-wed06",due="2027-01-06",kind="text",file="N06_Hype_Cycle_Governance",tag="N06-HYPECYCLE",
  text="""Gartner placed agentic AI at the Peak of Inflated Expectations in its 2026 Hype Cycle.

What caught my eye is what appeared next to it. Gartner added entries for agentic AI governance, agentic AI security and FinOps for agentic AI, which means managing what agents cost.

I would be happy to see fast progress on what agents can do, because that is where the excitement comes from. However, I would prefer to plan governance, security and cost at the same time, because they tend to be harder to add after launch.

Lesson learned, three small questions, who approves, what is protected and what does it cost, may belong in the first plan.

Which of the three would your team find hardest to answer?"""),
 dict(id="ai07-thu07",due="2027-01-07",kind="card",pal="blue",file="N07_Air_Canada_Chatbot",tag="N07-AIRCANADA",
  card=[("A tribunal ruled that Air Canada was responsible for **what its chatbot told a customer**.",64,False)],
  alt="Card reading A tribunal ruled that Air Canada was responsible for what its chatbot told a customer.",
  text="""In February 2024 a Canadian tribunal ruled that Air Canada was responsible for wrong information its website chatbot gave a customer about bereavement fares. The airline was ordered to pay CA$812.02 in total.

Air Canada had argued that the chatbot was a separate legal entity. The tribunal did not accept that.

I would be happy to let a chatbot answer routine questions, because it can give customers fast replies. However, I would prefer that policy answers link to the exact source page and that unclear cases go to a person, because a company may be held responsible for what its bot says.

Lesson learned, an agent answer may carry the same weight as an answer from a member of staff.

Would you let your bot answer policy questions today?"""),
 dict(id="ai08-fri08",due="2027-01-08",kind="text",file="N08_Gartner_15_Percent",tag="N08-GARTNER15",
  text="""Gartner predicts that by 2028 at least 15% of day to day work decisions will be made autonomously by agentic AI, up from 0% in 2024. It also expects 33% of enterprise software applications to include agentic AI by 2028, up from less than 1% in 2024.

Notice that the first number is 15%, not 100%. If that forecast is right, many decisions may still involve a person.

I would be happy to see agents take more routine decisions, because that frees time. However, I would prefer to decide early which decisions stay with a person, because a clear handover rule may be easier to design before launch than after a mistake.

Lesson learned, planning the human part of an AI workflow may be as useful as planning the AI part.

Which decision would you want to review yourself first?"""),
 dict(id="ai09-sat09",due="2027-01-09",kind="quote",file="N09_One_Owner",tag="N09-ONEOWNER",
  quote="An AI agent may work best when **one person owns the result**.",
  alt="An AI agent may work best when one person owns the result.",
  text="""Imagine an agent that drafts replies to supplier emails. It saves time in week one, then a wrong delivery date goes out and no one is sure who should have caught it.

That is a made up example, but Gartner gave a similar reason for expecting over 40% of agentic AI projects to be cancelled by the end of 2027, which was inadequate risk controls.

I would be happy to share an agent across a team, because many people can benefit from it. However, I would prefer to name one owner who reads a sample of its work each week, because a named person may spot drift before customers do.

Lesson learned, an agent with an owner can be improved, while an agent without one may simply keep running.

Who would own your first agent?"""),
 dict(id="ai10-sun10",due="2027-01-10",kind="text",file="N10_Agent_Job_Card",tag="N10-JOBCARD",
  text="""A first AI agent may need less than a page of instructions. I think of it as a job card with five lines.

Job, one sentence on what it does.
Inputs, which files or messages it may read.
Tools, which actions it may take.
Owner, the person who reads a sample of its work each week.
Stop rule, when it hands over to a person.

I would be happy to start with a loose brief, because it is quick to write. However, I would prefer to fill in all five lines first, because gaps tend to show up on the card before they show up in production.

Lesson learned, a five line card may catch problems that a demo hides.

Which line would be hardest to write for your own agent?"""),
 dict(id="ai11-mon11",due="2027-01-11",kind="imessage",file="N11_Same_Day_Launches",tag="N11-SAMEDAY",
  msgs=[("r","OpenAI, Microsoft and Google all launched agent platforms on the same day in April."),("s","So which one should I pick?"),
        ("r","Maybe start with the job and where your data lives, then compare."),("s","That sounds more useful than a feature list.")],
  alt="Message thread about OpenAI, Microsoft and Google launching agent platforms on the same day in April 2026.",
  text="""On 22 April 2026 OpenAI launched workspace agents in ChatGPT, Microsoft added hosted agents to its Foundry Agent Service and Google launched its Gemini Enterprise Agent Platform. InfoWorld described it as a race to reach critical mass.

When the largest vendors offer similar agents at the same time, the differences between them may shrink, and fit may matter more than features.

I would be happy to choose the platform my team already uses, because setup is easier. However, I would prefer to check where the data lives and how work can be exported, because that may decide how easy it is to change later.

Lesson learned, choosing by job and data may age better than choosing by launch week.

What would decide your choice?"""),
 dict(id="ai12-tue12",due="2027-01-12",kind="text",file="N12_AI_Label_Trust",tag="N12-AILABEL",
  text="""A Gartner survey of 335 US consumers, run in October and November 2025, found that 78% say explicit labelling of AI generated content is very important or the most important factor in keeping their trust.

Gartner also predicts that by 2028, 60% of brands will use agentic AI for streamlined one to one interactions with customers.

I would be happy to see brands use agents widely, because customers may enjoy quicker help. However, I would prefer a plain label such as AI assistant at the start of a chat, because trust may be easier to keep than to win back.

Lesson learned, telling people when AI is involved takes one line and may protect a lot of trust.

Would a label change how you feel about a chat with a brand?"""),
 dict(id="ai13-wed13",due="2027-01-13",kind="card",pal="lime",file="N13_Cursor_Support_Bot",tag="N13-CURSORBOT",
  card=[("An AI support bot told Cursor customers about **a login policy that did not exist**.",64,False)],
  alt="Card reading An AI support bot told Cursor customers about a login policy that did not exist.",
  text="""In April 2025 users of the coding tool Cursor were logged out when switching devices. An email from support, signed Sam, said this was expected under a new policy.

There was no such policy and no person behind the reply. Cursor co founder Michael Truell wrote on Reddit that it was an incorrect response from a front line AI support bot, and users reported cancelling subscriptions.

I would be happy to use AI for first line support, because it can reply at any hour. However, I would prefer a clear AI label and an easy route to a person for account and policy questions, because a confident wrong answer may cost more trust than a slower right one.

Lesson learned, a human route for policy questions may be worth keeping even when the bot is good.

Would you trust a support bot with a policy question?"""),
 dict(id="ai14-thu14",due="2027-01-14",kind="text",file="N14_Four_Numbers",tag="N14-FOURNUMBERS",
  text="""Gartner gave three reasons for expecting many agent projects to be cancelled, rising costs, unclear value and weak risk controls. I would turn those into four numbers to track in the first 30 days.

Tasks finished without help, as a share of all tasks.
Corrections a person had to make.
Minutes saved per task, after checking time.
Cost per finished task.

I would be happy to judge an agent by how impressive it feels, because a good demo is exciting. However, I would prefer a simple weekly table with these four numbers, because trends may be clearer than impressions when a budget decision comes.

Lesson learned, four numbers after 30 days may answer the question that a demo cannot.

Which of the four would you track first?"""),
]

BAD=[":",";","\u2014","\u2013","-","'","\u2019","#","Next up","fictional","always","never"," must "]
def lint(p):
    bad=[]
    for fld in ("text","alt","quote"):
        v=p.get(fld) or ""
        for b in BAD:
            if b in v: bad.append((fld,b))
    for who,t in p.get("msgs",[]):
        for b in BAD:
            if b in t: bad.append(("msg",b))
    for t,_,_ in p.get("card",[]):
        for b in BAD:
            if b in t: bad.append(("card",b))
    return bad

if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); problems=0
    for p in POSTS:
        b=lint(p)
        if b: print("LINT",p["id"],b); problems+=1
        png=os.path.join(OUT,p["file"]+".png")
        if p["kind"]=="card": ST.twitter_card(png,p["card"],p["pal"])
        elif p["kind"]=="quote": ST.quote_image(png,p["quote"])
        elif p["kind"]=="imessage": ST.imessage_image(png,p["msgs"])
        open(os.path.join(OUT,p["file"]+"_caption.txt"),"w").write(p["text"]+"\n")
        print(p["id"],p["due"],p["kind"],len(p["text"]))
    print("lint problems",problems)
