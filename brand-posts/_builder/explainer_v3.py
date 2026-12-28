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

Lesson learned, every answer runs on real hardware, so fewer and shorter calls may cut cost and waiting time.

Which step would you like explained next?"""
T["post45-fri02"]="""Ever noticed that an AI does not read words the way you do?

It reads tokens.

Let me explain.

OpenAI says in its help guide on tokens that one token is about 4 characters of English text, roughly three quarters of a word.

In numbers.
100 tokens is about 75 words.
2,048 tokens is about 1,500 words.

A model splits your text into these small pieces and predicts the next piece, one at a time.

Lesson learned, knowing about tokens may explain why long prompts cost more, and why an agent that makes many calls can add up fast.

Would you like to see how your last prompt breaks into tokens?"""
T["ai04-mon04"]="""Can an AI really answer from your own documents?

Yes, with RAG.

Let me explain.

Researchers at Facebook AI Research and university partners submitted a paper on 22 May 2020 that named retrieval augmented generation, or RAG.

Without it, a model answers from memory and may guess.
With it, the system first fetches the most relevant pages, then the model writes its answer from them.

Ask about a policy and it pulls the right page first, with no retraining.

Lesson learned, putting your latest documents behind the assistant may matter more than changing the model.

Which document would you want an assistant to read first?"""
T["ai05-tue05"]="""Is an AI agent just a chatbot with a new name?

Not quite.

Let me explain.

In its Building Effective Agents guide, published in December 2024, Anthropic separates two designs.
Workflows follow predefined code paths that use models and tools.
Agents let the model direct its own process and tool use.

A tool that always summarises a document and files it is a workflow. An assistant that picks its own tools to reach a goal is closer to an agent.

Lesson learned, a task with fixed steps may not need an agent at all.

Which task in your week has fixed steps, and which does not?"""
T["ai06-wed06"]="""Why does an AI assistant forget the start of a long chat?

The context window.

Let me explain.

McKinsey explains that a context window is the amount of information a model can process in one prompt, a bit like short term memory. An early large model could handle only 2,048 tokens at a time, about 1,500 words.

Past the limit, the oldest messages fall out of view, like the first pages of a notebook sliding off the desk.

Lesson learned, a long chat may work better when the key facts are repeated near the end.

What is the longest document you have asked an AI to read?"""
T["ai07-thu07"]="""What actually happens when an AI agent uses a tool?

Your app runs it, not the model.

Let me explain.

Many people picture the model pressing the buttons itself. Google says otherwise in its Gemini API function calling documentation. The model only returns the function name and the details to use. Your application runs it and sends the result back so the model can write the answer.

Ask for a forecast and your app, not the model, fetches the weather data.

Lesson learned, this split may be why an agent can only do what the app around it allows.

Which tool would you let an agent call first?"""
T["ai08-fri08"]="""What is MCP and why do so many AI tools plug into it?

A shared standard for connecting tools.

Let me explain.

The Linux Foundation said on 9 December 2025 that MCP, the Model Context Protocol, is a universal standard for connecting AI models to tools, data and applications, with more than 10,000 published MCP servers.

Before a standard, each AI app needed its own connection to each tool. With one, a calendar connector built once can serve many apps.

Lesson learned, a shared plug may save teams from rebuilding the same connection for every AI app.

What would you connect to an AI app first?"""
T["ai09-sat09"]="""Why do AI models run on GPUs and not ordinary processors?

GPUs do many sums at once.

Let me explain.

Nvidia explains that a GPU packs thousands of cores, tiny calculators that work in parallel on the maths inside an AI model. An ordinary processor has a few powerful cores.

One person solving a thousand small sums takes a long time. A thousand people each solving one finish together.

AI maths is a huge pile of small sums, so many small workers win.

Lesson learned, that parallel design may be why AI is built in data centres full of GPUs.

Would you like a plain explanation of what those sums actually are?"""
T["ai10-sun10"]="""How do you test whether an AI can fix real software bugs?

With a benchmark of real bugs.

Let me explain.

Researchers at Princeton University published SWE bench on 10 October 2023. It holds 2,294 problems taken from real GitHub issues across 12 popular Python projects. The model gets the code and the issue, then must edit the code until the tests pass.

At that time the models tested failed all but the simplest issues. A benchmark like this turns a vague claim that AI can code into a score you can track.

Lesson learned, a test built from real tasks may tell you more than a demo.

What task would you want an AI agent to be tested on first?"""
T["ai11-mon11"]="""How does an AI automation run without anyone pressing a button?

A trigger starts it.

Let me explain.

Zapier describes a workflow as a trigger, the event that starts it, followed by one or more actions that run each time the trigger happens. An AI step can sit in the middle to read, sort or write.

Trigger, a new email arrives.
AI step, it sorts the email.
Action, it adds it to the right folder.

Lesson learned, naming the trigger and the action first may make an automation easier to plan.

What event in your week would you make a trigger?"""
T["ai12-tue12"]="""Ever seen an AI sound completely sure and still be wrong?

That is called a hallucination.

Let me explain.

Google Cloud defines an AI hallucination as an incorrect or misleading result that a model generates. It lists causes such as incomplete or biased training data and a lack of grounding in real world facts.

Two quick checks.
Open any link the AI gives you, because it may point to a page that never existed.
Ask for the source of any number before you use it.

Lesson learned, checking a source link before using an AI answer may catch this early.

When did an AI last give you a link that did not work?"""
T["ai13-wed13"]="""Training and inference sound similar, so what is the difference?

One teaches the model, the other uses it.

Let me explain.

An AWS builder article says training an AI model and running it in production are very different workloads, which is why AWS built separate chips. Trainium is mainly for training and Inferentia is for inference.

Training is years of study, done once at great cost.
Inference is answering one exam question, done every time someone asks.

Lesson learned, each question you send to an AI assistant is a small inference job running in a data centre.

Which of the two would you like explained next?"""
T["ai14-thu14"]="""How can a model with 763 billion parameters run on one desktop machine?

By compressing its numbers.

Let me explain.

Parameters are the numbers a model learns. On 18 December 2026 AMD said it ran a model of about 763 billion parameters on one Ryzen AI Max+ PRO 495 machine, with each number compressed to 2 bits, at up to 32 tokens per second, an average of three runs of one short prompt.

Smaller numbers need less memory, so a huge model fits on small hardware, though accuracy may drop.

Lesson learned, size alone may not tell you what hardware a task needs.

Which would you check first, the size of a model or the speed?"""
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
