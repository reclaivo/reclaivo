"""1 PM posts 11 to 24 Jan 2027 (Saturday top up 2 Jan 2027). Built from explainer_v3 layout rules.
Categories EXPLAINER (E), LIST (L), FIGURE (F). Sources are in brand-posts/AI_FACTS.md. Run from the repo root."""
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import styles as ST
from explainer_v3 import BAD, split500
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"new")
TAGS={"N15":"6b38d28d392b2fb2d33730f6","N16":"6b38d28e57624d7ef74408ad","N17":"6b38d28e5871fb99d5ee9a6a","N18":"6b38d28f85d68a419cb90af8",
"N19":"6b38d28f4ded4d9c9175e010","N20":"6b38d2904ded4d9c9175e011","N21":"6b38d2905491fab350a8d382","N22":"6b38d2915871fb99d5ee9ac7",
"N23":"6b38d29185d68a419cb90b3c","N24":"6b38d29257624d7ef7440a73","N25":"6b38d2924ded4d9c9175e09f","N26":"6b38d293392b2fb2d33733a1",
"N27":"6b38d29485d68a419cb90b85","N28":"6b38d29457624d7ef7440a75"}
P=[]
def add(**k): P.append(k)

add(id="ai15-mon11",due="2027-01-11",n="N15",cat="F",kind="quote",file="N15_OSWorld_Gap",
 quote="Humans completed **72.36%** of computer tasks. The best AI model managed **12.24%**.",
 alt="Quote image reading Humans completed 72.36% of computer tasks. The best AI model managed 12.24%.",
 text="""72.36% of computer tasks were completed by humans. The best AI model managed 12.24%.

That comes from the OSWorld paper, posted on arXiv on 11 April 2024, which set 369 computer tasks for AI agents to try, so the two scores come from the same list of tasks.

The gap showed how hard it was, at that time, for an agent to work a computer the way a person does.

Which computer task would you test an agent on first?""")

add(id="ai16-tue12",due="2027-01-12",n="N16",cat="E",kind="text",file="N16_Mixtral",
 text="""A model can hold 46.7B parameters and use only 12.9B for each token.

It uses experts.

Let me explain.

Mistral AI said on 11 December 2023 that its Mixtral model has 8 groups of parameters called experts. A router picks two of them for every token, so most of the model sits idle on any single step.

Picture this, a library with 8 reading rooms. For each word, a guide sends you to 2 rooms, so you never walk through all 8.

Would you expect a model with experts to behave like one big model?""")

add(id="ai17-wed13",due="2027-01-13",n="N17",cat="E",kind="imessage",file="N17_Memory_Wall",
 msgs=[("r","Why does an AI chip sometimes wait around?"),("s","Is it not powerful enough?"),
       ("r","Micron said compute grows about 3x every two years."),("s","And the memory?"),
       ("r","HBM bandwidth grows by less than 2x, so chips wait for data.")],
 alt="Message thread about Micron saying compute grows about 3x every two years while HBM memory bandwidth grows by less than 2x.",
 text="""Why can a powerful AI chip still end up waiting?

Memory.

Let me explain.

Micron said at the Hot Chips event in August 2026, as reported by Wccftech on 23 August 2026, that compute grows about 3x every two years while HBM memory bandwidth grows by less than 2x. HBM is the stacked memory placed right next to an AI chip.

Think of it this way, a cook who can chop three times as fast as the ingredients arrive. The knife is not the limit.

Which part of an AI system would you check first when it stalls?""")

add(id="ai18-thu14",due="2027-01-14",n="N18",cat="L",kind="text",file="N18_Hidden_Instructions",
 text="""Which five places can hide an instruction for an AI browser?

Brave researchers described a prompt injection in the Perplexity Comet browser in a post on 20 August 2025. The places it named were

White text on a white background.
An HTML comment.
An invisible page element.
A Reddit comment.
A Facebook post.

Brave said the browser passed page content to the model without separating it from the user request.

Which of the five would you check first?""")

add(id="ai19-fri15",due="2027-01-15",n="N19",cat="E",kind="card",pal="violet",file="N19_Agents_Split_Job",
 card=[("Cognition wrote that agents working apart can make **conflicting decisions** that do not fit together.",64,False)],
 alt="Card reading Cognition wrote that agents working apart can make conflicting decisions that do not fit together.",
 text="""Can two AI agents split one job cleanly?

Only with shared context.

Let me explain.

Walden Yan of Cognition wrote on 12 June 2025 that actions carry implicit decisions, so agents that cannot see the full picture may make conflicting ones.

Let us say one agent builds a game background in one art style and another builds the player in a different style. Each part works on its own, yet the two do not fit.

How much of its work would you let one agent see from another?""")

