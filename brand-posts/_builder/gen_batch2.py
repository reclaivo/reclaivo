# Posts 07 to 11. Run from anywhere: python3 gen_batch2.py
import os, re, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cardlib import build
ROOT = os.path.dirname(HERE)
EM = "For enquiries: connect@abyanhammad.com"
def h(t): return ("**" + t + "**", 44, False)
def p(t): return (t, 44, False)
def cover(t): return ("**" + t + "**", 52, False)
def src(t): return (t, 32, "i")
em = (EM, 32, True)
POSTS = []

# 07 violet
POSTS.append(dict(n="07", pal="violet", file="Cash_Buffer_27_Days",
 title="How many days of cash your business is holding",
 S=[
  [cover("The median small business in a US study held 27 days of cash."),
   p("That is how long it could keep paying its usual bills if no more money came in. One in four had 13 days or fewer."),
   src("JPMorgan Chase Institute, Cash is King, 2016. 597,000 US small businesses.")],
  [h("Work out your own number."),
   p("**1.** Add up all the money that left your account in the last 90 days."),
   p("**2.** Divide by 90. That is your average day."),
   p("**3.** Divide your usual bank balance by that figure."),
   p("The answer is your cash buffer in days.")],
  [h("Where to start."),
   p("Write the number at the top of a page and check it on the same date each month."),
   p("Comment how many days you guessed before working it out."),
   src("JPMorgan Chase Institute, Cash is King: Flows, Balances, and Buffer Days, September 2016."),
   em]],
 caption="""Profit on paper does not pay the rent, so it helps to know how many days your business could keep going if the money stopped coming in. It is easy to know the bank balance and never turn it into days. The JPMorgan Chase Institute did this for 597,000 US small businesses and the median one held 27 days of cash in reserve.

The spread between trades is the useful part. In the same study the median restaurant had 16 days and the median real estate business had 47. So a figure that is comfortable in one line of work can be thin in another, and your own pattern of bills matters more than the headline.

Once you have your number, look at what moves it. Money owed to you is the first place. An invoice sent two weeks late is two weeks you are funding the customer. Regular costs are the second. List every monthly payment and cancel the ones nobody can explain. Small ones count too, they add up quietly.

I would set one floor, say a number of days you do not want to drop under, and decide in advance what happens if you do. Maybe you chase the oldest invoices that morning. Maybe a purchase waits a month. Deciding it on a calm day is much easier than deciding it on a bad one.

A fair warning on the evidence. The data comes from accounts at one bank, it covers February to October 2015 and it is American. Treat 27 as a point of comparison and not as a target. A seasonal business also needs to check its quiet months separately, because an average can hide them.

Comment with your trade and the one cost that catches you out most often.

Source: JPMorgan Chase Institute, Cash is King: Flows, Balances, and Buffer Days (September 2016).

#SmallBusiness #CashFlow #BusinessFinance #BusinessOperations #Bookkeeping""",
 alt=["Slide 1: the median small business in a US study held 27 days of cash",
      "Slide 2: three steps to work out your own cash buffer in days",
      "Slide 3: check the number on the same date each month"],
 nums=[("27 median cash buffer days; sample of 597,000 US small businesses","JPMorgan Chase Institute, Cash is King (September 2016)",["https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/insight-cash-is-king","https://www.jpmorganchase.com/institute/news-events/financial-health-of-usa-small-businesses-new-data","https://lonelyentrepreneur.com/founder-cash-buffer-days/"]),
       ("25% hold 13 days or fewer; restaurants 16; real estate 47; data February to October 2015","same report",["https://www.jpmorganchase.com/content/dam/jpmc/jpmorgan-chase-and-co/institute/pdf/jpmc-institute-small-business-report.pdf","https://lonelyentrepreneur.com/founder-cash-buffer-days/"])]))

