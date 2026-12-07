import sys, re, os
sys.path.insert(0,'/home/claude/build')
from cardlib import build
OUT='/home/claude/out/batch1'
EM="For business enquiries: connect@abyanhammad.com"
def slides(s1, s2, s3):
    return [s1,s2,s3]
POSTS=[]

# ---------- POST 02
POSTS.append(dict(
 n="02", pal="blue", file="Fast_Replies_To_Enquiries_5_Minute_Odds", title="How small businesses can reply to enquiries faster",
 S=[
  [("**Reply to an enquiry within 5 minutes and the odds of qualifying that lead were 21 times higher than after 30.**",52,False),("The odds of even reaching them were 100 times higher. The study covered more than 15,000 leads.",44,False),("InsideSales.com and James Oldroyd, Lead Response Management Study, 2007",32,"i")],
  [("**Three steps to a fast reply.**",44,False),("**1. Instant acknowledgement.** An automatic email or text confirms the enquiry arrived and says when a person will reply.",44,False),("**2. Instant alert.** Get a message on your phone the moment a form is submitted.",44,False),("**3. Ready answers.** Save replies to your five most common questions.",44,False),("I would set up step 1 first.",44,False)],
  [("**This week, time your own reply.**",44,False),("Submit your own enquiry form from a phone and note how long it takes before anything comes back.",44,False),("Comment how long you think your average reply takes, or the tool where your enquiries land.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]],
 caption="""Reply to a new enquiry within 5 minutes and the odds of qualifying that lead were 21 times higher than if you waited 30. The study behind that looked at more than 15,000 leads. Here is how to see where your own business stands and what to do about it.

Start by measuring it. Take your last ten enquiries and write down two times, when each one arrived and when someone first replied. It is a ten minute job and the result can be a surprise. The average is your starting number.

Then look at where the delay happens. Is it overnight, is it while you are out on a job, or is it just that nobody owns the inbox. Each cause has a different fix. Overnight gaps need an automatic reply that sets a time. Busy days need an alert to your phone. Nobody owning it needs a name against it.

However, there is one catch. Speed alone does not win the customer. A quick reply that does not answer the question just starts a slower conversation. So the first message should say what happens next, and ideally ask one question that moves things forward.

The carousel covers three steps to a faster reply. I would start with the automatic acknowledgement because it is the quickest to set up, and it still works on the days you are away from your phone.

It is worth being honest about the evidence too. The figures come from sales leads analysed by a researcher using data from a software vendor, and they measure reaching and qualifying a lead, not winning the sale. The exact numbers will not match every business. The direction is what matters.

Comment with how long you think your average reply takes, or the tool where your enquiries land.

Sources: InsideSales.com and James Oldroyd, Lead Response Management Study (2007).

#SmallBusiness #Automation #CustomerService #SME #Admin""",
 thread=[
  (1,"Reply to a new enquiry within 5 minutes and the odds of qualifying that lead were 21 times higher than waiting 30. The study covered more than 15,000 leads.\n\nHere is how to speed up your own replies. A thread."),
  (0,"Measure first. Take your last ten enquiries and note when each arrived and when someone first replied.\n\nIt takes ten minutes and gives you a starting number."),
  (0,"Then find where the delay happens: overnight, while you are out on jobs, or because nobody owns the inbox. Each cause needs a different fix."),
  (2,"Three steps to a fast reply: an instant automatic acknowledgement, an instant alert to your phone when a form arrives, and saved answers to your five most common questions."),
  (0,"Overnight gaps need an automatic reply that says when a person will respond. Busy days need a phone alert. Nobody owning the inbox needs one name against it."),
  (0,"One catch. A quick reply that does not answer the question just starts a slower conversation.\n\nSay what happens next and ask one question that moves things forward."),
  (3,"Evidence note: this is sales lead data from a software vendor, analysed by a researcher. It measures reaching and qualifying leads, not sales. I would treat it as a direction.\n\nComment how long you think your average reply takes."),
 ],
 sources="Source: InsideSales.com and James Oldroyd, Lead Response Management Study (2007)."))

# ---------- POST 03
POSTS.append(dict(
 n="03", pal="lime", file="UK_Late_Payments_86_Hours_Lost_Per_Business", title="How UK small businesses can get paid on time",
 S=[
  [("**Late payments take about 86 hours a year from each UK business they hit.**",52,False),("Over 1.5 million businesses, 28% of the total, are affected each year. At any moment they are owed an estimated **£26 billion**.",44,False),("Department for Business and Trade, Late payments research, July 2025",32,"i")],
  [("**Three steps to get paid on time.**",44,False),("**1. Invoice the same day.** Send it when the work is done, not at the end of the month.",44,False),("**2. Automate reminders.** Many accounting tools can send one before the due date and another after it.",44,False),("**3. Know your rights.** UK interest on late business debts is 8% plus the Bank of England base rate, unless your contract says otherwise.",44,False),("I would switch on step 2 first.",44,False)],
  [("**This week, check your overdue invoices.**",44,False),("List every unpaid invoice past its due date and note how long each has been outstanding. Start with the oldest.",44,False),("Comment the tool you use to send invoices and whether it sends reminders.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]],
 caption="""Late payments cost the UK economy almost £11bn a year, and each business that gets hit loses about 86 hours of staff time to them. That comes from the Department for Business and Trade research published in July 2025. Here is how to put a number on it for your own business and what usually helps.

Start with your own chasing. Count the invoices you chased last month and allow five minutes for each email or call. Add it up and multiply by twelve. That is your own version of the 86 hours.

Then look at the front end. Late payment often starts before the invoice exists, in a vague agreement. Put the payment terms in writing before the work starts, with a clear due date. A customer cannot be late against a date nobody set.

Next make it easy to pay. Put a payment link on the invoice so the customer does not have to hunt for your bank details. Small change, one less excuse.

However, there is one catch. Automatic reminders only work when the invoice data is right. A wrong amount or a wrong email address just sends a wrong reminder faster. Check the details once before you switch anything on.

The carousel covers three steps and I would turn reminders on first. I would send the first one a few days before the due date rather than after, because it reads as helpful and not as chasing.

For the evidence, the research was done by London Economics for the government and built from a survey plus modelling, so treat the figures as estimates. The interest of 8% plus base rate applies to business to business debts unless your contract sets a different rate.

Comment with the tool you use to send your invoices and whether it sends reminders.

Sources: Department for Business and Trade, Late payments research: impact on the UK economy (July 2025). GOV.UK, Charging interest on commercial debt.

#SmallBusiness #LatePayments #Invoicing #SME #UKBusiness""",
 thread=[
  (1,"Late payments take about 86 hours a year from each UK business they hit. Over 1.5 million businesses, 28% of the total, are affected every year.\n\nHere is how to get paid on time. A thread."),
  (0,"Put your own number on it. Count last month's chased invoices, allow five minutes for each email or call, and multiply by twelve."),
  (0,"Late payment often starts before the invoice. Put payment terms in writing before the work starts, with a clear due date.\n\nA customer cannot be late against a date nobody set."),
  (2,"Three steps: invoice the same day the work is done, automate reminders before and after the due date, and know your rights on interest."),
  (0,"Put a payment link on every invoice so the customer does not have to hunt for your bank details."),
  (0,"One catch. Automatic reminders only work if the invoice data is right. A wrong amount or email address just sends a wrong reminder faster.\n\nCheck once before switching anything on."),
  (3,"In the UK, interest on late business to business debts is 8% plus the Bank of England base rate, unless your contract says otherwise.\n\nI would send the first reminder before the due date.\n\nComment the tool you use to send invoices."),
 ],
 sources="Sources: Department for Business and Trade, Late payments research (July 2025). GOV.UK, Charging interest on commercial debt."))

# ---------- POST 04
POSTS.append(dict(
 n="04", pal="violet", file="Text_Reminders_Cut_Missed_Appointments_By_A_Quarter", title="How small businesses can cut missed appointments with reminders",
 S=[
  [("**People sent a digital reminder were 25% less likely to miss a clinic appointment.**",52,False),("In the review, 15% missed after a reminder, against 21% with none. The evidence is from clinics, and the idea carries over to any business that books time.",44,False),("BMJ Open, Using digital notifications to improve attendance in clinic, 2016",32,"i")],
  [("**Three messages to send.**",44,False),("**1. Confirmation.** Send it the moment someone books, with the date, time and place.",44,False),("**2. Reminder.** Send a text a day or two before the appointment.",44,False),("**3. Easy change.** Add a link to reschedule or cancel, so a change of plan is not a no show.",44,False),("I would start with the reminder text, because it is what the review measured.",44,False)],
  [("**This week, count your no shows.**",44,False),("Look back over the last month and count the missed and late cancelled appointments.",44,False),("Comment the booking tool you use, or whether you send reminders at all.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]],
 caption="""Text reminders cut missed clinic appointments by a quarter in a review of the evidence. 15% of people missed an appointment after a reminder, compared with 21% who got none. Here is how to put that to use if you take bookings.

First work out what a missed slot costs you. Take your usual price for the job or session and multiply it by the number you lost last month. That is the figure to beat, and it tells you how much effort a fix deserves.

Next, you may not need to phone anyone. A Cochrane review found that text message reminders increased attendance compared with no reminder, and had the same impact as phone call reminders. A text takes seconds, a call takes minutes.

The BMJ Open review also concluded that sending more than one notification could improve attendance further. So a confirmation at booking plus a reminder before the day may do more than either alone. I would keep it to two or three messages so it never feels like spam.

However, there is one catch. All of this evidence comes from healthcare, and the Cochrane authors rated the quality as low to moderate. A salon or a tradesperson is a different setting, so test it yourself for a month and compare your no show count.

The carousel covers the three messages to send. I would start with the reminder text, because it is the one thing the research actually measured.

Comment with the booking tool you use, or whether you send reminders at all.

Sources: BMJ Open (2016), Using digital notifications to improve attendance in clinic: systematic review and meta analysis. Cochrane Review, Mobile phone messaging reminders for attendance at healthcare appointments.

#SmallBusiness #Automation #Bookings #SME #Admin""",
 thread=[
  (1,"Text reminders cut missed clinic appointments by a quarter in a review of the evidence. 15% missed after a reminder, against 21% with none.\n\nHere is how to use it if you take bookings. A thread."),
  (0,"First cost a missed slot. Take your usual price for the job or session and multiply it by the number you lost last month. That is the figure to beat."),
  (0,"You may not need to phone anyone. A Cochrane review found text reminders increased attendance compared with no reminder, and had the same impact as phone call reminders."),
  (2,"Three messages to send: a confirmation when someone books, a reminder a day or two before, and a link to reschedule or cancel so a change of plan is not a no show."),
  (0,"The BMJ Open review also found that sending more than one notification could improve attendance further.\n\nI would keep it to two or three so it never feels like spam."),
  (0,"One catch. This evidence comes from healthcare and the Cochrane authors rated it low to moderate quality.\n\nTest it for a month in your own business and compare the no show count."),
  (3,"This week, count last month's no shows.\n\nComment the booking tool you use, or whether you send reminders at all."),
 ],
 sources="Sources: BMJ Open (2016), Using digital notifications to improve attendance in clinic. Cochrane Review, Mobile phone messaging reminders for attendance at healthcare appointments."))

# ---------- POST 05
POSTS.append(dict(
 n="05", pal="blue", file="Spreadsheet_Errors_91_Percent_Of_Audited_Sheets", title="How small businesses can cut spreadsheet errors",
 S=[
  [("**In audits since 1997, 91% of the business spreadsheets checked contained errors.**",52,False),("That was 49 of 54 sheets. In audits that measured cells, between 0.4% and 2.5% of cells had a mistake.",44,False),("Raymond Panko, Spreadsheet Errors: What We Know, University of Hawaii",32,"i")],
  [("**Four habits that cut errors.**",44,False),("**1. One master sheet.** Keep each fact in one place and let other sheets read from it.",44,False),("**2. Dropdowns.** Limit a cell to a list of allowed values so typos cannot get in.",44,False),("**3. Locked formulas.** Protect formula cells so nobody types over them.",44,False),("**4. A second pair of eyes.** Ask someone to check the totals against a source.",44,False),("I would start with the master sheet.",44,False)],
  [("**This week, audit one sheet.**",44,False),("Pick the spreadsheet you rely on most. Check three totals by hand against the original records.",44,False),("Comment the spreadsheet your business depends on most, such as quotes, stock or customers.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]],
 caption="""In audits of 54 business spreadsheets carried out since 1997, 91% contained errors. That is from research by Raymond Panko at the University of Hawaii. It sounds extreme, and it is a small sample, but the reason behind it is simple and worth understanding.

Errors build up with size. In the audits that measured it, between 0.4% and 2.5% of cells had a mistake. At 1% a sheet with 1,000 cells would be expected to hold about ten mistakes, and that is only an example. Add more rows and the problem grows with them. So the question is rarely whether a mistake exists, it is whether it matters.

The practical fix is to type less. Every time a figure is typed again that is another chance for a slip, so one master copy that everything else reads from removes whole categories of mistake.

Then add a check you can see. Put a cell that adds the total a second way and shows a warning if the two do not match. It takes a couple of minutes and catches the silly ones.

However, there is one catch. Dropdowns and locks stop typing slips, but they do not stop a formula that was built wrongly in the first place. That needs a person checking it, ideally someone who did not build it.

The carousel covers four habits and I would begin with the master sheet. It is the one that tackles the problem at the source.

On the evidence, the audits are small and some are older, so please treat 91% as a warning and not a forecast for your own sheet.

Comment with the spreadsheet your business depends on most, whether quotes, stock or customers.

Sources: Raymond Panko, University of Hawaii, Spreadsheet Errors: What We Know. What We Think We Can Do. (arXiv 0802.3457).

#SmallBusiness #Spreadsheets #Operations #SME #Admin""",
 thread=[
  (1,"In audits since 1997, 91% of the business spreadsheets checked contained errors. That was 49 of 54 sheets.\n\nHere is how to cut errors in the sheets you rely on. A thread."),
  (0,"Errors build up with size. In audits that measured cells, between 0.4% and 2.5% of cells had a mistake.\n\nAt 1%, a sheet with 1,000 cells would hold about ten mistakes. That is only an example."),
  (0,"The practical fix is to type less. Every time a figure is typed again that is another chance for a slip."),
  (2,"Four habits: one master sheet, dropdowns for allowed values, locked formula cells, and a second person checking the totals against a source."),
  (0,"Add a check you can see. A cell that adds the total a second way and warns you if the two do not match takes a couple of minutes to set up."),
  (0,"One catch. Dropdowns and locks stop typing slips. They do not stop a formula that was built wrongly.\n\nThat needs a person checking it, ideally someone who did not build it."),
  (3,"The audits are small and some are older, so I would treat 91% as a warning and not a forecast for your sheet.\n\nComment the spreadsheet your business depends on most."),
 ],
 sources="Source: Raymond Panko, University of Hawaii, Spreadsheet Errors: What We Know. What We Think We Can Do. (arXiv 0802.3457)."))

# ---------- POST 06
POSTS.append(dict(
 n="06", pal="lime", file="Online_Reviews_97_Percent_Of_Consumers_Read_Them", title="How small businesses can get more customer reviews",
 S=[
  [("**97% of consumers read online reviews when choosing a local business.**",52,False),("41% said they always do, up from 29% a year earlier.",44,False),("BrightLocal, Local Consumer Review Survey, February 2026, 1,002 US adults",32,"i")],
  [("**Three steps to a steady flow of reviews.**",44,False),("**1. Ask every customer.** Send the same request to everyone, not only the ones who seem happy.",44,False),("**2. Ask at the right moment.** Send it the day the job is finished, while it is fresh.",44,False),("**3. Make it one tap.** Include the direct link to your review page.",44,False),("I would automate step 2, so the request goes out without anyone remembering.",44,False)],
  [("**This week, find your review link.**",44,False),("Open your business profile on the review site your customers use and copy the direct link for leaving a review.",44,False),("Comment which review site your customers use most.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]],
 caption="""97% of consumers read online reviews when they look at local businesses, and 41% say they always do. That is BrightLocal's 2026 survey of 1,002 US adults. If reviews decide who gets the call, the next question is how to get more of them without it taking over your week.

Start with how people use them. In the same survey 85% said they were more likely to use a business after reading positive reviews, and 77% said negative ones put them off. So reviews work in both directions, which is why a steady flow matters more than a single burst.

Then think about the bar. 31% said they would only use a business rated 4.5 stars or higher, up from 17% the year before. That is a lot of people filtering before they read a word. So the aim is a healthy average, and asking everyone gives a truer picture than asking only the people you expect to be happy.

Replying matters too. The survey summary notes that people expect replies, so a short polite answer to each review is worth the two minutes.

However, there is one catch. A flood of reviews in one week looks odd and goes stale quickly, because people also want recent ones. A steady trickle beats a burst. That is the reason I would automate the request so it goes out after every job.

The carousel covers three steps. This post covers what the numbers say about why it is worth the effort.

On the evidence, this is a survey of US adults, so other markets may differ, and it reports what people say they do and not what they actually do.

Comment with the review site your customers use most.

Sources: BrightLocal, Local Consumer Review Survey 2026 (February 2026). PinMeto, Review survey 2026: 85% act on reviews, recency decides.

#SmallBusiness #Reviews #CustomerExperience #SME #Marketing""",
 thread=[
  (1,"97% of consumers read online reviews when choosing a local business. 41% say they always do, up from 29% a year earlier.\n\nHere is how to get more reviews without it taking over your week. A thread."),
  (0,"Reviews work in both directions. In the same survey 85% were more likely to use a business after positive reviews, and 77% were put off by negative ones."),
  (0,"The bar is rising. 31% said they would only use a business rated 4.5 stars or higher, up from 17% the year before."),
  (2,"Three steps: ask every customer, ask the day the job is finished, and include the direct link to your review page so it takes one tap."),
  (0,"Ask everyone. It gives a truer picture than asking only the people you expect to be happy."),
  (0,"One catch. A flood of reviews in one week looks odd and goes stale, because people also want recent ones. A steady trickle beats a burst."),
  (3,"This is a survey of US adults and reports what people say they do, so other markets may differ.\n\nI would automate the request so it goes out after every job. Comment which review site your customers use most."),
 ],
 sources="Sources: BrightLocal, Local Consumer Review Survey 2026. PinMeto, Review survey 2026: 85% act on reviews, recency decides."))

# ---------- rules check
bad=[]
def chk(label,t):
    if re.search(r"[-–—]",t): bad.append((label,"dash",re.findall(r".{12}[-–—].{12}",t)))
    if re.search(r"\b\w+n't\b|'ve\b|'ll\b|'re\b|'m\b|'d\b|\b(it|that|there|here|what|who|he|she|let)'s\b",t,re.I): bad.append((label,"contraction",re.findall(r".{12}(?:n't|'ve|'ll|'re|'m\b|'d\b).{8}",t)))
    if re.search(r"my take|\bfree\b|lesson|reclaivo|follow me",t,re.I): bad.append((label,"banned"))
for p in POSTS:
    for i,s in enumerate(p['S'],1):
        for para in s: chk(f"{p['n']} slide{i}",para[0].replace("**",""))
    chk(p['n']+" caption",p['caption'])
    N=len(p['thread'])
    for k,(img,t) in enumerate(p['thread'],1):
        full=t+f"\n\n{k}/{N}"
        if len(full)>=280: bad.append((p['n'],f"tweet {k} len {len(full)}"))
        chk(f"{p['n']} tweet{k}",t)
    chk(p['n']+" src",p['sources'])
print("PROBLEMS:",bad)

# ---------- write files
for p in POSTS:
    n=p['n']; base=f"Post_{n}_"
    pdf=f"{OUT}/{p['file']}.pdf"
    build(pdf,p['title'],p['S'],p['pal'])
    open(f"{OUT}/{base}LinkedIn_Caption_{p['file']}.txt","w").write(p['caption']+"\n")
    N=len(p['thread'])
    lines=[f"POST {n}: X THREAD ({N} posts, each under 280 characters)","Attach the slide shown in brackets as an image on that post.",""]
    for k,(img,t) in enumerate(p['thread'],1):
        tag=f"[image: Slide {img}]" if img else "[no image]"
        lines+= [f"=== {k}/{N} {tag}",t,"",f"{k}/{N}",""]
    lines+=["=== OPTIONAL SOURCES REPLY",p['sources'],""]
    open(f"{OUT}/{base}X_Thread_{p['file']}.txt","w").write("\n".join(lines))
print("done")
