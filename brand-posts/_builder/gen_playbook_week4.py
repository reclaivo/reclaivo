"""Saturday top-up 26 Dec 2026. Day 10 and Day 15 (former video slots, now single images, NO MORE NEW VIDEOS rule),
Days 19 to 25. Carousels post50 to post52 (Days 21 to 23), images quote09 to quote14.
Run: python3 gen_playbook_week4.py   (build)   |   python3 gen_playbook_week4.py lint   (text checks only)"""
import sys, os, re, subprocess, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EM = "For enquiries connect@abyanhammad.com"   # no colon (Abyan, 22 Dec 2026)
END = (EM, 30, True)
def h(t): return ("**" + t + "**", 50, False)
def p(t): return (t, 44, False)
def cov(t, s): return [("**" + t + "**", 120, False), (s, 38, "i")]

TAGS = {'D10': '6b28a158e5e3a1422b48e176', 'D15': '6b28a15b69ca630ae26e7fa7', 'D19': '6b2f969cb240e18b87e3f65a',
        'D20': '6b2f969d20526577bbbcbab5', 'D21': '6b2f969d6a8dfd2bf72b3e5c', 'D22': '6b2f969eb240e18b87e3f65c',
        'D23': '6b2f969f1190b2fe84fbc552', 'D24': '6b2f969f20526577bbbcbabb', 'D25': '6b2f969f9150bd720aa2ad50'}