# 08 blue
POSTS.append(dict(n="08", pal="blue", file="Onboarding_Only_12_Percent",
 title="A better first month for new starters",
 S=[
  [cover("Only 12% of employees strongly agree their employer does a great job of onboarding new people."),
   p("A small team can do better than that with a page of notes and some time set aside."),
   src("Gallup, Why the Onboarding Experience Is Key for Retention, 2018")],
  [h("One page for week one."),
   p("**Day one.** Logins ready, a desk or kit ready, one named person to ask."),
   p("**Day two.** Show one real task from start to finish."),
   p("**Day three.** They do it while you watch."),
   p("**Day five.** Twenty minutes to ask what was unclear."),
   p("Then fix the page for next time.")],
  [h("Where to start."),
   p("Ask the last person who joined what they had to work out alone. Write those answers down first."),
   p("Comment the one thing nobody told you in a first week."),
   src("Gallup, Why the Onboarding Experience Is Key for Retention, 2018. Gallup perspective paper on onboarding new employees, 2019."),
   em]],
 caption="""A new starter learns how your business really works in the first few weeks, whether anyone planned it or not. If nobody plans it they learn from guesswork and from whoever happens to be nearby. Gallup reports that only 12% of employees strongly agree their organisation does a great job of onboarding, so there is plenty of room here.

The person who matters most is the manager, which in a small firm often means you. Gallup also found that when managers take an active role, employees are 3.4 times as likely to strongly agree their onboarding was exceptional. That does not need a training department. It needs you in the diary.

So book the time before they arrive. Half an hour at the start of day one, ten minutes at the end of each day that week, and a longer chat at the end of the month. Put them in the calendar with a reminder. Otherwise the first urgent job eats them, and it usually does.

Then be clear about what good looks like. Pick three tasks they should be able to do alone by day thirty and tell them which three. A list like that is kinder than a general welcome, because they can see how they are getting on.

I would also keep a running note of every question they ask. Same question twice from two different people means the process is missing a line, so add it.

Bear in mind what this evidence is. These are survey answers about how people felt, the pages I used do not give a sample size, and the link with managers does not prove that one causes the other.

Comment with how long it usually takes a new person in your business to work on their own.

Sources: Gallup, Why the Onboarding Experience Is Key for Retention (2018). Gallup perspective paper on onboarding new employees (2019).

#SmallBusiness #Onboarding #Hiring #TeamManagement #BusinessOperations""",
 alt=["Slide 1: only 12% of employees strongly agree their employer onboards new people well",
      "Slide 2: a one page plan for the first week",
      "Slide 3: ask your last new joiner what they had to work out alone"],
 nums=[("12% strongly agree their organisation does a great job of onboarding","Gallup (2018)",["https://www.gallup.com/workplace/235121/why-onboarding-experience-key-retention.aspx","https://www.gallup.com/workplace/389408/employee-journey-hands-guide.aspx","https://www.devlinpeck.com/content/employee-onboarding-statistics"]),
       ("3.4 times as likely when managers take an active role","Gallup perspective paper (2019)",["https://acrip.co/contenidos-acrip/gallup/2020/octubre/gallup-perspective-creating-an-exceptional-onboarding-journey-for-new-employees.pdf","https://www.devlinpeck.com/content/employee-onboarding-statistics"])]))

# 09 lime
POSTS.append(dict(n="09", pal="lime", file="Checklist_Study_Deaths_1_5_To_0_8_Percent",
 title="What a surgical checklist can teach a small business",
 S=[
  [cover("After a one page checklist came in, deaths after surgery in a study fell from 1.5% to 0.8%."),
   p("Eight hospitals, 7,688 patients. Skilled people still miss steps, and a short list can catch some of them."),
   src("Haynes and others, New England Journal of Medicine, 2009")],
  [h("Three pauses for any job."),
   p("**Before you start.** Right customer, right address, price agreed."),
   p("**Before the step you cannot undo.** Measurements and order checked."),
   p("**Before you leave.** Work tested, photos taken, next step told to the customer."),
   p("Keep each pause to a few lines.")],
  [h("Where to start."),
   p("Pick the mistake that cost you most this year. Write the one check that would have caught it."),
   p("Comment the step your team forgets most often."),
   src("Haynes AB and others. A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population. New England Journal of Medicine, 2009."),
   em]],
 caption="""The jobs that go wrong are often ones your team has done a hundred times, because familiar work is where a step gets skipped without anyone noticing. A short written check helps with that. In a study of surgery in eight hospitals, inpatient complications fell from 11.0% of patients to 7.0% after a checklist was brought in.

The list had 19 items. It was read at set moments, and that detail is easy to miss. A document sitting in a folder does nothing. A check that happens at a known point in the job, said out loud or ticked on a phone, has a chance of being used.

Writing one is less work than it sounds. Ask the person who does the job to list what they check without thinking. Then ask what went wrong the last few times. Where the two lists meet is your first draft. Cut anything nobody would ever get wrong, as a long list gets ticked without being read.

Try it on paper for two weeks before you put it in any software. Paper is quick to change. After the two weeks remove the lines that never caught anything and reword the ones people stumbled on.

I would let the team own it. If it arrives as a rule from above people treat it like a form, and a form gets filled in at the end of the day from memory.

Now the caveat. This was surgery, which is a very different setting from a workshop or an office. The study compared before and after and was not randomised, so other changes could have played a part. Take the idea and test it on your own work, counting callbacks or redone jobs before and after.

Comment with a job in your business that would suit a five line check.

Source: Haynes AB and others, A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population, New England Journal of Medicine (2009).

#SmallBusiness #Checklists #BusinessProcesses #QualityControl #BusinessOperations""",
 alt=["Slide 1: in a study of eight hospitals, deaths fell from 1.5% to 0.8% after a checklist came in",
      "Slide 2: three pauses to add to any job",
      "Slide 3: write the one check that would have caught your costliest mistake"],
 nums=[("Deaths 1.5% to 0.8%; complications 11.0% to 7.0%; eight hospitals; 7,688 patients (3,733 and 3,955)","Haynes and others, NEJM (2009)",["https://flexiblelearning.auckland.ac.nz/hqsc-site/5/files/haynes_et_al_2009_a_ssc_to_reduce_morbidity_and_mortality_in_a_global_population.pdf","https://news.harvard.edu/gazette/story/2009/01/surgical-safety-checklist-drops-deaths-and-complications-by-more-than-one-third/"]),
       ("19 items; before and after design, not randomised (study description, from the article itself)","same article",["https://flexiblelearning.auckland.ac.nz/hqsc-site/5/files/haynes_et_al_2009_a_ssc_to_reduce_morbidity_and_mortality_in_a_global_population.pdf"])]))

