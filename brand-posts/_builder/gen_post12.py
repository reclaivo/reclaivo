import sys
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness #Productivity #Automation"
S=[[("**Consultants using AI finished 12.2% more tasks, 25.1% faster, with over 40% higher quality ratings.**",50,False),("This held for tasks inside what AI can do well. 758 consultants took part in a randomised experiment.",44,False),("Harvard Business School field experiment, 2023",32,"i")],
 [("**How to find your AI tasks.**",44,False),("**1. Split the job.** List the small tasks inside one job.",44,False),("**2. Test each one.** Run the same task with and without AI.",44,False),("**3. Keep a person on judgment.** Outside the frontier, AI users were 19 points less likely to be correct.",44,False),("I would test small tasks one by one.",44,False)],
 [("**This week, test three tasks.**",44,False),("Pick three small tasks, such as a summary, a first draft and a data check. Do each with and without AI and compare time and mistakes.",44,False),("Comment the task you would test first.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]]
cap="""Before you hand a job to AI, test it task by task, because AI is very strong at some tasks and weak at others that look just as hard. Harvard Business School researchers tested this with 758 consultants at a global consulting firm in a randomised experiment.

For tasks inside what AI could do well, consultants using it finished 12.2% more tasks on average, worked 25.1% faster and produced results rated over 40% higher in quality. The researchers called the uneven edge of AI ability the jagged frontier. Tasks that look equally hard to a person can sit on opposite sides of it.

So the practical step is to break one job into small tasks and test each one with and without AI. Compare the time taken and the mistakes made. Keep a person on any task that needs judgment, because on a complex task outside the frontier consultants using AI were 19 percentage points less likely to give a correct answer.

However, this was one firm, with strong professionals, using an early AI model, and the tasks were designed for the experiment. Treat the numbers as a guide to what testing can find and not as a promise for your own business.

I would test three small tasks one by one before changing a whole job.

Comment the task you would test first.

Sources: Harvard Business School, Navigating the Jagged Technological Frontier, working paper (2023). Harvard Business School Working Knowledge, Humans vs Machines, Untangling the Tasks AI Can and Cannot Handle (2023). MIT Sloan, Ideas Made to Matter, How Generative AI Can Boost Highly Skilled Workers Productivity (2023).

"""+H
build('/tmp/p14/Post12_Carousel_v1.pdf','AI tasks to test one by one',S,'lime')
open('/tmp/p14/caption_12.txt','w').write(cap)
