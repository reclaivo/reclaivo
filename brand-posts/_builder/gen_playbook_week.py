"""Playbook week (21 to 29 Dec 2026): Day 1 to 9 content. Replaces the old plan (Abyan, 21 Dec 2026).
Run: python3 gen_playbook_week.py   (builds slides, PDFs, quote images, captions into _texts and quotes)"""
import sys, os, subprocess, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photocards import *
import cardlib as CL
import gen_lesson_samples as G
EM = G.EM; h = G.h; p = G.p; cov = G.cov
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)

POSTS = [
 dict(n=37, day=1, pal='violet', name='Post37_Would_You_Let_AI_Approve_A_Refund', pdf='refund-decision', due='2026-12-21',
  slides=[cov("Would you let AI approve a refund?", "A fictional late parcel, 3 decisions"),
   [h("The situation."), p("**Fictional example.** A parcel is 3 days late."), p("The customer wants a refund."), p("Tracking says: out for delivery.")],
   [h("Decision 1: find the order."), p("**Safe for AI.** It looks up the order and the details."), p("A wrong match is easy to spot.")],
   [h("Decision 2: draft the update."), p("**Safe with a check.** AI writes a clear message."), p("A person reads it before it goes out.")],
   [h("Decision 3: approve the money."), p("**Keep this with a person.**"), p("Someone checks the delivery status and the shop policy first.")],
   [h("The exception."), p("What if the parcel arrives while the request is open? **Test that first.**"), p("Which decision would you leave to a person?"), (EM, 30, True)]],
  li="""Would you let AI approve a refund?

Imagine a parcel is 3 days late. The customer wants their money back. The tracking page says it is out for delivery.

I would let the assistant find the order and draft a clear update. I would want somebody to check the delivery status and the shop policy before approving a refund, because that step moves money.

The part I would test first is what happens if the parcel arrives while the request is still open.

Which decision would you leave to a person?""",
  alt="Fictional late parcel refund: find the order, draft the update, approve the money"),
 dict(n=38, day=2, pal='blue', name='Post38_Three_Job_Adverts_Which_Deadline_Comes_First', pdf='job-adverts', due='2026-12-22',
  slides=[cov("Which of these three jobs closes first?", "A fictional check with a trap"),
   [h("The input."), p("**Fictional extracts.**"), p("A closes 12 May."), p("B says interviews start 8 May."), p("C closes 10 May.")],
   [h("The answer."), p("**C closes first, on 10 May.**"), p("B has no known closing date. An interview date is not a deadline.")],
   [h("The evidence."), p("Put the **source sentence** beside each date."), p("If a date has no sentence behind it, it is a guess.")],
   [h("Same mistake in support."), p("A promised **update** date is not a promised **delivery** date."), p("Check which one the sentence says.")],
   [h("Use this."), p("Quote the source sentence beside each date. Leave missing deadlines blank."), p("What feels most repetitive?"), (EM, 30, True)]],
  li="""Which of these three jobs closes first?

An interview date can look like an application deadline in a tidy spreadsheet. Here is a three row check I would use before relying on an AI summary.

Fictional extracts: A closes 12 May. B says interviews start 8 May. C closes 10 May. The earliest known closing date is C, on 10 May. B has no known closing date, because an interview date is not a deadline.

The same mistake happens in support. A promised update date is different from a promised delivery date.

My instruction would be: quote the source sentence beside each date, and leave missing deadlines blank.

This is a worked example with made up adverts, so it shows the check and not how any tool performs.

Which part of applying feels most repetitive to you?""",
  alt="Three fictional job extracts with closing dates and an interview date that is not a deadline"),
 dict(n=39, day=3, pal='lime', name='Post39_Two_People_Want_The_Last_Appointment', pdf='last-appointment', due='2026-12-23',
  slides=[cov("Two people want the last appointment.", "Instant confirmation or check again?"),
   [h("Same task."), p("**Fictional barber.** One slot left at 4 pm."), p("Two customers ask within the same minute.")],
   [h("The criteria."), p("Is the customer told the truth?"), p("Is anyone double booked?"), p("What happens to the second request?")],
   [h("Option A: confirm instantly."), p("Both customers get a yes."), p("**One of them arrives to find the chair taken.**")],
   [h("Option B: check again."), p("The first request gets the slot."), p("The second hears no, or joins a waiting list. **A few seconds slower, but true.**")],
   [h("The awkward case."), p("A cancellation opens a slot. Who is offered it first?"), p("Would you take a waiting list or a callback?"), (EM, 30, True)]],
  li="""Two people want the last appointment.

Imagine a fictional barber with one slot left at 4 pm. Two customers ask within the same minute. A booking tool that confirms instantly gives both of them a yes, and one of them arrives to find the chair taken.

Checking availability again before confirming is a few seconds slower, but it tells the second customer the truth. A waiting list or a callback then gives them a next step.

This is a thought experiment, not a test of any product. The awkward case is a cancellation: who is offered the slot first, and who confirms it?

Would you take a waiting list or a callback?""",
  alt="Fictional barber with one slot left, comparing instant confirmation with checking again"),
 dict(n=40, day=6, pal='violet', name='Post40_Can_An_AI_Agent_Organise_An_Entire_Holiday', pdf='holiday-agent', due='2026-12-26',
  slides=[cov("Can an AI agent organise an entire holiday?", "A fictional trip, one timing check"),
   [h("The trip."), p("**Fictional trip.** Land at 22:10."), p("Last train at 22:40."), p("Hotel desk closes at midnight.")],
   [h("The brief."), p("Two travellers, hand luggage, public transport and a hotel with a fixed check in time."), p("**Ask it to plan only.**")],
   [h("The timeline."), p("Allow 20 minutes to leave the terminal."), p("Allow 15 minutes to reach the platform.")],
   [h("The conflict."), p("Arrival at the platform: **22:45.**"), p("The proposed connection misses by 5 minutes, even with an on time flight.")],
   [h("The backup."), p("Does a later coach exist? Can the hotel confirm late check in?"), p("**Mark both unknown until verified.**")],
   [h("Copy this instruction."), p("For each connection, list arrival time, transfer time, departure time, source and fallback. Flag missing details.")],
   [h("The check."), p("Which detail would you verify before paying?"), p("Next up: a delayed flight."), (EM, 30, True)]],
  li="""The itinerary looks fine until you notice the last train.

Imagine landing at 22:10 with a hotel desk that closes at midnight. The last train leaves at 22:40. Add 20 minutes to leave the terminal and 15 to reach the platform, and you arrive at 22:45, 5 minutes late, even with an on time flight.

This is a worked example with made up times. It proves the timing conflict, not that a particular AI model would miss it. My check for any AI itinerary is to ask it to list the arrival time, transfer time, departure time, source and fallback for each connection, and to flag anything missing.

What would you ask the agent to check before you agreed to the trip?""",
  alt="Fictional holiday timeline: landing at 22:10, platform at 22:45, last train at 22:40"),
 dict(n=41, day=7, pal='blue', name='Post41_Why_Ask_For_My_Order_Number_Twice', pdf='order-number-twice', due='2026-12-27',
  slides=[cov("Why ask for my order number twice?", "A fictional handover, before and after"),
   [h("Before."), p("**Fictional returns chat.**"), p("Bot: What is your order number?"), p("Customer: 48213."), p("Agent: Your order number?")],
   [h("What went wrong."), p("The number never travelled with the request."), p("**The customer had to say it twice.**")],
   [h("After."), p("Bot: Passing you on, with your order number and reason."), p("Agent: I can see order 48213. Shall I start the refund?")],
   [h("What must travel."), p("**The order number.**"), p("What the customer asked."), p("What was already tried."), p("Anything promised.")],
   [h("The check."), p("Fix the handover before changing the chatbot."), p("What is the most annoying thing to repeat to support?"), (EM, 30, True)]],
  li="""Why does a chatbot ask for your order number, then a person asks for it again?

In this fictional returns chat, the customer types the number, the bot passes them to a colleague, and the colleague asks for the number again. The details did not travel with the request.

The fix is a handover that carries the order number, what the customer asked, what has been tried and anything already promised. I would fix that before changing the chatbot, because a smarter bot still fails if the person receiving the chat starts from zero.

This is a made up example, so it shows a design idea and not how any company handles chats.

What is the most annoying thing you have had to repeat to support?""",
  alt="Fictional chat to person handover before and after, with the order number carried across"),
 dict(n=42, day=8, pal='lime', name='Post42_Would_This_Itinerary_Survive_A_Delay', pdf='itinerary-delay', due='2026-12-28',
  slides=[cov("Would this itinerary survive a delay?", "A fictional plan, two delays"),
   [h("The plan."), p("**Fictional trip.** Flight lands at 21:00."), p("Last train at 22:40."), p("Hotel desk closes at midnight.")],
   [h("As written."), p("100 minutes between landing and the train."), p("**It looks safe.**")],
   [h("With the transfer."), p("Add 35 minutes to leave the airport and reach the platform."), p("**The real buffer is 65 minutes.**")],
   [h("Add a delay."), p("60 minutes late: **5 minutes to spare.**"), p("90 minutes late: **the last train has gone.**")],
   [h("The judgement."), p("A plan needs a fallback, not just a time. Ask for the next coach, a taxi and late check in."), p("Would you risk the connection?"), (EM, 30, True)]],
  li="""Would this itinerary survive a delay?

A fictional plan says the flight lands at 21:00 and the last train leaves at 22:40. That looks like 100 minutes to spare. Add 35 minutes to leave the airport and reach the platform and the real buffer is 65 minutes. A 60 minute delay leaves 5 minutes. A 90 minute delay misses the train.

The missing detail was the transfer time. A plan that lists only a flight and a train is not a plan yet.

I would ask the assistant for a fallback for each step, such as the next coach, a taxi and a late check in, and mark each one as unknown until it is verified. This is a worked example with made up times, not a test of a specific tool.

Would you risk the connection?""",
  alt="Fictional itinerary with a 65 minute real buffer, tested against a 60 and a 90 minute delay"),
]
QUOTES = [
 dict(key='quote06', day=4, due='2026-12-24', file='Quote_06_Make_The_Next_Step_Obvious', pdf=None,
  text="**Make the next step obvious.** Swap apply for jobs for find the closing date for one role.",
  li="""Make the next step obvious.

If apply for jobs has sat on your list all week, try find the closing date for one role. A big task stays vague, and a small one can be finished today.

What is the smallest next step you could take today?""",
  alt="Make the next step obvious. Swap apply for jobs for find the closing date for one role."),
 dict(key='quote07', day=9, due='2026-12-29', file='Quote_07_A_Simpler_Form_Can_Beat_A_Smarter_Bot', pdf=None,
  text="**A simpler form can beat a smarter bot.** Remove one field before you automate the rest.",
  li="""A simpler form can beat a smarter bot.

Picture a fictional returns form that asks for the order number, then the chat asks for it again. I would remove the repeated field before building any automation, because a step that does not need to exist cannot break.

A bot can fill a form faster, but removing the step is cheaper and easier to check. This is an example, not a claim about a real company.

What question on a form annoys you most?""",
  alt="A simpler form can beat a smarter bot. Remove one field before you automate the rest."),
]

