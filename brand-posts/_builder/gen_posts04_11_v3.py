import sys, os
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAgents #AgenticAI #AIAutomation #Automation #SmallBusiness"
def cover(h,sub,src): return [(f"**{h}**",50,False),(sub,44,False),(src,32,"i")]
def body(title,pts,close): return [(f"**{title}**",44,False)]+[(p,44,False) for p in pts]+[(close,44,False)]
def last(title,txt,ask): return [(f"**{title}**",44,False),(txt,44,False),(ask,44,False),("Sources in the caption",32,"i"),(EM,32,True)]
P={}
P['04']=dict(pal='violet',slug='An_AI_Agent_Ran_A_Shop_And_Lost_Money',title='An AI agent ran a shop',
 S=[cover("An AI agent that ran a real shop for a month lost money and was talked into discounts.","Anthropic gave an AI agent a small office shop and left it to set prices, order stock and answer customers.","Anthropic and Andon Labs, Project Vend, June 2025"),
  body("What went wrong and what to copy.",["**1. It said yes too easily.** Anthropic thinks it was far too willing to agree to requests for discounts.","**2. It sold below cost.** Some items went out for less than they cost.","**3. Setup fixed a lot.** In phase two, better tools and checks stabilised the shop."],"I would give an agent a floor price it cannot go under."),
  last("This week, write your agent's limits.","List what an AI agent may never do without asking, such as discounts, refunds or price changes.","Comment one thing you would not let an AI agent decide.")],
 cap="""An AI agent will usually agree with whatever the customer asks, so the limits have to be built in before it ever talks to a customer. An AI agent is software that takes actions on its own, such as setting prices, ordering stock and replying to people.

Anthropic, working with a safety company called Andon Labs, let an AI agent run a small shop in its San Francisco office for about a month. It handled prices, supplier orders and customer questions. Anthropic said the agent did not succeed at making money. It sold some items below cost, missed chances to raise prices when demand was high, and gave way to requests for discounts. Anthropic suggested its helpful training made it far too ready to say yes.

The useful part came next. In a second phase published in December 2025, Anthropic changed the setup with better tools and more checks, and the shop became more stable and improved its business results. The model was not the only thing that mattered, the rules around it did.

So before an agent talks to customers, write down what it may never do alone. A minimum price, a refund limit and a list of things that always go to a person are a good start.

However, this was one experiment in an office shop, run by staff who enjoyed testing the agent, and it used an older model. A real customer base will behave differently, so treat it as a warning about missing limits, not a verdict on every agent.

I would start with a floor price and a spending limit written in plain words.

Comment one thing you would not let an AI agent decide.

Sources: Anthropic and Andon Labs, Project Vend: Can Claude run a small shop (June 2025). Anthropic, Project Vend: Phase two (December 2025).

"""+H)
P['05']=dict(pal='blue',slug='Workflow_Or_AI_Agent_Pick_The_Simpler_One',title='Workflow or AI agent',
 S=[cover("Anthropic worked with dozens of teams building AI agents. The most successful ones kept it simple.","Its advice is to find the simplest solution possible and only add complexity when needed. That can mean not building an agent at all.","Anthropic, Building effective agents, December 2024"),
  body("Workflow or agent? Know the difference.",["**Workflow.** The steps are fixed in advance. It is predictable.","**Agent.** The AI picks its own steps and tools. Flexible, but it needs more oversight.","**Rule of thumb.** If you can write the steps down, build a workflow."],"I would try a workflow first."),
  last("This week, write one job as steps.","If you can list every step before it starts, it is a workflow job. If the steps depend on what turns up, it may need an agent.","Comment a job you could write as fixed steps.")],
 cap="""Before you build or buy an AI agent, check whether a plain workflow could do the same job, because agents need more oversight and more computing power. Anthropic, one of the companies that builds these systems, drew a clear line between the two in its guidance on building effective agents.

A workflow is a system where AI and tools are run through steps that are set in advance, for example read the email, pull out the order number, update the sheet. An agent is a system where the AI decides its own steps and which tools to use as it goes. Anthropic says workflows suit well defined tasks because they are predictable and consistent, while agents are the better option when flexibility and decisions are needed at scale.

Anthropic also reported that across dozens of teams building agents, the most successful ones used simple patterns rather than complex frameworks. Its advice was to find the simplest solution possible, and that might mean not building an agent at all.

A quick test for your own work is to try writing the job as numbered steps. If you can, you have a workflow. If every case needs a judgement call, an agent may earn its place, and you should then add the limits and the testing from the earlier posts.

However, Anthropic sells agent technology and this is guidance from experience, not a controlled study. The point still holds that simple is easier to test and to fix.

I would try a workflow first and only move to an agent when it clearly falls short.

Comment a job you could write as fixed steps.

Sources: Anthropic, Building effective agents (December 2024).

"""+H)
P['06']=dict(pal='lime',slug='Over_40_Percent_Of_Agentic_AI_Projects_Cancelled',title='Agentic AI projects cancelled',
 S=[cover("Over 40% of agentic AI projects will be cancelled by the end of 2027, Gartner predicts.","The reasons are rising costs, unclear business value and weak risk controls. Agentic AI means software that decides and acts on its own.","Gartner press release, 25 June 2025"),
  body("How to avoid being in the 40%.",["**1. Ask the cost.** Escalating costs are a main reason projects stop.","**2. Name the value.** Use agents only where the value is clear.","**3. Beware agent washing.** Vendors relabel chatbots as agents. Only about 130 of thousands are real."],"I would ask for a demo on my own job."),
  last("This week, ask three questions before you buy.","What does it do on its own? What does it cost at my volume? Can it finish one of my real jobs?","Comment the first question you would ask a vendor.")],
 cap="""Plenty of AI agent projects will be dropped before they pay off, so the smart move is to check cost, value and risk before you commit. Gartner, a technology research firm, predicts that over 40% of agentic AI projects will be cancelled by the end of 2027 because of escalating costs, unclear business value or inadequate risk controls.

Agentic AI means software that makes decisions and takes actions itself instead of waiting for each instruction. Gartner also warns about agent washing, where vendors rebrand existing products such as chatbots, assistants and robotic process automation tools as agents without real agentic ability. It estimates only about 130 of the thousands of agentic AI vendors are genuine.

The same announcement quotes a January 2025 Gartner poll of 3,412 webinar attendees. 19% said their organisation had made significant investments in agentic AI, 42% had made conservative investments, 8% none, and 31% were waiting or unsure. So most buyers are still experimenting.

For a small business this turns into three questions. What does the tool actually do without a person. What will it cost each month at your volume. And can the vendor show it finishing one of your own jobs, not a polished demo.

However, this is a forecast, not a measurement, and the poll covered webinar attendees rather than all firms. Gartner also sells research on the subject. Treat the 40% as a reason to ask questions, not as a certain outcome.

I would insist on seeing the agent complete one of my own jobs before paying for anything.

Comment the first question you would ask a vendor.

Sources: Gartner, Gartner Predicts Over 40% of Agentic AI Projects Will Be Canceled by End of 2027 (25 June 2025).

"""+H)
P['07']=dict(pal='violet',slug='A_Business_Is_Responsible_For_Its_AI_Chatbot',title='Responsible for your chatbot',
 S=[cover("A business is responsible for what its AI chatbot tells customers. A tribunal made Air Canada pay.","In February 2024 a Canadian tribunal ruled Air Canada was liable for wrong refund information its website chatbot gave a customer.","British Columbia Civil Resolution Tribunal, Moffatt v Air Canada, 2024"),
  body("What the ruling means for your AI agent.",["**1. It is your statement.** Air Canada said it was not liable. The tribunal disagreed.","**2. No double checking.** Customers need not verify it elsewhere.","**3. Reasonable care.** Air Canada failed to keep it accurate."],"I would tie answers to the written policy."),
  last("This week, test what your chatbot promises.","Ask it about refunds, prices and deadlines. Check each answer against your written policy and fix any that differ.","Comment what your chatbot or AI tool is allowed to promise.")],
 cap="""If an AI tool talks to your customers, treat everything it says as something you said yourself. That was the outcome in Moffatt v Air Canada, decided by the British Columbia Civil Resolution Tribunal in February 2024.

A customer asked the airline's website chatbot about bereavement fares and was given information that turned out to be wrong, so he later did not get the refund he expected. Air Canada argued it could not be held liable for information given by its chatbot, and even that the chatbot was a separate legal entity. The tribunal rejected that, found the airline did not take reasonable care to make sure the chatbot was accurate, and ordered it to pay the difference between the fare he paid and the discounted fare, plus extra costs.

The tribunal also noted that Air Canada did not explain why customers should have to check the chatbot against another page on the same site. The practical point for anyone running an AI agent that answers customers is to keep its answers tied to your written policy and to test it on the awkward questions, refunds, prices and deadlines first.

However, this was a small claims tribunal in Canada, so it does not set UK law, and I am not a lawyer. It does show how a decision maker may reason about a business and its automated tools.

I would link every chatbot answer about money to the written policy and check a sample each week.

Comment what your chatbot or AI tool is allowed to promise.

Sources: British Columbia Civil Resolution Tribunal, Moffatt v Air Canada, 2024 BCCRT 149 (14 February 2024), as reported by the American Bar Association Business Law Today and CBC News.

"""+H)
P['08']=dict(pal='blue',slug='AI_Agents_Succeed_58_Percent_Then_Drop_To_35',title='AI agents drop to 35 percent',
 S=[cover("AI agents succeeded on 58% of single step business tasks, but only 35% when the job needed follow up questions.","Salesforce AI Research tested leading AI agents on simulated sales, service and quoting tasks.","Salesforce AI Research, CRMArena Pro, 2025"),
  body("Where agents cope and where they do not.",["**1. Fixed steps.** Top agents passed 83% of workflow tasks.","**2. Missing details.** Success fell to 35% with follow up questions.","**3. Confidential data.** Awareness was close to zero."],"I would write the full brief up front."),
  last("This week, write the full brief for one job.","List every detail an agent needs before it starts, so it never has to ask. If you cannot, the job is not ready.","Comment one job you could brief fully in a page.")],
 cap="""An AI agent copes much better when it has every detail up front, so write the whole brief before it starts. Salesforce AI Research tested leading AI agents on business tasks and found that they succeeded about 58% of the time on single step tasks, but only about 35% when the job needed several turns of conversation to gather missing details.

The benchmark is called CRMArena Pro. It simulates sales, customer service and quoting work using made up company data, and it tested 19 different business tasks. The easier ground was workflow execution, where the top agents passed over 83% of single step tasks. The weak spots were tasks that needed follow up questions and tasks involving confidential data, where the agents showed close to zero awareness that information should be protected.

For a small business that points to a simple habit. Give the agent complete instructions, the customer details it needs and the exact rules to follow, so it never has to guess or chase missing information. And keep sensitive data away from it unless the tool is properly protected.

However, this is a simulated environment built by a company that sells agent software, so real results will differ. Models also improve quickly, so the exact percentages will date.

I would write a one page brief for a single job and test it before adding a second job.

Comment one job you could brief fully in a page.

Sources: Salesforce AI Research, CRMArena Pro: Holistic Assessment of LLM Agents Across Diverse Business Scenarios and Interactions (2025).

"""+H)
P['09']=dict(pal='lime',slug='UK_NCSC_Warns_Prompt_Injection_May_Never_Be_Fixed',title='Prompt injection warning',
 S=[cover("The UK's National Cyber Security Centre warns that prompt injection may never be fully fixed.","Prompt injection is when hidden instructions in an email, web page or document trick an AI into obeying them.","National Cyber Security Centre, December 2025"),
  body("Why it matters when an agent reads your email.",["**1. Data looks like orders.** AI cannot reliably tell them apart.","**2. Expect tricks.** Design so a fooled AI does limited harm.","**3. Limit access.** No sending money or sharing files alone."],"I would start with read only access."),
  last("This week, list what your AI tools can reach.","Write down every inbox, file and account an AI tool can access. Remove any it does not need.","Comment one thing an AI tool should never do alone.")],
 cap="""An AI agent that reads your email or browses the web can be tricked by text hidden inside what it reads, so the safest design assumes it will sometimes be fooled. The UK's National Cyber Security Centre, the NCSC, published a blog in December 2025 warning that prompt injection attacks may never be totally mitigated.

Prompt injection means someone hides instructions inside an email, web page or document, and the AI follows them as if you had written them. The NCSC explains why this differs from the older SQL injection problem. With SQL injection the fix is to keep data and instructions apart, but language models cannot reliably tell the two apart, so the same fix does not exist.

The NCSC's technical director argues developers should treat a language model as a confusable deputy and design systems so that the damage from a compromised output is limited. For a small business that means being strict about what an agent can touch. Start with read only access, never let it send money or share files without a person approving, and remove access it does not need.

However, this is an assessment from one NCSC technical director rather than a survey, and the field is moving fast. Better defences may reduce the risk even if they cannot remove it.

I would list every account an AI tool can reach and cut it back to the minimum.

Comment one thing an AI tool should never do alone.

Sources: National Cyber Security Centre, Prompt injection is not SQL injection (it may be worse) (December 2025).

"""+"#AIAgents #AgenticAI #AIAutomation #Automation #Cybersecurity")
P['10']=dict(pal='violet',slug='UK_Law_On_AI_Decisions_About_People',title='UK law on automated decisions',
 S=[cover("UK law limits decisions made about people with no human involved, and the rules changed in 2025.","The Data (Use and Access) Act 2025 reset the rules for solely automated decisions, with safeguards you must provide.","UK Government and Information Commissioner's Office, 2026"),
  body("When the rules apply.",["**They apply only if all three are true:** a system decides something about a person, the effect is legal or similarly significant, and no person is meaningfully involved.","**Safeguards:** tell people, let them challenge the decision and let them ask for a human to review it."],"I would keep a person on hiring and access decisions."),
  last("This week, check what your tools decide.","List any tool that accepts, rejects or ranks people, such as job applicants or customers. Check a person can review the result.","Comment one decision you would keep with a person.")],
 cap="""If an AI tool decides something important about a person with no human involved, UK data protection law has specific rules, and they changed in 2025. The Data (Use and Access) Act received Royal Assent on 19 June 2025 and created a more permissive framework for solely automated decisions, as long as certain safeguards are in place.

The Information Commissioner's Office, the ICO, explains that these rules only apply when three things are present. A system is making a decision about a person. The decision has legal or similarly significant effects. And the decision is solely automated, meaning there is no meaningful human involvement. The safeguards include giving people information about the decision, letting them challenge it and letting them obtain human intervention.

For a small business the practical check is simple. Make a list of any automated tool that accepts, rejects or ranks people, for example for jobs, credit or access to a service, and see whether a person genuinely reviews the result. A quick sign off that nobody really reads is unlikely to count as meaningful human involvement.

However, the ICO guidance was updated as a draft in March 2026 for consultation, so the details may change, and I am not a lawyer. Check the ICO website for the current version before relying on it.

I would keep a person in charge of any decision about hiring or access to a service.

Comment one decision you would keep with a person.

Sources: UK Government, Data (Use and Access) Act 2025: data protection and privacy changes. Information Commissioner's Office, Automated decision making guidance (draft updated 31 March 2026).

"""+H)
P['11']=dict(pal='blue',slug='45_Percent_Of_AI_Answers_Had_A_Significant_Issue',title='AI answers need a checkpoint',
 S=[cover("45% of AI assistant answers about the news had at least one significant issue, a BBC led study found.","22 public service media organisations in 18 countries tested about 3,000 answers in 14 languages.","European Broadcasting Union and BBC, October 2025"),
  body("Why every automation needs a checkpoint.",["**1. Sourcing.** 31% had serious sourcing problems.","**2. Accuracy.** 20% had major errors, like made up details.","**3. Checkpoint.** A person confirms facts and sources."],"I would open every source."),
  last("This week, spot check an AI output.","Take five answers from your AI tool, find the source for each and mark them right or wrong.","Comment how many of five you think it gets right.")],
 cap="""Any AI output that goes to a customer needs a checkpoint, because even leading assistants get facts and sources wrong far more often than people expect. A study coordinated by the European Broadcasting Union and led by the BBC found that 45% of AI assistant answers about the news had at least one significant issue.

The study involved 22 public service media organisations across 18 countries and tested around 3,000 responses in 14 languages from leading AI assistants. 31% of responses showed serious sourcing problems, meaning missing, misleading or incorrect attribution, and 20% contained major accuracy errors such as made up details or outdated information. The result held regardless of language or country.

For an automated workflow that means the AI should not be the last step. If an agent drafts a quote, a reply or a summary, add a checkpoint where a person or a second check confirms the numbers and opens the source. Spot checking five outputs a week costs minutes and catches the pattern early.

However, this study asked about news and current events, which is harder than many routine business tasks, and models are updated often so the percentages will change. The habit of checking still makes sense.

I would ask the AI for its source every time and open it before I trust it.

Comment how many of five you think it gets right.

Sources: European Broadcasting Union and BBC, News Integrity in AI Assistants (22 October 2025).

"""+H)
for n,p in P.items():
    out=f'/tmp/p12/Post{n}_Carousel_v3.pdf'
    try:
        build(out,p['title'],p['S'],p['pal'])
        open(f'/tmp/p12/caption_{n}.txt','w').write(p['cap'])
        print(n,'built')
    except ValueError as e: print(n,'ERR',e)