# ---------------------------------------------------------------- carousels
POSTS = [
 dict(n=50, day=21, idea='D21', pal='violet', name='Post50_Could_AI_Run_A_Shop_For_One_Day', pdf='shop-day', due='2027-01-10', kind='C1',
  slides=[cov("Could AI run a shop for one day?", "Three problems, three decisions"),
   [h("The situation."), p("**Thought experiment.** A small online shop gives an assistant one day."), p("Three things go wrong before lunch.")],
   [h("Problem 1, a stock error."), p("The site shows 2 left and the shelf has none."), p("The assistant could draft an apology, because a person can check it first.")],
   [h("Problem 2, a late parcel."), p("A parcel is 3 days late."), p("The assistant could send a status update with a clear next step.")],
   [h("Problem 3, a refund."), p("A customer asks for the money back."), p("**This step moves money, so a person may prefer to approve it.**")],
   [h("The exception."), p("One customer hit by two of the problems."), p("**Two separate messages may feel confusing.**")],
   [h("The conclusion."), p("Simple, checkable jobs may suit an assistant first. Money and upset customers may suit a person."), p("Which of the three would you hand over first?"), END]],
  alts=["Slide 1 of 7, Could AI run a shop for one day? Three problems, three decisions",
        "Slide 2 of 7, The situation. Thought experiment. A small online shop gives an assistant one day. Three things go wrong before lunch.",
        "Slide 3 of 7, Problem 1, a stock error. The site shows 2 left and the shelf has none. The assistant could draft an apology, because a person can check it first.",
        "Slide 4 of 7, Problem 2, a late parcel. A parcel is 3 days late. The assistant could send a status update with a clear next step.",
        "Slide 5 of 7, Problem 3, a refund. A customer asks for the money back. This step moves money, so a person may prefer to approve it.",
        "Slide 6 of 7, The exception. One customer hit by two of the problems. Two separate messages may feel confusing.",
        "Slide 7 of 7, The conclusion. Simple, checkable jobs may suit an assistant first. Money and upset customers may suit a person. Which of the three would you hand over first? For enquiries connect@abyanhammad.com"],
  li="""Three things go wrong in one day at a small online shop, a stock error, a late parcel and a refund request. An assistant may be able to draft two of the replies, but the third one moves money.

This is a thought experiment, not a test of any product. I would be happy for the assistant to draft the stock apology and the delivery update because both are easy to check. However, I would prefer a person to approve the refund after checking delivery and policy because that step moves money.

The awkward case is one customer hit by two of the problems at once, where two separate messages may feel confusing.

Lesson learned, handing over the simple and checkable jobs first may show where an assistant helps before money is involved.

Which of the three would you hand over first?"""),
 dict(n=51, day=22, idea='D22', pal='blue', name='Post51_Why_Do_Restaurant_Enquiries_Go_In_Circles', pdf='allergy-enquiry', due='2027-01-11', kind='C2',
  slides=[cov("Why do restaurant enquiries go in circles?", "An allergy question, redesigned"),
   [h("The problem."), p("**Made up example.** A guest asks a restaurant chat if the brownie contains nuts."), p("The chat sends the whole menu. The guest asks again.")],
   {"title": "The enquiry.", "cols": [170, 666], "head": ["Who", "The message"],
    "rows": [["Guest", ("mark", "Does the brownie contain nuts? I have an allergy.", "contain nuts")],
             ["Chat", ("mark", "Our menu lists allergens. Please ask a member of staff.", "ask a member of staff")],
             ["Guest", ("mark", "I am asking you. Can someone confirm?", "Can someone confirm")]],
    "note": "Made up chat. The question goes round in a circle."},
   {"title": "The redesign.", "cols": [190, 370, 276], "head": ["Step", "What happens", "The check"],
    "rows": [["1. Collect", ("text", "The chat asks for the dish, the allergy and the date once."), ("ok", "Nothing is repeated")],
             ["2. Pass on", ("text", "It sends all three to a member of staff."), ("ok", "Staff see the full question")],
             ["3. Confirm", ("text", "Staff reply in writing with a yes or a no."), ("ok", "The guest has an answer")]],
    "note": "Made up example. The chat does not need to guess."},
   [h("The output."), p("**Made up reply.** The kitchen confirms the brownie contains almond flour and suggests a sorbet."), p("A named person has answered in writing.")],
   [h("The check."), p("Did the guest repeat anything?"), p("Did a person confirm the allergen?"), p("**If both answers look good, the circle may be broken.**")],
   [h("Try this."), p("Write down one enquiry in your business that goes round in circles. Mark the detail the next person would need."), p("Which detail do your customers repeat most?"), END]],
  alts=["Slide 1 of 7, Why do restaurant enquiries go in circles? An allergy question, redesigned",
        "Slide 2 of 7, The problem. Made up example. A guest asks a restaurant chat if the brownie contains nuts. The chat sends the whole menu. The guest asks again.",
        "Slide 3 of 7, A table titled The enquiry. Row 1, Guest, asks Does the brownie contain nuts? I have an allergy. Row 2, Chat, answers Our menu lists allergens. Please ask a member of staff. Row 3, Guest, replies I am asking you. Can someone confirm? Note, made up chat, the question goes round in a circle.",
        "Slide 4 of 7, A table titled The redesign with three steps. Step 1, Collect, the chat asks for the dish, the allergy and the date once, nothing is repeated. Step 2, Pass on, it sends all three to a member of staff, staff see the full question. Step 3, Confirm, staff reply in writing with a yes or a no, the guest has an answer.",
        "Slide 5 of 7, The output. Made up reply. The kitchen confirms the brownie contains almond flour and suggests a sorbet. A named person has answered in writing.",
        "Slide 6 of 7, The check. Did the guest repeat anything? Did a person confirm the allergen? If both answers look good, the circle may be broken.",
        "Slide 7 of 7, Try this. Write down one enquiry in your business that goes round in circles. Mark the detail the next person would need. Which detail do your customers repeat most? For enquiries connect@abyanhammad.com"],
  li="""A guest asks whether a dessert contains nuts, and a chat replies with the whole menu. Collecting the dish, the allergy and the date once, then passing all three to a member of staff, may break the circle.

This is a made up example, not a real restaurant. I would feel more comfortable if the chat collected the details and a person confirmed the allergen in writing, because a wrong answer about an allergy may have serious consequences.

The walkthrough marks the three lines where the enquiry loops, then shows the redesign step by step with a check at each one.

Lesson learned, asking for the dish, the allergy and the date once may save a guest from repeating themselves.

Which detail do your customers repeat most?"""),
 dict(n=52, day=23, idea='D23', pal='lime', name='Post52_What_If_Two_AI_Assistants_Disagree', pdf='two-assistants', due='2027-01-12', kind='C3',
  slides=[cov("What if two AI assistants disagree?", "Same source, two answers"),
   [h("The task."), p("**Thought experiment.** Two assistants read the same returns policy."), p("The question is whether a sale jumper bought 20 days ago can be returned.")],
   {"title": "The policy extract.", "cols": [170, 666], "head": ["Line", "The text"],
    "rows": [["Line 1", ("mark", "Items can be returned within 30 days of delivery.", "within 30 days")],
             ["Line 2", ("mark", "Sale items are final sale.", "final sale")]],
    "note": "Made up policy. The two lines pull in different directions."},
   {"title": "The two answers.", "cols": [250, 293, 293], "head": ["Test", "Assistant A", "Assistant B"],
    "rows": [["The answer", ("text", "Yes, within 30 days"), ("text", "No, it was a sale item")],
             ["Quotes the source?", ("ok", "Line 1"), ("ok", "Line 2")],
             ["Mentions the other line?", ("no", "No"), ("no", "No")]],
    "note": "Made up answers. No real assistant was tested."},
   [h("The check."), p("You could ask each assistant to quote the sentence it relied on."), p("**A quoted sentence is quick to compare.**")],
   [h("The awkward case."), p("Both quotes are real, and each answer is partly right."), p("**The shop may need to decide which line wins.**")],
   [h("The judgement."), p("A disagreement may be a useful warning that the policy is unclear."), p("Which answer would you trust, and why?"), END]],
  alts=["Slide 1 of 7, What if two AI assistants disagree? Same source, two answers",
        "Slide 2 of 7, The task. Thought experiment. Two assistants read the same returns policy. The question is whether a sale jumper bought 20 days ago can be returned.",
        "Slide 3 of 7, A table titled The policy extract. Line 1 says Items can be returned within 30 days of delivery. Line 2 says Sale items are final sale. Note, made up policy, the two lines pull in different directions.",
        "Slide 4 of 7, A table titled The two answers. The answer, Assistant A says yes within 30 days, Assistant B says no because it was a sale item. Quotes the source, both tick, A quotes line 1 and B quotes line 2. Mentions the other line, both cross, neither does. Note, made up answers, no real assistant was tested.",
        "Slide 5 of 7, The check. You could ask each assistant to quote the sentence it relied on. A quoted sentence is quick to compare.",
        "Slide 6 of 7, The awkward case. Both quotes are real, and each answer is partly right. The shop may need to decide which line wins.",
        "Slide 7 of 7, The judgement. A disagreement may be a useful warning that the policy is unclear. Which answer would you trust, and why? For enquiries connect@abyanhammad.com"],
  li="""Two AI assistants read the same returns policy and give opposite answers about a sale jumper. Asking each one to quote the sentence it relied on can show where the policy is unclear.

This is a thought experiment with made up answers, not a test of any real assistant. In my example one answer quotes a 30 day return line and the other quotes a final sale line, so each is partly right. I would like the shop to decide which line wins and write it into the policy, because two assistants may keep disagreeing until the wording is clear.

Lesson learned, a disagreement between assistants may point to a policy that needs clearer wording.

Which answer would you trust, and why?"""),
]

