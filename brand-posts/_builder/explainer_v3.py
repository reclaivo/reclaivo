"""Hook style v3 with varied shapes and a visible dated source (Abyan 28 Dec 2026 22.50). Only the 1 PM posts.
Frame kept (hook, answer line, Let me explain.), the body shape changes per post."""
import json,re
T={}
T["text01-sat02"]="""Where does an AI answer actually come from?

A data centre.

Let me explain.

The IEA Energy and AI report, published in April 2025, found that data centres used about 415 TWh of electricity in 2024, around 1.5% of the world total.

The journey in three steps.
Your prompt is split into tokens.
A server in a data centre predicts the reply one token at a time.
The answer streams back to your screen.

Would you like the tokens step broken down further?"""
T["post45-fri02"]="""Ever noticed that an AI does not read words the way you do?

It reads tokens.

Let me explain.

OpenAI says in its help guide on tokens that one token is about 4 characters of English text, roughly three quarters of a word.

In numbers.
100 tokens is about 75 words.
2,048 tokens is about 1,500 words.

A model splits your text into these small pieces and predicts the next piece, one at a time.

Want to see how your last prompt splits into tokens?"""
T["ai04-mon04"]="""Your own documents can sit behind an AI assistant.

Through RAG.

Let me explain.

Researchers at Facebook AI Research and university partners submitted a paper on 22 May 2020 that named retrieval augmented generation, or RAG.

Without it, a model answers from memory and may guess.
With it, the system first fetches the most relevant pages, then the model writes its answer from them.

Ask about a policy and it pulls the right page first, with no retraining.

What is the first document you would hand over?"""
T["ai05-tue05"]="""89% of developers use AI, yet only 24% design their APIs for AI agents.

Postman surveyed more than 5,700 developers, architects and executives for its State of the API report, published on 8 October 2025. The gap suggests many tools were built for people to read, not for agents to call.

Which of your tools could an agent use today?"""
T["ai06-wed06"]="""An AI assistant can forget the start of a long chat.

The context window is why.

Let me explain.

McKinsey explains that a context window is the amount of information a model can process in one prompt, a bit like short term memory. An early large model could handle only 2,048 tokens at a time, about 1,500 words.

Past the limit, the oldest messages fall out of view, like the first pages of a notebook sliding off the desk.

How long was the longest document you gave an AI?"""
T["ai07-thu07"]="""What actually happens when an AI agent uses a tool?

Your app runs it, not the model.

Let me explain.

Many people picture the model pressing the buttons itself. Google says otherwise in its Gemini API function calling documentation. The model only returns the function name and the details to use. Your application runs it and sends the result back so the model can write the answer.

Ask for a forecast and your app, not the model, fetches the weather data.

If an agent could call one tool tomorrow, which would it be?"""
T["ai08-fri08"]="""So many AI tools now plug into one standard.

It is called MCP.

Let me explain.

The Linux Foundation said on 9 December 2025 that MCP, the Model Context Protocol, is a universal standard for connecting AI models to tools, data and applications, with more than 10,000 published MCP servers.

Before a standard, each AI app needed its own connection to each tool. With one, a calendar connector built once can serve many apps.

What would you plug in first?"""
T["ai09-sat09"]="""Which five patterns do AI agents and AI workflows use?

Anthropic described them in its Building Effective Agents guide, published in December 2024. They are prompt chaining, routing, parallelization, orchestrator workers and evaluator optimizer.

Each one splits a job differently, from simple steps in a row to one model checking the work of another.

Would you start with a simple chain or a second model that checks the first?"""
T["ai10-sun10"]="""A first AI agent needs five simple parts.

A written job card.

Let me explain.

IBM explains in its guide to AI agents, published on 3 July 2024, that the user gives an agent its goals and decides which tools it may use. A card writes those choices down so nothing is left to guess.

Five lines on the card.
The job.
The inputs it may read.
The tools it may use.
The person who checks its work each week.
The stop rule for handing over to a human.

Picture an email helper. With the card, it sorts new emails into three groups, flags the urgent ones and stops when a message needs a person.

What would the first line of your card say?"""
T["ai11-mon11"]="""Some AI automations run without anyone pressing a button.

A trigger starts them.

Let me explain.

Zapier describes a workflow as a trigger, the event that starts it, followed by one or more actions that run each time the trigger happens. An AI step can sit in the middle to read, sort or write.

Trigger, a new email arrives.
AI step, it sorts the email.
Action, it adds it to the right folder.

What event in your week would you make a trigger?"""
T["ai12-tue12"]="""An AI can sound completely sure and still be wrong.

That is called a hallucination.

Let me explain.

Google Cloud defines an AI hallucination as an incorrect or misleading result that a model generates. It lists causes such as incomplete or biased training data and a lack of grounding in real world facts.

Two quick checks.
Open any link the AI gives you, because it may point to a page that never existed.
Ask for the source of any number before you use it.

When did an AI last give you a link that did not work?"""
T["ai13-wed13"]="""Training and inference sound similar, so what is the difference?

One teaches the model, the other uses it.

Let me explain.

An AWS builder article says training an AI model and running it in production are very different workloads, which is why AWS built separate chips. Trainium is mainly for training and Inferentia is for inference.

Training is years of study, done once at great cost.
Inference is answering one exam question, done every time someone asks.

Which of the two are you paying for when you use an AI tool?"""
T["ai14-thu14"]="""AI model sizes are quoted in parameters.

They are the numbers it learned.

Let me explain.

Parameters are the numbers a model adjusts during training, a bit like dials. AMD said on 18 December 2026 that it ran a model of about 763 billion parameters on one Ryzen AI Max+ PRO 495 machine.

In numbers.
763 billion parameters.
2 bits per number.
Up to 32 tokens per second, an average of three runs of one short prompt.

Does the size of a model change which one you pick?"""
BAD=re.compile(r"[:;\-\u2013\u2014'\u2019#]|http|www\.|\.md")
def split500(t):
    parts,cur=[],''
    for p in t.strip().split('\n\n'):
        c=(cur+'\n\n'+p) if cur else p
        if len(c)<=500: cur=c
        else:
            if cur: parts.append(cur)
            cur=p
    parts.append(cur); return parts
if __name__=="__main__":
    import sys
    bad=0
    for k,v in T.items():
        b=BAD.findall(v); sp=[len(x) for x in split500(v)]
        print(k,len(v),b,sp)
        if b or len(v)>650 or max(sp)>500: bad+=1
    if bad: sys.exit('problems '+str(bad))
    if '--apply' in sys.argv:
        q=json.load(open('queue/queue.json'))
        for i in q['items']:
            if i['id'] in T:
                i['text']=T[i['id']]
                if 'text_linkedin' in i: i['text_linkedin']=T[i['id']]
        open('queue/queue.json','w').write(json.dumps(q,indent=1,ensure_ascii=False)+'\n')
        print('applied')