add(id="ai20-sat16",due="2027-01-16",n="N20",cat="E",kind="text",file="N20_Sampling",
 text="""Ask an AI the same question twice and the answers may differ.

Sampling does that.

Let me explain.

The Hugging Face documentation says greedy search is the default and picks the most likely token at each step. Sampling instead selects a token at random based on the probability across the whole vocabulary, which can give more creative and varied output.

In practice, greedy is like always taking the top suggestion on a phone keyboard. Sampling is picking from the top few at random.

Would you want your AI to pick the top word every time, or mix it up?""")

add(id="ai21-sun17",due="2027-01-17",n="N21",cat="F",kind="quote",file="N21_Trust_43_to_27",
 quote="Confidence in fully autonomous AI agents fell from **43% to 27%** in one year.",
 alt="Quote image reading Confidence in fully autonomous AI agents fell from 43% to 27% in one year.",
 text="""Confidence in fully autonomous AI agents fell from 43% to 27% in one year.

The Capgemini Research Institute reported this on 16 July 2025, after surveying 1,500 executives at organisations with more than $1 billion in annual revenue. Only 2% had fully scaled agent deployment at that point. The survey covered the confidence of leaders, not the results of any one agent.

What would an agent need to show you before you trusted it with a whole process?""")

add(id="ai22-mon18",due="2027-01-18",n="N22",cat="E",kind="text",file="N22_Pass_K",
 text="""An AI agent that passes a task once may fail it the next time.

Pass^k measures that.

Let me explain.

Sierra introduced the pass^k metric with tau bench, a test for agents. It measures the chance of success across k repeated runs of the same task. Sierra wrote on 18 March 2025 that top agents of the time succeeded in fewer than 50% of tasks, and only about 25% when a task was repeated 8 times.

Take this case, a task solved 9 times in 10 looks strong, yet 8 clean passes in a row come up only about 43% of the time if each run is independent.

How many repeat runs would you want before trusting an agent?""")

add(id="ai23-tue19",due="2027-01-19",n="N23",cat="E",kind="imessage",file="N23_Multi_Turn_Gap",
 msgs=[("r","Salesforce tested AI agents on 19 business tasks."),("s","How did they do?"),
       ("r","Around 58% in single turn tasks."),("s","And over a longer chat?"),
       ("r","About 35% in multi turn tasks.")],
 alt="Message thread about Salesforce testing AI agents on 19 business tasks, with about 58% success in single turn tasks and about 35% in multi turn tasks.",
 text="""Why do AI agents do worse over a longer conversation?

Multi turn work is harder.

Let me explain.

Salesforce researchers posted the CRMArena Pro paper on arXiv on 24 May 2025. Across 19 business tasks, leading agents reached around 58% success in single turn tasks and about 35% in multi turn tasks, where the work runs over several messages.

Imagine this, an agent answers one clear question and succeeds. Now it must ask two follow ups, remember the answers and then act, and every step is another place to slip.

Do you test your agent with one message or a whole conversation?""")

add(id="ai24-wed20",due="2027-01-20",n="N24",cat="E",kind="text",file="N24_SWE_Bench",
 text="""How do you test whether an AI can fix real code?

With real GitHub issues.

Let me explain.

The SWE bench paper, first posted on 10 October 2023, built 2,294 problems from real issues across 12 popular Python repositories. A model reads the issue and the code, then has to write a fix. The best model tested solved a mere 1.96% of them.

To make it real, picture one bug report from a public project. The model reads it, edits the code, and the result is checked against the project.

Would you trust a score on real issues more than a score on puzzles?""")

add(id="ai25-thu21",due="2027-01-21",n="N25",cat="F",kind="card",pal="blue",file="N25_CrewAI_65",
 card=[("**65%** of large enterprises say they already use AI agents, and 35% name data readiness as an obstacle.",64,False)],
 alt="Card reading 65% of large enterprises say they already use AI agents, and 35% name data readiness as an obstacle.",
 text="""65% of large enterprises say they already use AI agents, and 35% name data readiness as an obstacle.

CrewAI surveyed 500 senior executives at companies with more than $100 million in revenue, and Digital Commerce 360 reported the results on 11 February 2026. 81% said adoption is fully scaled or expanding across teams. Both figures come from the same group of leaders.

Which of those numbers surprises you most?""")