# ---------------------------------------------------------------- single images
QUOTES = [
 dict(key='quote09', num=9, day=10, idea='D10', due='2026-12-30', file='Quote_09_The_Time_You_Reach_The_Platform',
  text="**The time you reach the platform** may matter more than the time you land.",
  alt="Quote card. The time you reach the platform may matter more than the time you land.",
  li="""A flight that lands at 10.10 pm may still miss a train that leaves at 10.40 pm. Add 20 minutes to leave the terminal and 15 to reach the platform, and you arrive at 10.45 pm.

This is a made up example, not a real journey. I would be happy for an AI planner to list the flight and train times because both are easy to look up. However, I would prefer to ask it for the time I reach the platform and a backup plan, because that is the step where a tidy itinerary may quietly fail.

Lesson learned, asking an AI planner for the time you reach the platform may reveal a gap that the landing time hides.

Which travel detail would you ask a planner to double check?"""),
 dict(key='quote10', num=10, day=15, idea='D15', due='2027-01-04', file='Quote_10_A_Person_After_The_Second_Wrong_Answer',
  text="**A chatbot may earn more trust** by offering a person after the second wrong answer.",
  alt="Quote card. A chatbot may earn more trust by offering a person after the second wrong answer.",
  li="""Gartner reported in August 2026 that 87% of the 3,566 customers it surveyed said it is essential for companies using generative AI in service to offer an option to reach a human agent.

Picture a chatbot that gives two wrong answers in a row, after the customer has typed the same details twice. This is a made up example, not a test of any product. I would feel more comfortable if the chatbot offered a person at that point, because the customer may already be losing patience.

Lesson learned, a clear route to a person after two failed answers may keep a small problem from growing.

When would you want a chatbot to hand you over?"""),
 dict(key='quote11', num=11, day=19, idea='D19', due='2027-01-08', file='Quote_11_Some_Automations_Need_No_AI',
  text="**Calendar alerts, form checks and inbox rules** may solve a problem before any AI is needed.",
  alt="Quote card. Calendar alerts, form checks and inbox rules may solve a problem before any AI is needed.",
  li="""Calendar alerts, form checks and inbox rules can all work without any AI. A reminder before an appointment, a form that flags an empty field and a rule that sorts receipts into a folder are three examples.

A plain rule tends to be easier to test than a smart assistant, so I would prefer to start with the rule, because it may solve part of a customer problem without any AI at all.

Smarter tools may still help where the wording or the judgement changes each time. This is a view from the examples above, not a test result.

Lesson learned, trying a plain rule first may show how much of a problem needs AI.

Which small automation has helped you most?"""),
 dict(key='quote12', num=12, day=20, idea='D20', due='2027-01-09', file='Quote_12_A_Reply_That_Names_Who_What_And_When',
  text="**A reply that names who, what next and when** may reassure more than an apology.",
  alt="Quote card. A reply that names who, what next and when may reassure more than an apology.",
  li="""A late parcel reply that says sorry and little else may leave a customer guessing. Naming who has the case, what happens next and when may reassure more.

On 26 December 2026 I gave Claude Haiku 5.5 a made up late parcel message. Its first reply invented no delivery date and named a colleague. A corrected instruction gave a similar reply that said openly no time for the next update was known. One run on one made up case shows what happened, not how the model usually behaves.

I would like the shop to give the customer a time for the next update, because a named person without a time may still leave them waiting.

Lesson learned, giving a time for the next update may reassure a customer more than another apology.

Which reply would reassure you more?"""),
 dict(key='quote13', num=13, day=24, idea='D24', due='2027-01-13', file='Quote_13_A_Reminder_Before_A_Renewal',
  text="**A reminder before a renewal** may feel kinder than a refund after it.",
  alt="Quote card. A reminder before a renewal may feel kinder than a refund after it.",
  li="""A reminder a week before a subscription renews gives a customer time to decide. A refund afterwards may fix the money but not the surprise.

This is a made up example, not a claim about any company. A short message could say the plan, the date and the price, with a clear link to change or cancel. An assistant could draft it, because every detail is easy to check against the account.

A renewal tends to feel fairer when the date and price arrive first, so I would prefer the reminder to include how to cancel, because that may build trust.

Lesson learned, a reminder that names the date, the price and the way to cancel may prevent a refund request.

What would you want a renewal reminder to say?"""),
 dict(key='quote14', num=14, day=25, idea='D25', due='2027-01-14', file='Quote_14_An_Assistant_Worth_Keeping',
  text="**An assistant may be worth keeping** when its work is easy to check.",
  alt="Quote card. An assistant may be worth keeping when its work is easy to check.",
  li="""Three questions may help decide whether an AI assistant is worth keeping. How often is it right, what can it access and how long does its work take to check? A tool that is quick but slow to check may not save the time it seems to.

This is a thought experiment, not a test result, and I have not scored any real tool here. I would be happy for an assistant with limited access to draft customer replies because each one is quick to read. However, I would prefer to hold back a tool that needs broad access and a long check, because the extra review may cancel the time saved.

Lesson learned, counting the time spent checking may show whether an assistant is really worth keeping.

Which of the three questions matters most to you?"""),
]

