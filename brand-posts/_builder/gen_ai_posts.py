"""AI agents content, 1 to 14 Jan 2027 (Abyan approved the 3 styles and the order on 27 Dec 2026).
Order Twitter card, text, quote, text, iMessage, text, repeat. Facts are checked against two or more sources, see FACTS in brand-posts/AI_FACTS.md."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import styles as ST
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # brand-posts
OUT=os.path.join(ROOT,"new")

POSTS=[
 dict(id="post44-thu01",due="2026-12-28",kind="card",pal="violet",file="N01_Gartner_40_Percent",tag="N01-GARTNER40",
  card=[("Gartner predicts over **40% of agentic AI projects** will be cancelled by the end of 2027.",64,False)],
  alt="Card reading Gartner predicts over 40% of agentic AI projects will be cancelled by the end of 2027.",
  text="""Gartner predicted in June 2025 that over 40% of agentic AI projects will be cancelled by the end of 2027.

The reasons it gave were rising costs, unclear business value and weak risk controls. Cost, value and risk are business questions as much as technical ones.

I would be happy to see teams try ambitious agents, because that is how a field learns. However, I would prefer a first agent with one job, one owner and one number to improve, because a project with a clear return is easier to defend when budgets are reviewed.

Lesson learned, an agent project may last longer when its value can be measured in the first month.

Which of the three reasons would worry you most in your own team?"""),
 dict(id="text01-sat02",due="2026-12-29",kind="text",file="N02_Cloudflare_Calls",tag="N02-CLOUDFLARE",
  text="""Cloudflare said on 22 December that calls to its incident response unit have risen 3,000% since 1 December, and it links the jump to hackers using autonomous AI tools.

Cloudflare did not publish the number of calls, so this is a rise in demand for help and not a count of attacks across the industry. It also described attackers going after staging sites and APIs, which may be protected less carefully than a main website.

I would be happy to let an AI agent build and test quickly in a staging site, because speed helps a team learn. However, I would prefer to give test systems the same access controls as live ones, because attackers using AI tools may find the weaker door faster than a person would.

Lesson learned, a short list of every test site and API a team owns may be a useful first security step.

If you run a website or build with AI agents, which test system would you check first?"""),
 dict(id="post45-fri02",due="2026-12-30",kind="quote",file="N03_Clear_Job_Clear_Return",tag="N03-CLEARJOB",
  quote="An AI agent may do best with **a clear job** and a clear return.",
  alt="An AI agent may do best with a clear job and a clear return.",
  text="""Klarna said in 2024 that its AI assistant was doing the work of 700 customer service agents.

In May 2025 its CEO told Bloomberg that cost had been too predominant a factor and that quality had suffered. Klarna began hiring people for support again and called it a dual approach, not a step back from automation.

I would be happy to see an agent judged on money saved, because that is simple to track. However, I would prefer a clear return that also includes quality, such as repeat contacts or customer ratings, because savings alone may hide a weaker experience.

Lesson learned, a clear job and a clear return can include quality as well as cost.

Which quality number would you add to your agent project?"""),
 dict(id="ai04-mon04",due="2026-12-31",kind="text",file="N04_MCP_Open_Standard",tag="N04-MCPSTANDARD",
  text="""Rivals rarely share a standard, yet in December 2025 Anthropic, OpenAI and Block founded the Agentic AI Foundation under the Linux Foundation, with support from Google, Microsoft and AWS.

Its first projects were MCP, a standard way to connect AI models to tools and data, goose from Block and AGENTS.md from OpenAI.

I would be happy to pick the tool with the best features today, because results matter. However, I would prefer one that supports open standards such as MCP, because it may be easier to switch later.

Lesson learned, asking how a tool connects to other tools may matter as much as asking what it can do.

Which tool in your stack would be hardest to replace?"""),
 dict(id="ai05-tue05",due="2027-01-01",kind="imessage",file="N05_Carnegie_Mellon_Test",tag="N05-CMUTEST",
  msgs=[("r","Did you see the Carnegie Mellon test where AI agents ran a fake company?"),("s","No, how did they do?"),
        ("r","The best one fully finished 24% of its tasks."),("s","That sounds low."),
        ("r","That was 2025, so a small test on your own work may tell you more.")],
  alt="Message thread about a Carnegie Mellon test where the best AI agent fully finished 24% of its office tasks.",
  text="""In 2025, Carnegie Mellon researchers built a simulated software company staffed only by AI agents. The best agent fully completed 24% of the office tasks it was given.

One of the researchers later said a newer version reached 34%. Models improve quickly, so I would read these numbers as a snapshot, not a verdict.

I would be happy to let an agent take over a task it passed in a public test, because that is useful evidence. However, I would prefer to run a small test on my own work first, because my tasks may differ from a benchmark.

