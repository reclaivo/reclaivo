import sys
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
S=[
 [("**The best AI agent in a Carnegie Mellon test finished only 30% of real office tasks on its own.**",50,False),
  ("An AI agent is software that takes steps on its own. This one faced 175 tasks in a simulated company, from finance and HR to project management and coding.",44,False),
  ("Carnegie Mellon University researchers, TheAgentCompany, NeurIPS 2025",32,"i")],
 [("**How to pick a job for an AI agent.**",44,False),
  ("**1. Keep it short.** Simpler tasks could be solved on their own. Long tasks with many steps were still beyond the agents.",44,False),
  ("**2. Test first.** Run the agent on 10 past jobs where you know the right answer and count what it gets right.",44,False),
  ("**3. Check the end.** A person approves any long task before it reaches a customer.",44,False),
  ("I would start with a one step job.",44,False)],
 [("**This week, test one AI agent.**",44,False),
  ("Pick one small job, run the agent on 10 past examples and mark each right or wrong. Trust it only on the score you see.",44,False),
  ("Comment the first job you would hand to an AI agent.",44,False),
  ("Sources in the caption",32,"i"),(EM,32,True)]]
build('/tmp/p11/Post03_Carousel_v10.pdf','Test an AI agent before you trust it',S,'lime')