# ---------------------------------------------------------------- checks
BAN = re.compile(r"\b(always|never|must|cannot|only|I want|I check|costs more|tells the truth|still fails|is not a plan|fictional|next up|do this|not that)\b", re.I)
def plain(t): return t.replace("**", "")
def slide_texts(sl):
    if isinstance(sl, dict):
        out = [sl['title'], sl.get('note') or ''] + sl['head']
        for r in sl['rows']:
            for c in r: out.append(c if isinstance(c, str) else c[1])
        return out
    return [plain(x[0]) for x in sl]
def lint():
    bad = []
    def chk(label, t):
        for ch in (':', '#', "'", '\u2019' , '\u2014', '\u2013'):
            if ch in t: bad.append(f"{label} has {ch!r}")
        if re.search(r"\w-\w", t): bad.append(f"{label} has a hyphen between words")
        for m in BAN.finditer(t): bad.append(f"{label} has banned word {m.group(0)!r}")
    for P in POSTS:
        chk(f"post{P['n']} caption", P['li'])
        for a in P['alts']: chk(f"post{P['n']} alt", a)
        for k, s in enumerate(P['slides'], 1):
            for t in slide_texts(s): chk(f"post{P['n']} slide{k}", t)
    for Q in QUOTES:
        chk(f"{Q['key']} caption", Q['li']); chk(f"{Q['key']} alt", Q['alt']); chk(f"{Q['key']} text", plain(Q['text']))
    return bad