# 10 violet
POSTS.append(dict(n="10", pal="violet", file="Cyber_Breaches_46_Percent_Of_UK_Small_Firms",
 title="Basic cyber habits for a small business",
 S=[
  [cover("46% of UK small businesses spotted a cyber breach or attack in the past 12 months."),
   p("Small here means 10 to 49 employees. Across all UK businesses the figure was 43%."),
   src("Cyber Security Breaches Survey 2025/2026, DSIT and Home Office, April 2026")],
  [h("A one page plan for a bad morning."),
   p("**1.** Who is told first, with a phone number."),
   p("**2.** How to reach your bank."),
   p("**3.** Who can reset passwords."),
   p("**4.** Where the backup is and who has restored it before."),
   p("Print it. Your inbox may be locked.")],
  [h("Where to start."),
   p("Turn on a second login step for email today, then for banking and accounts."),
   p("Comment whether your team would know who to ring first."),
   src("Department for Science, Innovation and Technology and Home Office, Cyber Security Breaches Survey 2025/2026."),
   em]],
 caption="""Plenty of attacks on a business start with an ordinary looking message to a busy person, so the cheapest protection is a few habits that everyone follows. The UK government survey published in April 2026 found that 38% of businesses had experienced phishing in the previous year. Phishing means a fake email or text built to get a password or a payment out of you.

Start with money. If anyone asks to change bank details, ring them on a number you already hold and never on the one in the message. Make that a rule with no exceptions, including for the owner. A rushed Friday afternoon is exactly when someone will want to skip it.

Next, add a second step to your logins. That is a code or a tap on your phone as well as the password. In the same survey only 47% of businesses had this kind of check in place. Email comes first, because whoever controls your inbox can usually reset everything else.

Then make reporting easy. Tell your team that a person who clicks something and says so straight away will be thanked. Blame makes people go quiet and the quiet hours are the expensive ones.

I would also test one backup this month by actually restoring a file from it. A backup nobody has opened is only a hope.

About the numbers. The survey can only count what organisations noticed and were willing to report, and its authors say it may underestimate the true picture. It also leaves out sole traders. So read it as a minimum for firms like those surveyed.

Comment with the one login in your business that still has only a password.

Source: Department for Science, Innovation and Technology and Home Office, Cyber Security Breaches Survey 2025/2026 (April 2026).

#SmallBusiness #CyberSecurity #Phishing #UKBusiness #BusinessOperations""",
 alt=["Slide 1: 46% of UK small businesses spotted a cyber breach or attack in 12 months",
      "Slide 2: a one page plan for a bad morning",
      "Slide 3: turn on a second login step for email"],
 nums=[("43% of businesses and 46% of small businesses (10 to 49 employees) identified a breach or attack; 38% phishing","DSIT and Home Office, Cyber Security Breaches Survey 2025/2026 (30 April 2026)",["https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026","https://noble-it.co.uk/blog/small-business-cyber-security-breaches-survey-2026","https://blackswancyber.co.uk/cyber-security-breaches-survey-2025-2026-small-businesses/"]),
       ("47% of businesses use two factor authentication","same survey",["https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026","https://noble-it.co.uk/blog/small-business-cyber-security-breaches-survey-2026"])]))

