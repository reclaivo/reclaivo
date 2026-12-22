"""Playbook days 11 to 18 (31 Dec 2026 to 7 Jan 2027), Day 10 and Day 15 are videos (Friday tasks). Same builder as gen_playbook_week.py."""
import sys, os, subprocess, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photocards import *
import cardlib as CL
import gen_lesson_samples as G
EM = G.EM; h = G.h; p = G.p; cov = G.cov
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
END = (EM, 30, True)
POSTS = [
 dict(n=43, day=11, pal='violet', name='Post43_When_Does_AI_Make_A_Task_Slower', pdf='slower-task', due='2026-12-31',
  slides=[cov("When does AI make a task slower?", "Setup, correction and checking"),
   [h("The situation."), p("**Thought experiment.** You ask AI to tidy 20 customer replies."), p("It feels quick. Is it?")],
   [h("Cost 1: setup."), p("Writing the instruction, pasting the text and choosing the tool.")],
   [h("Cost 2: correction."), p("Fixing the wrong names, the wrong tone and the missing detail.")],
   [h("Cost 3: checking."), p("Reading every line against the source."), p("**This is the cost people forget.**")],
   [h("The exception."), p("A rare task may never repay its setup."), p("A weekly task might.")],
   [h("Run your own test."), p("Time the task by hand. Time it with AI, **including setup, correction and checking.**"), p("What did you go back to doing manually?"), END]],
  li="""When does AI make a task slower?

Three costs hide inside a quick AI answer: setup, correction and checking. Setup is writing the instruction and choosing the tool. Correction is fixing the wrong names and tone. Checking is reading every line against the source.

This is a thought experiment with no timings, because I have not measured it. A rare task may never repay its setup, while a weekly one might.

A stopwatch test anyone can repeat: time the task by hand, then time it with AI including all three costs, and write both numbers down.

What did you go back to doing manually?""",
  alt="Example of AI cost: setup, correction and checking for tidying customer replies"),
 dict(n=44, day=12, pal='blue', name='Post44_Where_Is_My_Refund', pdf='refund-update', due='2027-01-01',
  slides=[cov("Where is my refund?", "Three status messages, rewritten"),
   [h("The input."), p("**Messages.**"), p("1. Your request is being processed."), p("2. Refund pending."), p("3. We are looking into it.")],
   [h("What is missing."), p("**Who** has it. **What** happens next. **When** you will hear."), p("None of the three says.")],
   [h("Rewrite 1."), p("Your refund was approved on 3 June. Your bank usually shows it within 5 working days.")],
   [h("Rewrite 2."), p("We need a photo of the damaged item. Reply by Friday and we will refund it the same day.")],
   [h("Rewrite 3."), p("A colleague named Sam is checking with the courier. You will hear from us by 5 pm tomorrow.")],
   [h("Use this."), p("A useful update says who has it, what happens next and when you will hear."), p("Which message would stop you contacting support again?"), END]],
  li="""Where is my refund?

Three status messages: Your request is being processed. Refund pending. We are looking into it. None of them says who has the request, what happens next or when you will hear.

Rewritten, they become: Your refund was approved on 3 June and your bank usually shows it within 5 working days. We need a photo of the damaged item, and we will refund it the same day you reply. A colleague named Sam is checking with the courier and will update you by 5 pm tomorrow.

These are made up examples, not messages from any company. A useful update names the owner, the next step and the time.

Which message would stop you contacting support again?""",
  alt="Three vague refund status messages rewritten with an owner, a next step and a time"),
 dict(n=45, day=13, pal='lime', name='Post45_A_Customer_Asks_For_Something_Outside_Policy', pdf='outside-policy', due='2027-01-02',
  slides=[cov("A customer asks for something outside policy.", "A gift return, no receipt"),
   [h("Same task."), p("**Shop.** A customer has a gift and no receipt."), p("Policy says: no receipt, no refund.")],
   [h("The criteria."), p("Is the customer treated fairly?"), p("Is the shop protected?"), p("Is the next step clear?")],
   [h("Option A: rigid refusal."), p("Sorry, we cannot help without a receipt."), p("**The customer is stuck, with no next step.**")],
   [h("Option B: human handover."), p("I have passed this to a colleague with the details. You will hear by tomorrow."), p("**An exception gets a decision from a person.**")],
   [h("The awkward case."), p("The gift was bought somewhere else."), p("A person can say so. A rule cannot.")],
   [h("The judgement."), p("Let the bot collect the details. **Let a person decide the exception.**"), p("Which exceptions deserve a person?"), END]],
  li="""A customer asks for something outside policy.

Imagine a shop where a customer has a gift and no receipt. Policy says no receipt, no refund. A rigid refusal leaves them stuck, while a handover says a colleague has the details and will reply by tomorrow.

I would let the bot collect the order details and the reason, and let a person decide the exception. The awkward case is a gift bought somewhere else, which only a person can judge.

This is a thought experiment, not a test of any product. The details I would pass to a colleague are the item, the date, what the customer asked and what was already said.

Which exceptions deserve a person?""",
  alt="Gift return without a receipt, comparing a rigid refusal with a human handover"),
 dict(n=46, day=16, pal='violet', name='Post46_Which_Five_Decisions_Deserve_Human_Approval', pdf='human-approval', due='2027-01-05',
  slides=[cov("Which five decisions deserve human approval?", "Ranked by consequence and reversal"),
   [h("The rule."), p("Ask two questions."), p("**How big is the consequence?** **How easy is it to undo?**")],
   [h("1. Sending money."), p("Big consequence, hard to undo."), p("**A person approves.**")],
   [h("2. Deleting records."), p("Hard to undo."), p("**A person approves.**")],
   [h("3. Promising a date."), p("Customers plan around it."), p("**A person approves.**")],
   [h("4. Replying to a complaint."), p("Tone is easy to get wrong."), p("**A person reads it first.**")],
   [h("5. Changing a price."), p("Many customers see it at once."), p("**A person approves.**")],
   [h("What AI can do alone."), p("Sorting, labelling and drafting, because each is easy to undo."), p("Which decision would you add?"), END]],
  li="""Which five decisions deserve human approval?

Two questions rank them: how big is the consequence, and how easy is it to undo? My list is sending money, deleting records, promising a date, replying to a complaint and changing a price.

Sorting, labelling and drafting can usually run without approval, because a mistake is cheap to reverse. This is my own judgement, not a rule from any company or study.

Which decision would you add to the list?""",
  alt="Five decisions that deserve human approval, ranked by consequence and how easy they are to undo"),
 dict(n=47, day=17, pal='blue', name='Post47_How_Should_A_Barber_Handle_A_Last_Minute_Cancellation', pdf='waiting-list', due='2027-01-06',
  slides=[cov("How should a barber handle a last minute cancellation?", "A waiting list flow"),
   [h("The problem."), p("**Barber.** A 4 pm customer cancels at 2 pm."), p("Three people are on the waiting list.")],
   [h("Step 1: offer."), p("Message the first person on the list."), p("**Only the first.**")],
   [h("Step 2: confirm."), p("Give them a short, fixed time to reply."), p("The slot is held until then.")],
   [h("Step 3: move on."), p("No reply in time? Offer it to the next person."), p("Tell the first person it has gone.")],
   [h("The check."), p("**No one is double booked.**"), p("Everyone hears the truth.")],
   [h("Use this."), p("Offer, wait, confirm, then move on."), p("Where does your own booking process lose people?"), END]],
  li="""How should a barber handle a last minute cancellation?

A barber has a 4 pm customer cancel at 2 pm, and three people are on the waiting list. The flow I would use is: offer the slot to the first person only, hold it for a short fixed time, confirm when they reply, then move on to the next person if they do not.

The check is that nobody is double booked and everyone hears the truth. A confirmation step is what stops two people arriving for one chair.

This is a made up example, not how any real shop works.

Where does your own booking process lose people?""",
  alt="Waiting list flow for a last minute cancellation: offer, confirm, move on"),
 dict(n=48, day=18, pal='lime', name='Post48_Manual_Work_Chatbot_Or_Agent', pdf='chatbot-or-agent', due='2027-01-07',
  slides=[cov("Manual work, chatbot or agent?", "One task, one scoring rule"),
   [h("Same task."), p("**Thought experiment.** A customer asks to change a booking date.")],
   [h("The criteria."), p("Is it **fast**?"), p("Is it **correct**?"), p("Can you **check** it easily?")],
   [h("Option A: manual."), p("A person reads the request and edits the booking."), p("Slow, but easy to check.")],
   [h("Option B: chatbot."), p("It answers questions and links to a form."), p("Fast, but it cannot change the booking.")],
   [h("Option C: agent."), p("It changes the booking for the customer."), p("**Fast, but a wrong change must be caught.**")],
   [h("The awkward case."), p("The new date clashes with another booking."), p("**Who notices?**")],
   [h("The judgement."), p("Chatbot for questions. A person checks the change."), p("Which would you pick?"), END]],
  li="""Manual work, chatbot or agent?

Imagine a customer asks to change a booking date. I would score each option on three things: is it fast, is it correct, and can you check it easily. A person is slow but easy to check, a chatbot is fast but cannot change the booking, and an agent changes it for the customer, so a wrong change has to be caught.

The awkward case is a new date that clashes with another booking. Someone has to notice, and that is the step I would keep with a person.

This is a thought experiment with no test behind it, so it shows how to compare options and not which one wins.

Which would you pick?""",
  alt="Manual work, chatbot and agent compared on speed, correctness and checking for a booking change"),
]
QUOTES = [
 dict(key='quote08', day=14, due='2027-01-03', file='Quote_08_The_Best_Question_Is_One_You_Can_Check',
  text="**The best question is the one you can check.** Ask for the source sentence, not a confident answer.",
  li="""The best question is the one you can check.

Instead of asking whether a deadline is right, ask for the sentence it came from. A question with a visible source takes seconds to verify, and a confident answer without one takes much longer.

This is a habit from the worked examples so far, which used made up adverts, parcels and trips, not a test result.

Should the next worked example be about subscriptions or lost screenshots?""",
  alt="The best question is the one you can check. Ask for the source sentence, not a confident answer."),
]
if __name__ == "__main__":
    used = set(open(f'{ROOT}/photos/USED.md').read().split())
    pool = [f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used and f not in ('photo_026.jpg','photo_146.jpg','photo_122.jpg','photo_278.jpg')]
    random.shuffle(pool); newused = []
    from PIL import Image
    for P in POSTS:
        ph = pool.pop(); newused.append(ph)
        d = f"{ROOT}/post{P['n']}"; os.makedirs(d, exist_ok=True)
        for _f in os.listdir(d):
            if _f.endswith('.png'): os.remove(f'{d}/{_f}')
        tmp = f"{d}/{P['name']}_tmp.pdf"
        build_photo(tmp, P['name'], P['slides'], P['pal'], f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm','-png','-r','72',tmp,f"{d}/{P['name']}_Slide"], check=True); os.remove(tmp)
        pngs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        ims = [Image.open(f'{d}/{f}').convert('RGB') for f in pngs]
        ims[0].save(f"{ROOT}/pdf/{P['pdf']}.pdf", save_all=True, append_images=ims[1:], resolution=72)
        open(f"{ROOT}/_texts/Post_{P['n']}_LinkedIn_Caption.txt",'w').write(P['li'])
        print(P['n'], P['day'], P['pal'], ph, len(pngs), flush=True)
    with open(f'{ROOT}/photos/USED.md','a') as f:
        for ph in newused: f.write(ph+'\n')
    for Q in QUOTES:
        out = f"{ROOT}/quotes/{Q['file']}"
        CL.quote_card(out+'.pdf', Q['file'], Q['text'], size=100)
        subprocess.run(['pdftoppm','-png','-r','72','-singlefile',out+'.pdf',out], check=True); os.remove(out+'.pdf')
        open(f"{ROOT}/quotes/Quote_08_LinkedIn_Caption.txt",'w').write(Q['li']); print(Q['key'], flush=True)

POSTS.append(dict(n=49, day=11, pal='violet', name='Post49_Should_A_Chatbot_Ever_Say_I_Do_Not_Know', pdf='honest-gap', due='2026-12-31',
  slides=[cov("Should a chatbot ever say \u201cI do not know\u201d?", "Three answers to one awkward question"),
   [h("The situation."), p("**Thought experiment.** A customer asks a shop chatbot if a jacket is waterproof."), p("The product page does not say.")],
   [h("Answer 1, a confident guess."), p("Yes, it is waterproof."), p("**It sounds helpful and may be wrong.**")],
   [h("Answer 2, a flat refusal."), p("I cannot help with that."), p("**It is honest, but the customer is stuck.**")],
   [h("Answer 3, an honest gap."), p("The page does not say. A colleague will reply by 5 pm today."), p("**It is honest and gives a next step.**")],
   [h("The exception."), p("A checkable answer, such as opening hours, should be given straight away."), p("**Only real gaps need the honest line.**")],
   [h("The rule."), p("**Name the gap, then say what happens next.**"), p("Would you trust a bot more after \u201cI do not know\u201d?"), ("For enquiries connect@abyanhammad.com", 30, True)]],
  li="", alt=""))