add(id="ai26-fri22",due="2027-01-22",n="N26",cat="L",kind="text",file="N26_MemGPT_Parts",
 text="""Which five parts let an AI agent remember more than its context window holds?

UC Berkeley researchers described them in the MemGPT paper, revised on 12 February 2024.

System instructions.
Working context.
A first in, first out message queue.
Recall storage.
Archival storage.

The first three sit inside the context window. The last two sit outside it, and the model moves information between them with function calls.

Which of the five would you build first?""")

add(id="ai27-sat23",due="2027-01-23",n="N27",cat="F",kind="quote",file="N27_AgentBench_8",
 quote="**8 environments** test whether a language model can act as an agent.",
 alt="Quote image reading 8 environments test whether a language model can act as an agent.",
 text="""8 environments test whether a language model can act as an agent.

The AgentBench paper, first posted on 7 August 2023 and published at ICLR 2024, found a clear gap between top commercial models and open source models no larger than 70B. It named poor long term reasoning, decision making and instruction following as the main obstacles. The test covers 8 different settings, so a model is judged across many kinds of tasks and not one.

Which of those three would you test an agent on first?""")

add(id="ai28-sun24",due="2027-01-24",n="N28",cat="E",kind="text",file="N28_ReAct",
 text="""How does an AI agent decide what to do next?

It thinks, then acts.

Let me explain.

The ReAct paper, first posted on 6 October 2022 and presented at ICLR 2023, has a model write reasoning traces and task actions in an interleaved way. The reasoning helps it track and update its plan, and the actions let it reach outside sources such as knowledge bases.

Here is a case, asked a question, the model writes a thought, searches a source, reads the result, then writes its next thought.

Would you want to read the thoughts your agent writes between its actions?""")

BANNED=re.compile(r"\b(saves?|faster|cheaper|productiv\w*|efficien\w*|boost\w*|fictional|next up|lesson learned|for enquiries|receptionist|refund\w*|retail|shop\w*|hotel\w*)\b",re.I)
def lint(p):
    out=[]
    for fld in ("text","alt","quote"):
        v=p.get(fld) or ""
        for b in BAD.findall(v): out.append((fld,b))
        for b in BANNED.findall(v): out.append((fld,b))
    for who,t in p.get("msgs",[]):
        for b in BAD.findall(t)+BANNED.findall(t): out.append(("msg",b))
    for t,_,_ in p.get("card",[]):
        for b in BAD.findall(t)+BANNED.findall(t): out.append(("card",b))
    if len(p["text"])>650: out.append(("len",len(p["text"])))
    if max(len(x) for x in split500(p["text"]))>500: out.append(("threads part",1))
    return out

if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); bad=0
    for p in P:
        b=lint(p)
        if b: bad+=1
        png=os.path.join(OUT,p["file"]+".png")
        if "--build" in sys.argv:
            if p["kind"]=="card": ST.twitter_card(png,p["card"],p["pal"])
            elif p["kind"]=="quote": ST.quote_image(png,p["quote"])
            elif p["kind"]=="imessage": ST.imessage_image(png,p["msgs"])
        print(p["id"],p["due"],p["cat"],p["kind"],len(p["text"]),[len(x) for x in split500(p["text"])],b)
    if bad: sys.exit("problems %d"%bad)
    if "--apply" in sys.argv:
        qp=os.path.join(os.path.dirname(ROOT),"queue","queue.json"); q=json.load(open(qp)); have={i["id"] for i in q["items"]}
        for p in P:
            if p["id"] in have: continue
            it={"id":p["id"],"due":p["due"]+"T13:00:00+00:00","text":p["text"],"text_linkedin":p["text"],
                "media":(["brand-posts/new/"+p["file"]+".png"] if p["kind"]!="text" else []),
                "channels":["twitter","threads","linkedin"],"threads_topic":"AI Threads","tag_id":TAGS[p["n"]],"mentions":[]}
            if p["kind"]!="text": it["alt_text"]=p["alt"]
            q["items"].append(it)
            open(os.path.join(OUT,p["file"]+"_caption.txt"),"w").write(p["text"]+"\n")
        open(qp,"w").write(json.dumps(q,indent=1,ensure_ascii=False)+"\n"); print("applied")