Lesson learned, a one week test on real tasks may teach me more than a launch demo.

What task would you test first?"""),
 dict(id="ai06-wed06",due="2027-01-02",kind="text",file="N06_Santander_Automation",tag="N06-SANTANDER",
  text="""Santander proposed on 1 December that 2,308 people at its Spanish technology unit could be made redundant, and the union UGT said the bank cited automation and cost reduction. On 15 December the bank revised the figure to 1,952.

Santander also says it has more than 280 process automation agents in production and a target of over 1 billion euros of business value from AI between 2026 and 2028.

The union said AI should not be presented as the only reason for the cuts, and I would read the story as a sign that automation is now a workforce question as well as a technology question.

I would be happy to see banks use agents to speed up routine processes, because customers may get faster service. However, I would prefer a plan that says early which roles will change and what training or moves are offered, because people tend to support change they can prepare for.

Lesson learned, an automation plan may work better when it covers people as well as processes.

How would your team explain an automation plan to the people it affects?"""),
 dict(id="ai07-thu07",due="2027-01-03",kind="card",pal="blue",file="N07_Air_Canada_Chatbot",tag="N07-AIRCANADA",
  card=[("A tribunal ruled that Air Canada was responsible for **what its chatbot told a customer**.",64,False)],
  alt="Card reading A tribunal ruled that Air Canada was responsible for what its chatbot told a customer.",
  text="""In February 2024 a Canadian tribunal ruled that Air Canada was responsible for wrong information its website chatbot gave a customer about bereavement fares. The airline was ordered to pay CA$812.02 in total.

Air Canada had argued that the chatbot was a separate legal entity. The tribunal did not accept that.

I would be happy to let a chatbot answer routine questions, because it can give customers fast replies. However, I would prefer that policy answers link to the exact source page and that unclear cases go to a person, because a company may be held responsible for what its bot says.

Lesson learned, an agent answer may carry the same weight as an answer from a member of staff.

Would you let your bot answer policy questions today?"""),
 dict(id="ai08-fri08",due="2027-01-04",kind="text",file="N08_Nvidia_Cerebras_Agents",tag="N08-NVIDIACEREBRAS",
  text="""On 1 December at its GTC event in Washington, Nvidia and Cerebras announced a multiyear partnership to run AI agents faster. Nvidia GPUs will process the prompt and Cerebras chips will generate the answer, and the partnership is built around agentic AI.

It is a notable shift because Cerebras has positioned itself as a rival to Nvidia. Two competitors splitting one job suggests that speed for agents may matter enough to change who works with whom.

I would be happy to choose an AI agent by how smart it sounds, because quality matters. However, I would prefer to also test how fast it finishes a multi step task, because slow answers tend to add up when an agent makes many calls in a row.

Lesson learned, timing a whole task from start to finish may tell a team more than timing a single reply.

How long can your team wait for an agent to finish a job?"""),
 dict(id="ai09-sat09",due="2027-01-05",kind="quote",file="N09_Muse_Network_Approval",tag="N09-MUSENETWORK",
  quote="AI agents may talk to each other best **when both people approve**.",
  alt="AI agents may talk to each other best when both people approve.",
  text="""Meta introduced Muse Network on 21 December, a feature that lets your personal Muse AI agent talk to the Muse agents of friends, family and colleagues to compare calendars and plan together.

Both people have to approve the connection, invitations only go to Facebook friends or mutual Instagram followers, and you can read the conversation between the agents as it happens.

I would be happy to let an agent handle the back and forth of finding a date, because group chats can take days. However, I would prefer to decide what my agent may share with each person and to read the first few chats, because agents may share more than expected.

Lesson learned, approval and a readable log are two small features that may build trust in agent to agent work.

What would you let your agent share with the agent of a colleague?"""),
 dict(id="ai10-sun10",due="2027-01-06",kind="text",file="N10_Agent_Job_Card",tag="N10-JOBCARD",
  text="""A first AI agent may need less than a page of instructions. I think of it as a job card with five lines.

Job, one sentence on what it does.
Inputs, which files or messages it may read.
Tools, which actions it may take.
Owner, the person who reads a sample of its work each week.
Stop rule, when it hands over to a person.

I would be happy to start with a loose brief, because it is quick to write. However, I would prefer to fill in all five lines first, because gaps tend to show up on the card before they show up in production.

Lesson learned, a five line card may catch problems that a demo hides.

Which line would be hardest to write for your own agent?"""),
 dict(id="ai11-mon11",due="2027-01-07",kind="imessage",file="N11_F5_Zenity_Guard",tag="N11-F5ZENITY",
  msgs=[("r","F5 is buying a company that only watches AI agents."),("s","Watches them for what?"),
        ("r","Zenity learns what each agent should do and blocks actions that stray from it."),("s","Like a guard for the agent?"),
        ("r","Yes, and F5 is paying about $700 million for it.")],
  alt="Message thread about F5 buying AI agent security company Zenity for about $700 million.",
  text="""F5 announced on 3 December that it will buy Zenity, an AI agent security company, for about $700 million. Zenity learns what each agent is supposed to do, tracks what it can access and blocks actions that stray from that job.