def split500(t):
    parts, cur = [], ''
    for para in t.strip().split('\n\n'):
        c = (cur + '\n\n' + para) if cur else para
        if len(c) <= 500: cur = c
        else:
            if cur: parts.append(cur)
            cur = para
    parts.append(cur); return parts

if __name__ == "__main__":
    bad = lint()
    print("LINT", "OK" if not bad else bad)
    if 'lint' in sys.argv:
        for it in POSTS + QUOTES:
            print(it.get('name') or it['key'], [len(x) for x in split500(it['li'])], len(it['li']))
        sys.exit(0)
    if bad: sys.exit(1)
    from PIL import Image
    import tablecards as T, cardlib as CL
    used = set(open(f'{ROOT}/photos/USED.md').read().split())
    pool = [f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used and f not in ('photo_026.jpg', 'photo_146.jpg', 'photo_122.jpg', 'photo_278.jpg')]
    random.shuffle(pool); newused = []
    for P in POSTS:
        ph = pool.pop(); newused.append(ph)
        d = f"{ROOT}/post{P['n']}"; os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if f.endswith('.png'): os.remove(f'{d}/{f}')
        tmp = f"{d}/{P['name']}_tmp.pdf"
        T.build_mixed(tmp, P['name'], P['slides'], P['pal'], f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm', '-png', '-r', '72', tmp, f"{d}/{P['name']}_Slide"], check=True); os.remove(tmp)
        pngs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        ims = [Image.open(f'{d}/{f}').convert('RGB') for f in pngs]
        ims[0].save(f"{ROOT}/pdf/{P['pdf']}.pdf", save_all=True, append_images=ims[1:], resolution=72)
        open(f"{ROOT}/_texts/Post_{P['n']}_LinkedIn_Caption.txt", 'w').write(P['li'])
        print(P['n'], P['day'], P['pal'], ph, len(pngs), flush=True)
    with open(f'{ROOT}/photos/USED.md', 'a') as f:
        for ph in newused: f.write(ph + '\n')
    for Q in QUOTES:
        out = f"{ROOT}/quotes/{Q['file']}"
        CL.quote_card(out + '.pdf', Q['file'], Q['text'], size=100)
        subprocess.run(['pdftoppm', '-png', '-r', '72', '-singlefile', out + '.pdf', out], check=True); os.remove(out + '.pdf')
        open(f"{ROOT}/quotes/Quote_{Q['num']:02d}_LinkedIn_Caption.txt", 'w').write(Q['li']); print(Q['key'], flush=True)
