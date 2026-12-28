"""Hook style v2 (Abyan 28 Dec 2026 21.46). Hook question, Let me explain, one example, Lesson learned, question."""
import json,re,sys
sys.path.insert(0,"tools")
T={}
T["text01-sat02"]="""Where does an AI answer actually come from?

A data centre.

Let me explain.

A data centre is a building full of servers plus the power and cooling that keep them running. The IEA says data centres used about 415 TWh of electricity in 2024, around 1.5% of the world total.

For instance, you press send. Your prompt is split into tokens, travels to a data centre, a server predicts the reply one token at a time, and the answer streams back within seconds.

Lesson learned, every answer uses real hardware, so shorter prompts and fewer calls may cut cost and waiting time.

Which step of that journey would you like explained in more detail?"""
T["post45-fri02"]="""Ever noticed that an AI does not read words the way you do?

It reads tokens.

Let me explain.

A token is a small piece of text. OpenAI says that in English one token is about 4 characters, or about three quarters of a word.

Picture this, a short sentence may be split into a handful of tokens, and the model then predicts the next token, one at a time, to build its answer.

Lesson learned, knowing about tokens may explain why long prompts cost more, and why an agent that makes many calls can add up fast.

Would you like to see how your last prompt breaks into tokens?"""
T["ai04-mon04"]="""Can an AI really answer from your own documents?

Yes, with RAG.

Let me explain.

One common method is retrieval augmented generation, or RAG. Researchers at Facebook AI Research introduced the name in a paper submitted on 22 May 2020. The system first retrieves relevant documents, then the model uses them to write its answer.

Let us say, if you ask about a policy, the system can fetch the right page first and answer from that page instead of guessing from memory.

Lesson learned, RAG may be one reason a company assistant can answer from fresh files without being retrained.

Which document would you want an assistant to read first?"""
T["ai05-tue05"]="""Is an AI agent just a chatbot with a new name?

Not quite.

Let me explain.

Anthropic describes workflows as systems where models and tools follow predefined code paths. Agents are systems where the model directs its own process and tool use.

Imagine this, an automation that always summarises a document and saves it to a folder is a workflow. An assistant that decides which tools to use to reach a goal is closer to an agent.

Lesson learned, a task with fixed steps may not need an agent at all.

Which task in your week has fixed steps, and which does not?"""
T["ai06-wed06"]="""Why does an AI assistant forget the start of a long chat?

The context window.

Let me explain.

McKinsey describes a context window as the amount of information a model can process in one prompt, a bit like short term memory. It notes that an early large model could handle only 2,048 tokens at a time, about 1,500 words.

In practice, when a chat grows past the limit, the oldest messages may fall out of view and the model can no longer use them.

Lesson learned, a long chat may work better when the key facts are repeated near the end.

What is the longest document you have asked an AI to read?"""
T["ai07-thu07"]="""What actually happens when an AI agent uses a tool?

Your app runs it, not the model.

Let me explain.

Google says in its Gemini API documentation that the model does not run the function itself. It returns the name of the function and the details to use, the application runs it, and the result goes back to the model so it can write the final answer.

Take this case, you ask for a forecast, the model asks for a weather function, your app fetches the data, and the model turns it into a sentence.

Lesson learned, this split may be why an agent can only do what the app around it allows.

Which tool would you let an agent call first?"""
T["ai08-fri08"]="""What is MCP and why do so many AI tools plug into it?

A shared standard for connecting tools.

Let me explain.

The Linux Foundation said on 9 December 2025 that MCP, the Model Context Protocol, is a universal standard for connecting AI models to tools, data and applications, with more than 10,000 published MCP servers. It works like a shared plug.

To make it real, a calendar tool built once with MCP could be used by several AI apps without rebuilding the connection each time.

Lesson learned, a shared plug may save teams from building the same connection again for every AI app.

What would you connect to an AI app first?"""
T["ai09-sat09"]="""Why do AI models run on GPUs and not ordinary processors?

GPUs do many sums at once.

Let me explain.

Nvidia explains that a GPU packs thousands of cores, tiny calculators working in parallel to get through the maths that makes up an AI model. An ordinary processor has a few powerful cores, while a GPU does many small sums at the same time.

Here is a case, one person solving a thousand small sums takes a long time, but a thousand people each solving one finish together.

Lesson learned, that parallel design may be why AI is built in data centres full of GPUs.

Would you like a plain explanation of what those sums actually are?"""
T["ai10-sun10"]="""Thinking of building a first AI agent? Here is what it needs.

Five simple parts.

Let me explain.

It may need only five lines of instructions.

Job, what it does in one sentence.
Inputs, what it may read.
Tools, what actions it may take.
Owner, who checks its work each week.
Stop rule, when it hands over to a person.

For instance, the job line could be to sort new emails into three groups and flag anything urgent.

Lesson learned, a five line card may catch problems that a demo hides.

Which line would be hardest to write?"""
T["ai11-mon11"]="""How does an AI automation run without anyone pressing a button?

A trigger starts it.

Let me explain.

Zapier describes a workflow as a trigger, the event that starts it, followed by one or more actions that run each time the trigger happens. An AI step can sit in the middle to read, sort or write.

Picture this, a new email arrives (the trigger), an AI step sorts it, and an action adds it to the right folder.

Lesson learned, naming the trigger and the action first may make an automation easier to plan.

What event in your week would you make a trigger?"""
T["ai12-tue12"]="""Ever seen an AI sound completely sure and still be wrong?

That is called a hallucination.

Let me explain.

Google Cloud defines an AI hallucination as an incorrect or misleading result that a model generates. It lists causes such as incomplete or biased training data and a lack of grounding in real world facts, which can even lead to made up links to pages that never existed.

Let us say, an assistant may give you a confident looking web address that leads nowhere.

Lesson learned, checking a source link before using an AI answer may catch this early.

When did an AI last give you a link that did not work?"""
T["ai13-wed13"]="""Training and inference sound similar, so what is the difference?

One teaches the model, the other uses it.

Let me explain.

An AWS builder article says training an AI model and running it in production are very different workloads, which is why AWS built separate chips, Trainium mainly for training and Inferentia for inference. Inference happens each time someone asks it something.

Imagine this, years of study are training, and answering one exam question is inference.

Lesson learned, each question to an AI assistant is a small inference job running in a data centre.

Which of the two would you like explained next?"""
T["ai14-thu14"]="""What do parameters in an AI model really tell you?

The numbers it learned.

Let me explain.

Parameters are the numbers a model learns during training. On 18 December AMD said it ran a model of about 763 billion parameters on one Ryzen AI Max+ PRO 495 machine, compressed to 2 bits per number, at up to 32 tokens per second, an average of three runs of one short prompt.

In practice, think of parameters as dials a model adjusts while it learns.

Lesson learned, model size alone may not tell you what hardware a task needs.

Which would you check first, the size of a model or the speed?"""
BAD=re.compile(r"[:;\-\u2013\u2014'\u2019#]|http|www\.|\.md")
if __name__=="__main__":
    for k,v in T.items():
        b=BAD.findall(v); print(k,len(v),b)
