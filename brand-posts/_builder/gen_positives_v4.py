import sys
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness #Productivity #Automation"
def cover(h,sub,src): return [(f"**{h}**",50,False),(sub,44,False),(src,32,"i")]
def body(title,pts,close): return [(f"**{title}**",44,False)]+[(p,44,False) for p in pts]+[(close,44,False)]
def last(title,txt,ask): return [(f"**{title}**",44,False),(txt,44,False),(ask,44,False),("Sources in the caption",32,"i"),(EM,32,True)]
P={}
P['06']=dict(pal='lime',slug='AI_Saves_5_Point_4_Percent_Of_Work_Hours',title='AI saves 5.4 percent of work hours',
 S=[cover("Workers using AI saved 5.4% of their work hours, about 2.2 hours in a 40 hour week, a Federal Reserve survey found.","A third of daily users saved at least 4 hours a week. Only about 1 in 10 weekly users did.","Federal Reserve Bank of St. Louis, 2025"),
  body("Why daily use saves more.",["**1. Frequency.** Daily users saved the most time.","**2. Routine jobs.** Pick a task you repeat every day.","**3. Measure.** Count the minutes before and after."],"I would test one daily job for two weeks."),
  last("This week, choose one daily job.","Pick a job you do every day, time it now, use an AI tool on it for two weeks and time it again.","Comment the daily job you would try first.")],
 cap="""The more regularly you use AI for the same jobs, the more time it saves, so build it into a daily routine job rather than trying it now and then. The Federal Reserve Bank of St. Louis measured this in a national survey of US workers.

Researchers Alexander Bick, Adam Blandin and David Deming found that workers who used generative AI in the previous week reported saving 5.4% of their work hours, which is roughly 2.2 hours in a 40 hour week. The survey was run in November 2024. How often people used it mattered. A third of workers who use it every day reported saving at least four hours a week, while only about 1 in 10 of those who use it one day a week reported that much.

So the practical step is to pick one job you do every day, for example answering the same customer questions or writing up notes, and use an AI tool on it every day for two weeks. Count the minutes before and after.

However, these are the hours workers reported themselves, not measured time, and across all workers including those who do not use AI the average saving was 1.4% of hours. The survey is also American, so UK businesses may differ.

I would test one daily job for two weeks and write down the time saved.

Comment the job you do every day that you would try first.

Sources: Federal Reserve Bank of St. Louis, The Impact of Generative AI on Work Productivity (February 2025). Federal Reserve Bank of St. Louis, Generative AI, Productivity and the Future of Work (October 2025).

"""+H)
P['08']=dict(pal='blue',slug='AI_Replies_Raised_Support_Output_By_15_Percent',title='AI replies raised support output by 15 percent',
 S=[cover("An AI tool that suggested replies to customer support agents raised the issues they resolved per hour by about 15%.","The least experienced agents gained up to about 35%. The tool passed on what the best agents did.","Brynjolfsson, Li and Raymond, Generative AI at Work, 2025"),
  body("Why it helps new staff most.",["**1. It learned from the best.** Suggestions were based on what top agents wrote.","**2. Newer staff gained most.** Up to about 35% for the least experienced.","**3. A person stayed in charge.** The tool suggested, the agent decided."],"I would write down my best replies first."),
  last("This week, collect your best replies.","Copy your ten best answers to the questions customers ask most into one document.","Comment the question your customers ask most.")],
 cap="""An AI assistant that suggests replies helps your least experienced people the most, because it passes on the habits of your best people. Researchers found this when a software company gave an AI tool to its customer support agents.

The study, by researchers from Stanford University and MIT, covered about 5,200 customer support agents at a Fortune 500 software company. The AI tool read each live chat and suggested how to reply, with links to internal documents on technical problems. Agents who had it resolved about 15% more customer issues per hour in the published version of the study, and the earlier working paper reported 14%. For the least experienced and lowest skilled agents the gain was up to about 35%, with minimal impact on the most experienced.

The reason matters for your own business. The tool based its suggestions on what the top performing agents wrote, so newer staff got the benefit of that knowledge from the start. Stanford also reported that customers were happier.

To copy the idea, collect your ten best replies to your most common customer questions and keep them in one document. Give an AI assistant that document, let it draft the reply, and have a person read and send it.

However, this was one large software company with trained support staff working in chat, so a small shop with different questions may see a smaller gain. The tool also suggested replies and did not send them alone.

I would write down my best answers before I bought any tool.

Comment the question your customers ask most.

Sources: Brynjolfsson, Li and Raymond, Generative AI at Work, National Bureau of Economic Research working paper 31161 (2023), published in the Quarterly Journal of Economics (2025). Stanford Graduate School of Business, Generative AI Can Boost Productivity Without Replacing Workers (December 2023).

"""+H)
P['09']=dict(pal='lime',slug='UK_Civil_Servants_Saved_26_Minutes_A_Day_With_AI',title='UK civil servants saved 26 minutes a day',
 S=[cover("UK civil servants saved an average of 26 minutes a day using an AI assistant for everyday office tasks.","20,000 government employees across 12 organisations took part in a trial from 30 September to 31 December 2024.","UK Government Digital Service, findings report, 2 June 2025"),
  body("Where the minutes came from.",["**1. Drafting.** Writing and editing documents.","**2. Summarising.** Long emails. Staff spend about 30 minutes a day on email.","**3. Updating.** Records and reports."],"I would time these jobs for a week first."),
  last("This week, time four jobs.","Write down how long emails, finding information, summaries and updating records take you.","Comment which job takes most of your week.")],
 cap="""The jobs where an AI assistant saves the most time are the repeated office tasks like drafting, summarising and updating records, so start there. The UK Government Digital Service tested this at scale in a trial that ran from 30 September to 31 December 2024.

The trial involved 20,000 government employees across 12 organisations, using an AI assistant built into everyday office software. They saved an average of 26 minutes a day, which the government described as nearly 2 weeks a year. The tasks included drafting documents, summarising long emails, updating records and preparing reports. Civil servants spend around 30 minutes daily on emails, and the government said AI could cut that effort by over 70%.

For your own business you can copy the method. For one week write down how long you spend on four jobs: writing emails, finding information, summarising meetings or documents, and updating records. Then trial an AI assistant on the slowest of the four and time it again.

However, the figure is based on what staff reported in surveys and not on a stopwatch, and the people taking part were government office staff. A later evaluation of one department, the Department for Work and Pensions, estimated 19 minutes a day. So expect a figure somewhere in that range and measure your own.

I would time my own four jobs for a week before changing anything.

Comment which of the four jobs eats most of your week.

Sources: UK Government Digital Service, cross government AI assistant experiment findings report (2 June 2025). UK Government press release, Landmark government trial shows AI could save civil servants nearly 2 weeks a year (June 2025). Department for Work and Pensions, evaluation of its AI assistant trial (29 January 2026).

"""+H)
P['11']=dict(pal='blue',slug='AI_Cut_Writing_Time_By_40_Percent',title='AI cut writing time by 40 percent',
 S=[cover("An AI chatbot cut the time professionals needed for writing tasks by 40% and raised quality ratings by 18%.","453 professionals did two writing tasks. Half were allowed to use AI on the second one.","Noy and Zhang, MIT, published in Science, 2023"),
  body("Where the time is saved.",["**1. The rough draft.** The AI turns your ideas into a first version.","**2. You edit.** A person improves the draft and checks it.","**3. Weaker writers gained.** The gap between writers narrowed."],"I would keep the facts check for myself."),
  last("This week, hand over one first draft.","Choose one writing job you repeat. Let an AI draft it, then check every name, price and date.","Comment one writing job you repeat every week.")],
 cap="""AI is best used for the rough first draft, with a person doing the checking and finishing, because that is where the time is saved. Economists at MIT tested this with 453 professionals and the differences were large.

Shakked Noy and Whitney Zhang gave 453 college educated marketers, grant writers, consultants, data analysts, human resource professionals and managers two writing tasks, such as a cover letter for a grant application or an email about a company restructuring. Each task took 20 to 30 minutes. Half of them were allowed to use an AI chatbot on the second task. Those workers took 40% less time on average and independent evaluators rated their work 18% higher. They finished about 11 minutes faster. The study was published in the journal Science in 2023.

Why does it work? The chatbot took over the slow part, turning ideas into a rough draft, and the person then edited it. The study also found that the gap between weaker and stronger writers narrowed.

To use the same idea, pick one writing job you repeat, for example replies to quote requests, and keep a note of what a good one contains. Let the AI draft it, then check every name, price and date before it goes out.

However, the tasks were short and written for the experiment, they did not need accurate facts about a real company, and no fact checkers were used. The tool tested was an early version, so treat the gains as a guide to what is possible, not a promise.

I would let AI write the first draft and keep the facts check for myself.

Comment one writing job you repeat every week.

Sources: Noy and Zhang, Experimental evidence on the productivity effects of generative artificial intelligence, Science (2023). MIT News, study on AI and professional writing productivity (14 July 2023).

"""+H)
for n,p in P.items():
    out=f'/tmp/p13/Post{n}_Carousel_v4.pdf'
    try:
        build(out,p['title'],p['S'],p['pal']); open(f'/tmp/p13/caption_{n}.txt','w').write(p['cap']); print(n,'built')
    except ValueError as e: print(n,'ERR',e)
