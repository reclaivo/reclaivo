import sys, os, subprocess, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photocards import *
import gen_lesson_samples as G
EM = G.EM; h = G.h; p = G.p; cov = G.cov
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)

# (post no, colour, folder, due date, cover, cover line, slides2, slides3, linkedin, x)
POSTS = [
 dict(n=30, pal='violet', name='Post30_Most_People_Learn_AI_Agents_In_The_Wrong_Order', due='2026-12-30',
  cover=("Most people learn AI agents in the wrong order.", "The order that keeps it simple"),
  s2=[h("The order."), p("**1. Prompts:** ask clearly and show an example."), p("**2. One tool:** let it use a single app, like a calendar."), p("**3. A short workflow:** chain 2 or 3 steps together."), p("**4. A check:** a point where it asks a person.")],
  s3=[h("Why it works."), p("Each step builds on one you already trust, so you can see what broke."), p("Keep every step small and test it before the next one."), p("Comment the step you are on right now."), (EM, 30, True)],
  li="""Most people learn AI agents in the wrong order, and that is why it feels so confusing.
Here is the order that keeps AI agents simple for a small business, because each step builds on one you already trust.

Picture a small business owner who jumps straight to an agent with five tools connected, then cannot tell which part broke when it sends the wrong reply.

Honestly? I would learn it in 4 steps: prompts first, then one tool, then a short workflow, then a check that asks a person, because I could see exactly what changed at each step.

The catch is that every tool has its own quirks, so keep each step small and test it before the next.

Lesson learned? Skipping steps makes mistakes harder to find.

Which step are you on right now?

#AIAgents #AIAutomation #SmallBusiness #LearnAI #AgenticAI""",
  x="Most people learn AI agents in the wrong order.\n\nGo in 4 steps: prompts, one tool, a short workflow, then a check that asks a person.\n\nI would do it this way because I can see what broke at each step. Which step are you on?"),
 dict(n=31, pal='blue', name='Post31_Your_AI_Agent_Can_Break_Whatever_It_Can_Touch', due='2026-12-31',
  cover=("Your AI agent can break whatever it can touch.", "Limit its access first"),
  s2=[h("The 4 access rules."), p("**1. List what it needs:** the apps and files for its one job, nothing else."), p("**2. Start read only:** let it look before it can change anything."), p("**3. Give it its own login,** so you can switch it off alone."), p("**4. Review the list each month** and remove what it no longer uses.")],
  s3=[h("Why it works."), p("If something goes wrong, the damage stays small."), p("Some jobs need write access, so keep an approval step for those."), p("Comment the app you would keep out of reach first."), (EM, 30, True)],
  li="""Your AI agent can break whatever it can touch, so the safest fix is to limit its access first.
Here are 4 access rules that keep an AI agent safe for a small business, because a smaller reach means a smaller mistake.

Picture an agent that was given your whole inbox and your files just to tidy one folder. One wrong step and it moves or deletes things you needed.

Straight answer? I would give an agent only the apps its one job needs, start it on read only, and give it its own login, because I could switch it off without locking myself out.

The catch is that some jobs do need write access, so I would add an approval step for those.

Lesson learned? Access is easier to add later than to take back.

Which app would you keep out of reach first?

#AIAgents #AIAutomation #SmallBusiness #AISafety #Automation""",
  x="Your AI agent can break whatever it can touch.\n\nGive it only the apps its one job needs, start read only, and use its own login.\n\nI would do this because a smaller reach means a smaller mistake. Which app would you keep out of reach first?"),
 dict(n=32, pal='lime', name='Post32_Your_First_AI_Agent_Needs_Instructions_Not_Magic', due='2027-01-01',
  cover=("Your first AI agent needs instructions, not magic.", "Write them like a note for a new intern"),
  s2=[h("The note."), p("**1. The one job,** said in one sentence."), p("**2. The steps,** in the order to do them."), p("**3. A good result:** show one finished example."), p("**4. When unsure:** it stops and asks a person.")],
  s3=[h("Why it works."), p("If a new person could follow the note, an agent has a fair chance too."), p("Test the note on real examples before you rely on it."), p("Comment the job you would write the note for first."), (EM, 30, True)],
  li="""Your first AI agent needs instructions, not magic, and the instructions fit on one page.
Here is how to write them for an AI agent in a small business, because clear steps beat clever wording every time.

Picture an owner who tells an agent to handle the customer messages and nothing more. It guesses the tone, the rules and when to stop, and every guess is a coin flip.

If I had to pick one thing, I would write the note like I was briefing a new intern: the one job, the steps in order, one finished example and a rule to stop and ask when unsure, because the agent can only follow what is written down.

The catch is that a good note still needs testing on real examples before you rely on it.

Lesson learned? Most agent problems start as missing instructions.

Which job would you write the note for first?

#AIAgents #AIAutomation #SmallBusiness #Prompting #Automation""",
  x="Your first AI agent needs instructions, not magic.\n\nWrite them like a note for a new intern: one job, the steps, one finished example, and when to stop and ask.\n\nI would do this because an agent can only follow what is written down. Which job first?"),
 dict(n=33, pal='violet', name='Post33_You_May_Not_Need_An_AI_Agent_At_All', due='2027-01-03',
  cover=("You may not need an AI agent at all.", "Chatbot, workflow or agent: pick the simplest"),
  s2=[h("The 3 levels."), p("**1. Chatbot:** answers a question, then waits."), p("**2. Workflow:** follows fixed steps you set, the same way every time."), p("**3. Agent:** chooses its own steps to reach a goal.")],
  s3=[h("Why it works."), p("The simpler the tool, the easier it is to test and to fix."), p("Move up a level only when fixed steps cannot cover the job."), p("Comment which level your job needs."), (EM, 30, True)],
  li="""You may not need an AI agent at all, and picking the simplest tool saves you a lot of trouble.
Here are the 3 levels of AI automation for a small business, because the simplest one that works is the easiest to test and fix.

Picture someone who builds a full AI agent to send the same reminder every Monday. A fixed workflow would have done it in minutes, with nothing to go wrong.

Me personally? I would start with a workflow, use a chatbot when people only need answers, and move to an AI agent only when the steps change from case to case, because every extra level adds more to test.

The catch is that agents can handle messy jobs that fixed steps cannot, so do not avoid them forever.

Lesson learned? Pick the simplest level that does the job.

Which level does your job need?

#AIAgents #AIAutomation #SmallBusiness #Workflows #Chatbots""",
  x="You may not need an AI agent at all.\n\nA chatbot answers. A workflow follows fixed steps. An agent chooses its own steps.\n\nI would pick the simplest level that works because it is easier to test and fix. Which level does your job need?"),
 dict(n=34, pal='blue', name='Post34_Your_AI_Agent_Will_Guess_Teach_It_To_Stop', due='2027-01-04',
  cover=("Your AI agent will guess. Teach it to stop.", "A simple rule for when it must ask a person"),
  s2=[h("The stop rules."), p("**1. Missing facts:** it asks instead of guessing."), p("**2. Money or promises:** a person decides."), p("**3. An angry or unusual message:** pass it on."), p("**4. The handoff:** send the full chat so nobody repeats the question.")],
  s3=[h("Why it works."), p("A clear stop rule turns a silent mistake into a quick question."), p("The rules only cover cases you thought of, so read the handoffs each week and add what is missing."), p("Comment what your agent must always hand to a person."), (EM, 30, True)],
  li="""Your AI agent will guess when it should stop, so teach it to stop and ask a person.
Here are 4 stop rules that keep an AI agent safe for a small business, because a quick question costs far less than a confident wrong answer.

Picture an agent that does not know the refund rule, so it invents one and sends it with total confidence.

What would I do? Well, I would write a short list of cases where the agent must stop and pass the chat to a person, such as missing facts, money, promises and angry messages, because I want a silent mistake to become a quick question.

The catch is that the list only covers cases you thought of, so I would read the handoffs every week and add what is missing.

Lesson learned? An agent that knows when to stop is safer than one that always answers.

What must your agent always hand to a person?

#AIAgents #AIAutomation #SmallBusiness #AISafety #Automation""",
  x="Your AI agent will guess. Teach it to stop.\n\nGive it rules: missing facts, money, promises and angry messages go to a person.\n\nI would do this because a quick question costs less than a confident wrong answer. What must your agent hand over?"),
 dict(n=35, pal='lime', name='Post35_If_Your_AI_Agent_Has_No_Log_You_Cannot_Fix_It', due='2027-01-05',
  cover=("If your AI agent has no log, you cannot fix it.", "What to record, in 3 lines"),
  s2=[h("The log."), p("**1. What came in:** the message or file it received."), p("**2. What it did:** each step and tool it used."), p("**3. What went out:** the final result it sent.")],
  s3=[h("Why it works."), p("When something is wrong, you see where it went wrong instead of guessing."), p("Logs can hold private details, so limit who can read them and delete old ones."), p("Comment what you would check in the log first."), (EM, 30, True)],
  li="""If your AI agent has no log, you cannot fix it, because you cannot see what it did.
Here is the 3 line log that makes an AI agent easy to fix for a small business, and it takes minutes to set up.

Picture an agent that sent a strange reply on Tuesday. With no record, nobody knows what it received, which step went wrong or what it actually sent.

My move? I would record 3 things for every run: what came in, what the agent did, and what went out, because then a wrong answer becomes a clear trail I can follow instead of a mystery.

The catch is that logs can hold private details, so I would limit who can read them and delete old ones.

Lesson learned? You cannot improve what you cannot see.

What would you check in the log first?

#AIAgents #AIAutomation #SmallBusiness #Monitoring #Automation""",
  x="If your AI agent has no log, you cannot fix it.\n\nRecord 3 things: what came in, what it did, what went out.\n\nMy move is this because a wrong answer then becomes a trail I can follow. What would you check first?"),
 dict(n=36, pal='violet', name='Post36_An_AI_Answer_You_Cannot_Trace_Is_A_Guess', due='2027-01-06',
  cover=("An AI answer you cannot trace is a guess.", "Make your agent show where it got it"),
  s2=[h("Make it show its source."), p("**1. Give it your own documents** to answer from."), p("**2. Ask it to name the document** behind each answer."), p("**3. Tell it to say not found** when the answer is missing."), p("**4. Spot check a few answers** against the document.")],
  s3=[h("Why it works."), p("You can verify an answer in seconds instead of trusting it blindly."), p("A named source does not prove the answer is right, so still check the important ones."), p("Comment the document you would want it to answer from first."), (EM, 30, True)],
  li="""An AI answer you cannot trace is a guess, and you can fix that in 4 steps.
Here is how to make an AI agent show its source in a small business, because an answer you can check is an answer you can trust.

Picture an agent that tells a customer your opening hours, with no idea where it found them. It might be right, or it might be an old page.

Honestly? I would give the agent my own documents to answer from, ask it to name the document behind every answer, and tell it to say not found when the answer is missing, because then I can check a reply in seconds.

The catch is that a named source does not prove the answer is right, so I would still spot check the important ones.

Lesson learned? Trust the answers you can trace.

Which document would you want your agent to answer from first?

#AIAgents #AIAutomation #SmallBusiness #AITrust #Automation""",
  x="An AI answer you cannot trace is a guess.\n\nGive your agent your own documents, make it name the one behind each answer, and let it say not found.\n\nI would do this because I can check a reply in seconds. Which document first?"),
]
QUOTES = [
 dict(key='quote04', due='2027-01-02', img='brand-posts/quotes/Quote_04_Do_Not_Wait_For_The_Perfect_Plan.png',
  x="Do not wait for the perfect plan.\n\nAutomate one small job and learn from it. I would start with the simplest job because real results show me what to fix. Which small job would you automate first?",
  li="""Do not wait for the perfect plan.
Here is why one small AI automation teaches a small business owner more than a big plan, because you learn from real results.

Picture an owner who spends a month planning a full AI agent setup and never starts, while a simple reminder automation built in an afternoon would already be running.

Straight answer? I would pick one small job, build the simplest automation for it and test it on a few real examples, because a working version shows me what to fix.

The catch is that a small start will not cover everything, so expect to improve it step by step.

Lesson learned? Progress beats planning.

Which small job would you automate first?

#AIAutomation #AIAgents #SmallBusiness #Automation #Productivity"""),
 dict(key='quote05', due='2027-01-07', img='brand-posts/quotes/Quote_05_One_Working_Automation.png',
  x="One working automation beats ten ideas.\n\nStart small and let it grow. I would build one and run it before planning more because a working one shows me what to improve. Which idea on your list comes first?",
  li="""One working automation beats ten ideas.
Here is why starting small wins in AI automation for a small business, because a working automation gives you proof and a base to build on.

Picture an owner with a notebook of ten automation ideas and nothing running. One simple automation would already be saving time and teaching what to fix.

If I had to pick one thing, I would build the one idea I understand best and run it for a few days, because real results beat a long list of plans.

The catch is that your first automation may feel small, and that is fine.

Lesson learned? A running automation teaches more than a list of ideas.

Which idea on your list should come first?

#AIAutomation #AIAgents #SmallBusiness #Automation #StartSmall"""),
]
ORDER = ['30', '31', '32', 'quote04', '33', '34', '35', '36', 'quote05']