# 11 blue
POSTS.append(dict(n="11", pal="blue", file="Tax_Admin_44_Hours_A_Year",
 title="Cutting the time tax admin takes",
 S=[
  [cover("The average UK small firm spends 44 hours a year on tax compliance."),
   p("It also spends £4,500 a year on it, according to the same research."),
   src("Federation of Small Businesses, 2025")],
  [h("A 20 minute weekly slot."),
   p("**1.** Photograph and file every receipt."),
   p("**2.** Match bank payments to invoices."),
   p("**3.** List anything you cannot explain."),
   p("**4.** Move money for tax to a separate account."),
   p("Same day, same time, every week.")],
  [h("Where to start."),
   p("Ask your accountant which three things slow them down in your records. Fix those first."),
   p("Comment which tax job you put off the longest."),
   src("Federation of Small Businesses research on the cost of tax compliance, 2025."),
   em]],
 caption="""Tax admin gets slow when it is left to pile up, because finding and remembering things months later takes far longer than recording them on the day. Research from the Federation of Small Businesses in 2025 puts the average UK small firm at 44 hours a year on tax compliance. That is more than a typical working week.

Before changing anything, find out where your hours go. For one month write down each time you touch tax paperwork and roughly how long it took. Mark whether you were recording something, searching for something or fixing something. Searching and fixing are the two worth attacking.

Searching is usually a storage problem. Pick one place for receipts and bills, one only, and send everything there the day it arrives. A phone photo is a good start, though check what records you are required to keep and for how long before you throw any paper away.

Fixing is usually a coding problem. If the same supplier lands in a different category each quarter, write the category down once on a short list. Your accounting software may be able to remember it for you. Check its choices now and then, as a wrong rule repeats the mistake every month.

I would do the weekly slot on a quiet morning and protect it like a customer appointment. It is dull. It also means the deadline week is mostly checking.

On the evidence, the Federation represents small firms so it has an interest in the subject, and the coverage I read does not give a sample size. Your own log is a better guide than the average.

Comment with the part of your tax admin that eats the most time.

Source: Federation of Small Businesses research on tax compliance costs (2025).

#SmallBusiness #Bookkeeping #TaxAdmin #UKBusiness #Productivity""",
 alt=["Slide 1: the average UK small firm spends 44 hours a year on tax compliance",
      "Slide 2: a 20 minute weekly records routine",
      "Slide 3: ask your accountant what slows them down"],
 nums=[("44 hours and £4,500 a year per average small firm","Federation of Small Businesses (2025)",["https://www.punchline-gloucester.com/articles/aanews/fsb-report-reveals-the-taxing-job-of-tax-compliance","https://www.beavismorgan.com/the-hidden-cost-of-tax-compliance-25-billion-burden-on-uks-small-businesses/"])]))

BANNED = r"my take|\bfree\b|lesson|reclaivo|pixevon|workflotics|follow me|for business|business enquir|zapier|n8n|ifttt|hubspot|calendly|xero|quickbooks|chatgpt|buffer\.com|let's dive|here's the thing|game changer|unlock|supercharge|leverage|revolution|elevate|seamless|robust|delve|landscape|journey|important to note|in conclusion|the power of|whether you are|not just"
def chk(label, t):
    bad = []
    if re.search(r"[-‐‑‒–—]", t): bad.append((label, "dash", re.findall(r".{0,15}[-‐‑‒–—].{0,15}", t)))
    c = re.findall(r"\b\w+n['’]t\b|\w+['’](?:ve|ll|re|m|d)\b|\b(?:it|that|there|here|what|who|he|she|let)['’]s\b", t, re.I)
    if c: bad.append((label, "contraction", c))
    b = re.findall(BANNED, t, re.I)
    if b: bad.append((label, "banned", b))
    if re.search(r"[\U0001F000-\U0001FAFF←-⇿☀-➿]", t): bad.append((label, "emoji or arrow"))
    return bad

if __name__ == "__main__":
    bad = []
    for q in POSTS:
        n = q["n"]
        d = f"{ROOT}/post{n}"; os.makedirs(d, exist_ok=True)
        base = f"Post{n}_{q['file']}"
        pdf = f"{d}/{base}_Carousel.pdf"
        build(pdf, q["title"], q["S"], q["pal"])
        subprocess.run(["pdftoppm", "-png", "-r", "72", pdf, f"{d}/tmp"], check=True)
        for i in (1, 2, 3):
            os.replace(f"{d}/tmp-{i}.png", f"{d}/{base}_Slide-0{i}.png")
        txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True, check=True).stdout
        bad += chk(n + " slides", txt) + chk(n + " caption", q["caption"]) + chk(n + " title", q["title"])
        for a in q["alt"]: bad += chk(n + " alt", a)
        assert txt.count(EM) == 1
        open(f"{ROOT}/_texts/Post_{n}_X_Single_Post.txt", "w").write(
            f"POST {n}: X SINGLE POST ({len(q['caption'])} characters, Premium long post)\nAttach the 3 carousel slide images (Slide 01, 02, 03) to this one post.\n\n=== POST\n{q['caption']}\n")
        s = [f"# Post {n} verification note (retrieved 8 Dec 2026)", ""]
        for num, who, urls in q["nums"]:
            s += [f"## {num}", f"Source: {who}"] + [f"* {u}" for u in urls] + [""]
        open(f"{d}/SOURCES.md", "w").write("\n".join(s))
        print(n, "caption chars", len(q["caption"]))
    print("PROBLEMS:", bad)