F5 chief product officer Kunal Anand wrote that a request can look valid and still be the wrong action. That may be a useful way to think about agents with real access to files and tools.

I would be happy to give an agent broad access while testing, because it saves setup time. However, I would prefer to start with read only access and add permissions one at a time, because an agent with fewer permissions has less room to take a wrong action.

Lesson learned, a short permissions list for each agent may be one of the cheapest security tools a team has.

Which permission would you hesitate to give an agent first?"""),
 dict(id="ai12-tue12",due="2027-01-08",kind="text",file="N12_AMD_Local_Model",tag="N12-AMD",
  text="""On 18 December AMD said it ran DeepSeek V4.1 Flash, a model of about 763 billion parameters, on a single Ryzen AI Max+ PRO 495 machine with 192GB of memory, at up to 32 tokens per second.

There are limits worth reading. The model was compressed to 2 bits, about 135GB sat on an SSD, and the speed was an average of three runs of one short prompt asking for two SQL queries.

Even so, it points to a future where a business may run a large model on its own desk. I would be happy to use a hosted model for everything, because it is simple to start. However, I would prefer to test a local model for sensitive tasks, because the data may stay inside the building.

Lesson learned, a small local test with real but low risk tasks may show what is possible before a big commitment.

Which task would you keep on your own hardware first?"""),
 dict(id="ai13-wed13",due="2027-01-09",kind="card",pal="lime",file="N13_Cursor_Support_Bot",tag="N13-CURSORBOT",
  card=[("An AI support bot told Cursor customers about **a login policy that did not exist**.",64,False)],
  alt="Card reading An AI support bot told Cursor customers about a login policy that did not exist.",
  text="""In April 2025 users of the coding tool Cursor were logged out when switching devices. An email from support, signed Sam, said this was expected under a new policy.

There was no such policy and no person behind the reply. Cursor co founder Michael Truell wrote on Reddit that it was an incorrect response from a front line AI support bot, and users reported cancelling subscriptions.

I would be happy to use AI for first line support, because it can reply at any hour. However, I would prefer a clear AI label and an easy route to a person for account and policy questions, because a confident wrong answer may cost more trust than a slower right one.

Lesson learned, a human route for policy questions may be worth keeping even when the bot is good.

Would you trust a support bot with a policy question?"""),
 dict(id="ai14-thu14",due="2027-01-10",kind="text",file="N14_Robinhood_Agent_Trading",tag="N14-ROBINHOOD",
  text="""Robinhood said on 17 December that customers can connect three AI assistants to its trading system, and that more than 250,000 customers have opened agentic trading accounts since May.

Two of the three assistants need a human to approve every trade, while the third lets the customer choose whether to ask first. Agents trade in a dedicated account kept apart from the main portfolio, and Robinhood has not published performance data for these accounts.

I would be happy to let an agent research and propose actions, because that can save hours. However, I would prefer to keep approval switched on for anything that moves money, because a mistake with money may be harder to undo than a mistake in a draft.

Lesson learned, a separate account with a clear limit and an approval step may be a useful pattern for other agent jobs.

Which action would you want to approve before an agent takes it?"""),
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

LOWER_STAMP="today 2"+chr(58)+"37 pm"
def lc(p):
    """Abyan, 28 Dec 2026, STRICT forever. Everything lowercase on every post and image, only his name Abyan Hammad (inside the card header) keeps capitals."""
    q=dict(p)
    for k in ("text","alt","quote"):
        if q.get(k): q[k]=q[k].lower()
    if q.get("card"): q["card"]=[(t.lower(),sz,g) for t,sz,g in q["card"]]
    if q.get("msgs"): q["msgs"]=[(w,t.lower()) for w,t in q["msgs"]]
    return q

if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); problems=0
    for p in map(lc,POSTS):
        b=lint(p)
        if b: print("LINT",p["id"],b); problems+=1
        png=os.path.join(OUT,p["file"]+".png")
        if p["kind"]=="card": ST.twitter_card(png,p["card"],p["pal"])
        elif p["kind"]=="quote": ST.quote_image(png,p["quote"])
        elif p["kind"]=="imessage": ST.imessage_image(png,p["msgs"],stamp=LOWER_STAMP,top_cut="sure, send it")
        open(os.path.join(OUT,p["file"]+"_caption.txt"),"w").write(p["text"]+"\n")
        print(p["id"],p["due"],p["kind"],len(p["text"]))
    print("lint problems",problems)