if __name__ == "__main__":
    used = set(open(f'{ROOT}/photos/USED.md').read().split())
    pool = [f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used and f not in ('photo_026.jpg', 'photo_146.jpg', 'photo_122.jpg', 'photo_278.jpg')]
    random.shuffle(pool)
    newused = []
    for P in POSTS:
        ph = pool.pop(); newused.append(ph)
        slides = [cov(*P['cover']), P['s2'], P['s3']]
        d = f"{ROOT}/post{P['n']}"; os.makedirs(d, exist_ok=True)
        pdf = f"{d}/{P['name']}_tmp.pdf"
        build_photo(pdf, P['name'], slides, P['pal'], f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm', '-png', '-r', '72', pdf, f"{d}/{P['name']}_Slide"], check=True); os.remove(pdf)
        open(f"{ROOT}/_texts/Post_{P['n']}_LinkedIn_Caption.txt", 'w').write(P['li'])
        open(f"{ROOT}/_texts/Post_{P['n']}_X_Single_Post.txt", 'w').write(P['x'])
        print(P['n'], P['pal'], ph, flush=True)
    with open(f'{ROOT}/photos/USED.md', 'a') as f:
        for ph in newused: f.write(ph + '\n')
    for Q in QUOTES:
        k = Q['key']
        open(f"{ROOT}/quotes/Quote_{k[-2:]}_LinkedIn_Caption.txt", 'w').write(Q['li'])
        open(f"{ROOT}/quotes/Quote_{k[-2:]}_X_Threads.txt", 'w').write(Q['x'])
    # queue
    qp = f'{REPO}/queue/queue.json'
    q = json.load(open(qp)); have = {i['id'] for i in q['items']}
    for P in POSTS:
        iid = f"post{P['n']}-{P['due']}"
        if iid in have: continue
        media = sorted(f"brand-posts/post{P['n']}/{f}" for f in os.listdir(f"{ROOT}/post{P['n']}") if f.endswith('.png'))
        q['items'].append(dict(id=iid, due=P['due'] + 'T13:00:00+00:00', text=P['x'], media=media, channels=['twitter', 'threads', 'linkedin'], threads_topic='AI Threads', text_linkedin=P['li']))
    for Q in QUOTES:
        iid = f"{Q['key']}-{Q['due']}"
        if iid in have: continue
        q['items'].append(dict(id=iid, due=Q['due'] + 'T13:00:00+00:00', text=Q['x'], media=[Q['img']], channels=['twitter', 'threads', 'linkedin'], threads_topic='AI Threads', text_linkedin=Q['li']))
    q['items'].sort(key=lambda i: i['due'])
    json.dump(q, open(qp, 'w'), indent=1)
    print('queue items', len(q['items']))
