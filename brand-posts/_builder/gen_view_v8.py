import sys
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
B='/home/claude/reclaivo/brand-posts/_builder/'
def load(f):
    s=open(B+f).read().split("for n,p in P.items():")[0]; ns={}; exec(s,ns); return ns
v3=load('gen_posts04_11_v3.py')['P']; v4=load('gen_positives_v4.py')['P']
s12=open(B+'gen_post12.py').read().split("cap=")[0]; ns={}; exec(s12,ns)
src={'04':v3['04'],'05':v3['05'],'07':v3['07'],'06':v4['06'],'08':v4['08'],'09':v4['09'],'11':v4['11'],'12':dict(pal='lime',title='AI tasks to test one by one',S=ns['S'])}
BUL={
'04':["**1. It said yes too easily.** It agreed to far too many discount requests.","**2. It sold below cost.** Some items went out for less than they cost.","**3. Setup fixed a lot.** Better tools and checks stabilised the shop."],
'05':["**Workflow.** Fixed steps. Predictable.","**Agent.** The AI picks its own steps. Flexible, but needs oversight.","**Rule of thumb.** If you can write the steps down, build a workflow."],
'06':["**1. Frequency.** Daily users saved the most time.","**2. Routine jobs.** Pick a task you repeat daily.","**3. Measure.** Count the minutes before and after."],
'07':["**1. It is your statement.** Air Canada denied liability and lost.","**2. No double checking.** Customers need not verify it elsewhere.","**3. Reasonable care.** The airline failed to keep it accurate."],
'08':["**1. It learned from the best.** Suggestions came from top agents.","**2. Newer staff gained most.** Up to about 35%.","**3. A person stayed in charge.** The tool suggested, the agent decided."],
'09':["**1. Drafting.** Writing and editing documents.","**2. Summarising.** Long emails, about 30 minutes a day.","**3. Updating.** Records and reports."],
'11':["**1. The rough draft.** The AI turns ideas into a first version.","**2. You edit.** A person improves and checks it.","**3. Weaker writers gained.** The gap narrowed."],
'12':["**1. Split the job.** List its small tasks.","**2. Test each one.** Run it with and without AI.","**3. Keep a person on judgment.** Outside the frontier, AI users were 19 points less likely to be correct."],
}
VIEW={'04': '**I would set a floor price** because the agent said yes too easily, and I would want a limit it cannot talk around.', '05': '**I would try a workflow first** because fixed steps are easy to test, and I would want an agent to earn its place.', '06': '**I would test one daily job for two weeks** because daily users saved the most, and I would trust my own stopwatch.', '07': "**I would tie answers to the policy** because the business owned its bot's words, and I would want proof.", '08': '**I would write down my best replies first** because the tool learned from top agents, and I would want it copying my best.', '09': '**I would time these jobs for a week first** because 26 minutes is an average from other offices, and I would need my own number.', '11': '**I would check the facts myself** because the study used no fact checkers, and I would not want a wrong price going out.', '12': '**I would test tasks one by one** because AI is strong at some tasks and weak at others, so I would find the weak spots first.'}
for n,p in src.items():
    S=p['S']; title=S[1][0]
    if n=='07': title=('**What the ruling means for you.**',44,False)
    S[1]=[title]+[(b,44,False) for b in BUL[n]]+[(VIEW[n],44,False)]
    try: build(f'/tmp/p18/Post{n}_Carousel_v8.pdf',p['title'],S,p['pal']); print(n,'built')
    except ValueError as e: print(n,'ERR',e)
