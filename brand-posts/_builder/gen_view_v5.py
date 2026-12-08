import sys,re
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
B='/home/claude/reclaivo/brand-posts/_builder/'
def load(f):
    s=open(B+f).read(); s=s.split("for n,p in P.items():")[0]; ns={}; exec(s,ns); return ns
v3=load('gen_posts04_11_v3.py')['P']; v4=load('gen_positives_v4.py')['P']
CL={
'04':("I would give an agent a floor price it cannot go under.","I would set a floor price because it said yes too easily. In my view a written limit beats a smarter model."),
'05':("I would try a workflow first.","I would try a workflow first because it is easier to test. In my view an agent must earn its place."),
'06':("I would test one daily job for two weeks.","I would test one daily job because daily users saved the most. In my view your own stopwatch is the best proof."),
'07':("I would tie answers to the written policy.","I would tie answers to the policy because the business owned its bot's words. In my view a chatbot speaks for you."),
'08':("I would write down my best replies first.","I would write down my best replies first because the tool learned from them. In my view your best people are the real asset."),
'09':("I would time these jobs for a week first.","I would time these jobs first because averages come from other offices. In my view only your own numbers count."),
'11':("I would keep the facts check for myself.","I would check the facts myself because the study used no fact checkers. In my view the draft is the cheap part."),
'12':("I would test small tasks one by one.","I would test tasks one by one because AI is strong at some and weak at others. In my view a whole job is too big to judge."),
}
src={'04':v3['04'],'05':v3['05'],'07':v3['07'],'06':v4['06'],'08':v4['08'],'09':v4['09'],'11':v4['11']}
S12=open(B+'gen_post12.py').read().split("cap=")[0]; ns={}; exec(S12,ns)
src['12']=dict(pal='lime',title='AI tasks to test one by one',S=ns['S'])
for n,p in src.items():
    if n=='05':
        for sl in p['S']:
            for i,t in enumerate(sl):
                if t[0].startswith('**Agent.**'): sl[i]=('**Agent.** The AI picks its own steps. Flexible, but it needs oversight.',)+tuple(t[1:])
    old,new=CL[n]; S=p['S']; hit=0
    for sl in S:
        for i,t in enumerate(sl):
            if t[0]==old: sl[i]=(new,40)+tuple(t[2:]); hit+=1
    assert hit==1,(n,hit)
    try: build(f'/tmp/p15/Post{n}_Carousel_v5.pdf',p['title'],S,p['pal']); print(n,'built')
    except ValueError as e: print(n,'ERR',e)
