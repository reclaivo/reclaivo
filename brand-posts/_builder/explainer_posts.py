"""Explainer 1 PM posts (rule of 28 Dec 2026 21.28). AI automation, AI agents, AI and tech explainers.
No personal opinion lines. Same image styles. Run from repo root, python3 brand-posts/_builder/explainer_posts.py [--write]"""
import json,sys,os,re
sys.path.insert(0,"brand-posts/_builder"); sys.path.insert(0,"tools")
import styles as ST
OUT="brand-posts/new"
P=[
dict(id="text01-sat02",text="""Do you know how a data centre works?

It is a building full of servers, storage and networking, plus the power and cooling that keep them running. The IEA says data centres used about 415 TWh of electricity in 2024, around 1.5% of the world total, and that a typical AI focused data centre uses as much as 100,000 households.

Lesson learned, every AI answer starts in a building like this, so power and cooling may shape what AI can do next.

Which part of a data centre would you like explained next?"""),
dict(id="ai04-mon04",text="""How can an AI answer from your own documents?

One common method is retrieval augmented generation, or RAG. Researchers at Facebook AI Research introduced the name in a paper submitted on 22 May 2020. The system first retrieves relevant documents, then the model uses them to write its answer, instead of relying only on what it learned in training.

Lesson learned, RAG may be one reason a company assistant can answer from fresh files without being retrained.

Which document would you want an assistant to read first?"""),
dict(id="ai05-tue05",kind="imessage",file="N05_Agent_vs_Workflow",
 msgs=[("r","Is an AI agent just a chatbot with a new name?"),("s","Not quite. A workflow follows steps a person wrote."),("r","And an agent?"),("s","The model decides its own steps and which tools to use."),("r","So which one should I build first?")],
 alt="Message thread explaining the difference between an AI workflow and an AI agent.",
 text="""What is the difference between an AI workflow and an AI agent?

Anthropic describes workflows as systems where models and tools follow predefined code paths. Agents are systems where the model directs its own process and tool use. A workflow suits a task with known steps, an agent suits one where the steps cannot be predicted.

Lesson learned, a task with fixed steps may not need an agent at all.

Which task in your week has fixed steps, and which does not?"""),
dict(id="ai06-wed06",text="""Why does an AI assistant forget the start of a long chat?

McKinsey describes a context window as the amount of information a model can process in one prompt, a bit like short term memory. It notes that an early large model could handle only 2,048 tokens at a time, about 1,500 words. Like us, models can only look at so much at once.

Lesson learned, a long chat may work better when the key facts are repeated near the end.

What is the longest document you have asked an AI to read?"""),
dict(id="ai07-thu07",kind="card",pal="blue",file="N07_Model_Does_Not_Run_Tool",
 card=[("The model does not run the tool. **Your app does.**",64,False)],
 alt="The model does not run the tool. Your app does.",
 text="""Do you know how an AI agent actually uses a tool?

Google explains in its Gemini API documentation that the model does not run the function itself. It returns the name of the function and the details to use, the application runs it, and the result goes back to the model so it can write the final answer.

Lesson learned, this split may be why an agent can only do what the app around it allows.

Which tool would you let an agent call first?"""),
dict(id="ai08-fri08",text="""What is MCP, the standard behind so many AI agent tools?

The Linux Foundation said on 9 December 2025 that MCP is a universal standard for connecting AI models to tools, data and applications, with more than 10,000 published MCP servers. MCP stands for Model Context Protocol. It works like a shared plug, so one tool can connect to many AI apps.

Lesson learned, a shared plug may save teams from building the same connection again for every AI app.

What would you connect to an AI app first?"""),
dict(id="ai09-sat09",kind="quote",file="N09_Thousands_Of_Calculators",
 quote="A GPU is **thousands of tiny calculators** working at once.",
 alt="A GPU is thousands of tiny calculators working at once.",
 text="""Why do AI models run on GPUs and not ordinary processors?

Nvidia explains that a GPU packs thousands of cores, tiny calculators working in parallel to get through the maths that makes up an AI model. An ordinary processor has a few powerful cores and handles one step after another very well, while a GPU does many small sums at the same time.

Lesson learned, that parallel design may be why AI is built in data centres full of GPUs.

Would you like a plain explanation of what those sums actually are?"""),
dict(id="ai10-sun10",text="""A first AI agent may need only five lines of instructions.

Job, what it does in one sentence.
Inputs, what it may read.
Tools, what actions it may take.
Owner, who checks its work each week.
Stop rule, when it hands over to a person.

Lesson learned, a five line card may catch problems that a demo hides.

Which line would be hardest to write?"""),
dict(id="ai11-mon11",kind="imessage",file="N11_What_Is_A_Trigger",
 msgs=[("r","What does AI automation actually mean?"),("s","A trigger starts it, then actions do the work."),("r","Like what?"),("s","A new email arrives, an AI step sorts it and logs it."),("r","So the AI is one step in the middle?")],
 alt="Message thread explaining that an AI automation is a trigger followed by actions.",
 text="""What is an AI automation, in one sentence?

Zapier describes a workflow as a trigger, the event that starts it, followed by one or more actions that run each time the trigger happens. An AI step can sit in the middle to read, sort or write, while the trigger and actions stay the same.

Lesson learned, naming the trigger and the action first may make an automation easier to plan.

What event in your week would you make a trigger?"""),
dict(id="ai12-tue12",text="""Why does an AI sometimes sound sure and still be wrong?

Google Cloud defines an AI hallucination as an incorrect or misleading result that a model generates. It lists causes such as incomplete or biased training data and a lack of grounding in real world facts, which can even lead to made up links to pages that never existed.

Lesson learned, checking a source link before using an AI answer may catch this early.

When did an AI last give you a link that did not work?"""),
dict(id="ai13-wed13",kind="card",pal="lime",file="N13_Training_Vs_Inference",
 card=[("Training teaches a model. **Inference** is the model doing the job.",64,False)],
 alt="Training teaches a model. Inference is the model doing the job.",
 text="""Do you know the difference between training and inference?

An AWS builder article explains that training an AI model and running it in production are very different workloads, which is why AWS built separate chips, Trainium mainly for training and Inferentia for inference. Training teaches the model. Inference happens each time someone asks it something.

Lesson learned, each question to an AI assistant is a small inference job running in a data centre.

Which of the two would you like explained next?"""),
dict(id="ai14-thu14",text="""Do you know what parameters mean in an AI model?

Parameters are the numbers a model learns during training. On 18 December AMD said it ran a model of about 763 billion parameters on one Ryzen AI Max+ PRO 495 machine. The model was compressed to 2 bits per number so it needed less memory, and it ran at up to 32 tokens per second, an average of three runs of one short prompt.

Lesson learned, model size alone may not tell you what hardware a task needs.

Which would you check first, the size of a model or the speed?"""),
]
BAD=[":",";","\u2014","\u2013","-","'","\u2019","#","Next up","fictional","http","For enquir"]
def lint():
    n=0
    for p in P:
        fields=[p["text"],p.get("alt",""),p.get("quote","")]+[m[1] for m in p.get("msgs",[])]+[c[0] for c in p.get("card",[])]
        for f in fields:
            for b in BAD:
                if b in f: print("LINT",p["id"],repr(b)); n+=1
        # Threads parts
        parts=re.split(r"\n\n",p["text"]); 
    return n
if __name__=="__main__":
    print("lint problems",lint())
    for p in P: print(p["id"],len(p["text"]))
    if "--write" in sys.argv:
        q=json.load(open("queue/queue.json"))
        for p in P:
            it=[i for i in q["items"] if i["id"]==p["id"]][0]
            it["text"]=p["text"]; it["text_linkedin"]=p["text"]
            k=p.get("kind")
            if k:
                png=os.path.join(OUT,p["file"]+".png")
                if k=="card": ST.twitter_card(png,p["card"],p["pal"])
                elif k=="quote": ST.quote_image(png,p["quote"])
                else: ST.imessage_image(png,p["msgs"])
                it["media"]=[png]; it["alt_text"]=[p["alt"]]
        json.dump(q,open("queue/queue.json","w"),indent=2,ensure_ascii=False)
