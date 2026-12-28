"""Short standalone 1 PM posts (rule of 28 Dec 2026 21.19). One idea, strong first line, no link, normal capitals.
Run, python3 brand-posts/_builder/short_posts.py   (rewrites queue/queue.json text and text_linkedin for the ids below)"""
import json,re,sys
sys.path.insert(0,"tools")
SHORT={
"text01-sat02":"""Calls to the Cloudflare incident response team rose 3,000% since 1 December, it said on 22 December.

It links the jump to hackers using autonomous AI tools. The call count was not published.

I would be happy to let an AI agent test in staging, because speed helps teams learn. However, I would prefer live level access controls there, because attackers may find the weaker door first.

Lesson learned, a list of every test site and API may be a good first step.

Which test system would you check first?""",
"post45-fri02":"""Klarna said in 2024 that its AI assistant did the work of 700 customer service agents.

In May 2025 its CEO told Bloomberg that cost had been too predominant a factor and quality had suffered, and Klarna began hiring people for support again.

I would be happy to judge an agent on money saved, because it is easy to track. However, I would prefer a return that includes quality, such as repeat contacts, because savings alone may hide a weaker experience.

Lesson learned, a clear job and a clear return can include quality as well as cost.

Which quality number would you track?""",
"ai04-mon04":"""Anthropic, OpenAI and Block gave their AI agent projects to one foundation in December 2025.

The Agentic AI Foundation sits under the Linux Foundation, backed by Google, Microsoft and AWS. Its first projects are MCP, goose and a shared file format for agent instructions.

I would be happy to pick the tool with the best features today, because results matter. However, I would prefer one that supports open standards such as MCP, because it may be easier to switch later.

Lesson learned, asking how a tool connects to other tools may matter as much as asking what it can do.

Which tool in your stack would be hardest to replace?""",
"ai05-tue05":"""The best AI agent fully finished 24% of the office tasks in a Carnegie Mellon test.

In 2025 researchers built a simulated software company staffed only by AI agents. One of them later said a newer version reached 34%, so these numbers are a snapshot.

I would be happy to trust a public test, because it is useful evidence. However, I would prefer a small test on my own work first, because my tasks may differ from a benchmark.

Lesson learned, a one week test on real tasks may teach more than a launch demo.

What task would you test first?""",
"ai06-wed06":"""Santander proposed that 2,308 people at its Spanish technology unit could be made redundant, then revised it to 1,952 on 15 December.

The union UGT said the bank cited automation and cost reduction.

I would be happy to see agents speed up routine processes. However, I would prefer a plan that says early which roles will change and what training is offered, because people tend to support change they can prepare for.

Lesson learned, an automation plan may work better when it covers people as well as processes.

How would your team explain an automation plan to the people it affects?""",
"ai07-thu07":"""A Canadian tribunal ordered Air Canada to pay CA$812.02 for wrong advice from its own chatbot.

In February 2024 the tribunal ruled the airline was responsible for what its website chatbot said about bereavement fares.

I would be happy to let a chatbot answer routine questions, because replies are fast. However, I would prefer policy answers to link to the source page and unclear cases to go to a person, because a company may be held responsible for what its bot says.

Lesson learned, an agent answer may carry the same weight as an answer from a member of staff.

Would you let your bot answer policy questions today?""",
"ai08-fri08":"""Nvidia and Cerebras, rivals, will split one AI agent job between their chips.

At its GTC event in Washington on 1 December, Nvidia announced a multiyear partnership with Cerebras. Nvidia GPUs will process the prompt and Cerebras chips will generate the answer.

I would be happy to pick an agent by how smart it sounds, because quality matters. However, I would prefer to also time a multi step task, because slow answers tend to add up when an agent makes many calls.

Lesson learned, timing a whole task may tell a team more than timing one reply.

How long can your team wait for an agent to finish a job?""",
"ai09-sat09":"""Your AI agent can now talk to the AI agent of a friend to find a free date.

Meta introduced Muse Network on 21 December. Both people have to approve the connection, and you can read the conversation between the agents as it happens.

I would be happy to let an agent handle the back and forth, because group chats can take days. However, I would prefer to choose what it shares with each person, because agents may share more than expected.

Lesson learned, approval and a readable log may build trust in agent to agent work.

What would you let your agent share with the agent of a colleague?""",
"ai10-sun10":"""A first AI agent may need only five lines of instructions.

Job, what it does in one sentence.
Inputs, what it may read.
Tools, what actions it may take.
Owner, who checks its work each week.
Stop rule, when it hands over to a person.

I would be happy to start with a loose brief, because it is quick. However, I would prefer to fill in all five lines first, because gaps tend to show on the card before they show in production.

Lesson learned, a five line card may catch problems that a demo hides.

Which line would be hardest to write?""",
"ai11-mon11":"""F5 will buy the AI agent security company Zenity for about $700 million, it announced on 3 December.

Zenity blocks agent actions that stray from the agent job. F5 chief product officer Kunal Anand wrote that a request can look valid and still be the wrong action.

I would be happy to give an agent broad access while testing, because it saves setup time. However, I would prefer read only access first, because fewer permissions leave less room for a wrong action.

Lesson learned, a short permissions list for each agent may be one of the cheapest security tools.

Which permission would you hesitate to give an agent first?""",
"ai12-tue12":"""AMD ran a model of about 763 billion parameters on one Ryzen AI Max+ PRO 495 machine, it said on 18 December.

It was DeepSeek V4.1 Flash compressed to 2 bits, at up to 32 tokens per second. That speed is an average of three runs of one short prompt, so it is an early result.

I would be happy to use a hosted model for everything, because it is simple. However, I would prefer to test a local model on sensitive tasks, because the data may stay in the building.

Lesson learned, a small local test on low risk tasks may show what is possible before a big commitment.

Which task would you keep on your own hardware first?""",
"ai13-wed13":"""A support bot told Cursor users about a login policy that did not exist.

In April 2025 an email signed Sam told users that being logged out on a new device was a new policy. There was none, and co founder Michael Truell wrote on Reddit that it was an incorrect response from a front line AI support bot.

I would be happy to use AI for first line support, because it can reply at any hour. However, I would prefer a clear AI label and a route to a person, because a confident wrong answer may cost more trust than a slower right one.

Lesson learned, a human route for policy questions may be worth keeping even when the bot is good.

Would you trust a support bot with a policy question?""",
"ai14-thu14":"""More than 250,000 customers have opened agentic trading accounts at Robinhood since May, it said on 17 December.

Customers can connect three AI assistants. Two need a human to approve every trade, and agents trade in an account kept apart from the main portfolio.

I would be happy to let an agent research and propose actions, because that can save hours. However, I would prefer approval switched on for anything that moves money, because a money mistake may be harder to undo than a draft.

Lesson learned, a separate account with a limit and an approval step may suit other agent jobs.

Which action would you want to approve before an agent takes it?""",
}
import post_queue as pq
BAD=re.compile(r"[:;\u2013\u2014\u2019'#]|Next up|fictional|http|For enquir|-")
if __name__=="__main__":
    qd=json.load(open("queue/queue.json")); items={i["id"]:i for i in qd["items"]}
    for k,t in SHORT.items():
        b=BAD.findall(t)
        parts=pq.split500(t)
        print(k,len(t),[len(p) for p in parts],"BAD",b)
        if "--write" in sys.argv:
            items[k]["text"]=t; items[k]["text_linkedin"]=t
    if "--write" in sys.argv: json.dump(qd,open("queue/queue.json","w"),indent=2,ensure_ascii=False)