if __name__ == "__main__":
    used = set(open(f'{ROOT}/photos/USED.md').read().split())
    pool = [f for f in os.listdir(f'{ROOT}/photos') if f.startswith('photo_') and f.endswith('.jpg') and f not in used and f not in ('photo_026.jpg', 'photo_146.jpg', 'photo_122.jpg', 'photo_278.jpg')]
    random.shuffle(pool)
    REUSE={37:'photo_356.jpg',38:'photo_127.jpg',39:'photo_097.jpg',40:'photo_076.jpg',41:'photo_113.jpg',42:'photo_273.jpg'} if os.environ.get('REBUILD') else None
    newused = []
    os.makedirs(f'{ROOT}/pdf', exist_ok=True)
    for P in POSTS:
        if REUSE: ph = REUSE[P['n']]
        else: ph = pool.pop(); newused.append(ph)
        d = f"{ROOT}/post{P['n']}"; os.makedirs(d, exist_ok=True)
        for _f in os.listdir(d):
            if _f.endswith('.png'): os.remove(f'{d}/{_f}')
        tmp = f"{d}/{P['name']}_tmp.pdf"
        build_photo(tmp, P['name'], P['slides'], P['pal'], f'{ROOT}/photos/{ph}')
        subprocess.run(['pdftoppm', '-png', '-r', '72', tmp, f"{d}/{P['name']}_Slide"], check=True); os.remove(tmp)
        # one multi page LinkedIn PDF from the slide PNGs
        from PIL import Image
        pngs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        ims = [Image.open(f'{d}/{f}').convert('RGB') for f in pngs]
        ims[0].save(f"{ROOT}/pdf/{P['pdf']}.pdf", save_all=True, append_images=ims[1:], resolution=72)
        open(f"{ROOT}/_texts/Post_{P['n']}_LinkedIn_Caption.txt", 'w').write(P['li'])
        print(P['n'], P['day'], P['pal'], ph, len(pngs), flush=True)
    with open(f'{ROOT}/photos/USED.md', 'a') as f:
        for ph in newused: f.write(ph + '\n')
    for Q in ([] if REUSE else QUOTES):
        out = f"{ROOT}/quotes/{Q['file']}"
        CL.quote_card(out + '.pdf', Q['file'], Q['text'], size=100)
        subprocess.run(['pdftoppm', '-png', '-r', '72', '-singlefile', out + '.pdf', out], check=True)
        os.remove(out + '.pdf')
        open(f"{ROOT}/quotes/{Q['key'].replace('quote', 'Quote_')}_LinkedIn_Caption.txt", 'w').write(Q['li'])
        print(Q['key'], flush=True)
