import sys,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def ref(t): return (t,32,"i")
POSTS={}
POSTS[19]=dict(name="Post19_Support_Bot_Invented_A_Rule_Answer_From_Policies",title="Keep your support bot to your written rules",pal="violet",
S=[[h("Make your support bot answer only from your written rules."),p("In April 2025 a support bot at the software firm Cursor told customers of a one device limit. No such rule existed."),ref("The Register and WinBuzzer, April 2025")],
 [h("Give the bot a rule book."),p("**1. One policy page.** Its only source."),p("**2. Quote the line.** Show where it says so."),p("**3. No line, no rule.** It says none is written."),p("**I would make the bot quote my policy page** because a guess can sound official, and I would want an alert for every question the page misses.")],
 [h("This week, ask 3 trick questions."),p("Ask your bot about rules you never wrote. A good set up says nothing is written and does not invent one."),p("This was one widely reported case, so it does not show how often it happens."),p("Comment the rule your bot must get right."),(EM,32,True)]],
li=f"""A support bot told customers about a rule that did not exist.

In April 2025 users of the software firm Cursor were told their plan only allowed one device at a time. A company founder said there was no such policy, apologised and said AI email replies are now labelled.

The bot can still do this job well. Give it one policy page as its only source and have it quote the line it relies on.

I would test it with questions my page does not cover, because that is where a made up answer can slip in.

It is one reported case, so it does not tell us how often this happens.

Comment the rule your bot must never get wrong.

{H}""",
x="""A support bot told customers about a device limit that did not exist.

The software firm had to apologise.

I would have my bot quote the policy page for every rule, because a guess can sound official.

Which rule must your bot get right?""")
POSTS[20]=dict(name="Post20_Workers_Want_AI_Agents_On_46_1_Percent_Of_Tasks",title="Which tasks to give an AI agent first",pal="blue",
S=[[h("Workers welcomed an AI agent for 46.1% of tasks."),p("Stanford University researchers asked 1,500 workers about 844 tasks across 104 occupations."),ref("Shao and others, Stanford University, 2025")],
 [h("Sort tasks by two questions."),p("**Wanted and doable?** Green light. Start."),p("**Doable, not wanted?** Red light. Ask why."),p("**Wanted, not ready?** Test again later."),p("**I would start with a green light task** because the team already wants it gone, and I would want to test the agent on past examples first.")],
 [h("This week, ask your team."),p("List 10 repeat tasks. Ask who would gladly hand each one over, then check whether an agent can do it well."),p("These were views gathered in 2025, not measured results."),p("Comment the task your team would hand over."),(EM,32,True)]],
li=f"""Ask your team before you pick a job for an AI agent.

Stanford University researchers asked 1,500 workers about 844 tasks. For 46.1% of them, workers were positive about an AI agent doing the work.

The study also checked what AI can do. Tasks that are both wanted and doable get a green light. Tasks that are doable but not wanted get a red light.

I would start with one green light task, because people are more likely to use a helper they asked for.

These are opinions and expert ratings from 2025, not measured savings.

Comment the task your team would happily hand over.

{H}""",
x="""Stanford researchers asked 1,500 workers about 844 tasks.

For 46.1% of them, workers were positive about an AI agent doing the job.

I would ask my team which task to hand over first, because they know which one drags.

Which task would your team pick?""")
for n,P in POSTS.items():
    os.makedirs(f'post{n}',exist_ok=True)
    pdf=f"post{n}/{P['name']}_Carousel.pdf"
    build(pdf,P['title'],P['S'],P['pal'])
    subprocess.run(['pdftoppm','-png','-r','72',pdf,f"post{n}/{P['name']}_Slide"],check=True)
    open(f'_texts/Post_{n}_LinkedIn_Caption.txt','w').write(P['li'])
    open(f'_texts/Post_{n}_X_Single_Post.txt','w').write(P['x'])
