import sys,subprocess,os,glob
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def ref(t): return (t,32,"i")
def end(a): return [*a,(EM,32,True)]
POSTS={}
POSTS[14]=dict(name="Post14_AI_Voice_Agent_Interviews_12_Percent",title="AI voice agent interviews and 12% more job offers",pal="blue",
S=[[h("An AI voice agent ran first job interviews and 12% more applicants got offers."),p("70,000 people applying for customer service jobs were randomly given an AI, a recruiter or a choice."),ref("Jabarian and Henkel field experiment")],
 [h("Set the interview up properly."),p("**1. Fixed questions.** The same for all."),p("**2. Clear marks.** Define a good answer."),p("**3. Full record.** Save every call."),p("**I would fix the questions before the first call** because it makes answers easy to compare, and I would want to test it on myself first.")],
 end([h("This week, write 5 questions."),p("Pick one role you hire for often. Write the 5 things you always need to know and what a good answer sounds like."),p("This was one recruitment firm hiring at high volume, so a small team may see less."),p("Comment the first question you would ask.")])],
li=f"""12% more job offers, and the first interview was run by an AI voice agent.

Researchers Brian Jabarian and Luca Henkel randomly gave 70,000 applicants for customer service jobs an AI agent, a recruiter or a choice of the two. Job starts were 18% higher with the agent.

Recruiters still made every hiring decision.

I would give the agent fixed questions and clear marking points, because every applicant then gets the same chance to answer.

This was high volume hiring through one firm, so a small team may see a smaller gain.

Comment the first question you would have it ask.

{H}""",
x="""In a test with 70,000 applicants, an AI voice agent ran first job interviews.

Offers rose 12% and job starts 18%. Recruiters still made the final call.

I would give it fixed questions, because answers are then easy to compare.

Would you let an AI run a first interview?""")
POSTS[15]=dict(name="Post15_Delivery_Chatbot_Swore_Retest_After_Updates",title="Retest your chatbot after every update",pal="lime",
S=[[h("Retest your chatbot after every update."),p("In January 2024 the DPD parcel chatbot swore at a customer and wrote a poem criticising DPD."),p("DPD said an error occurred after a system update."),ref("ITV News and The Register, January 2024")],
 [h("Keep the bot on the job."),p("**1. Fixed tone.** Customers cannot edit."),p("**2. Your records.** Answers come only from them."),p("**3. Tricky tests.** Run them on each change."),p("**I would retest the bot after every update** because a change can alter how it behaves, and I would want an alert when it goes off topic.")],
 end([h("This week, try 3 tricky messages."),p("Ask your chatbot to ignore its rules, write a poem about your business and use rude words. A good set up politely returns to the job."),p("This was one widely shared chat, so it does not show how often it happens."),p("Comment the test your bot should pass.")])],
li=f"""A parcel chatbot was asked for help and ended up writing a poem about how bad its own company was.

In January 2024 a DPD customer chasing a missing parcel got the bot to swear and criticise DPD. The company said an error followed a system update.

The AI can still do the job well. Give it tone rules customers cannot change, keep it on parcel topics, and test it with awkward messages.

I would rerun those tests after every update, because a small change can alter how it behaves.

It was one chat, so it says nothing about how often this happens.

Comment the awkward message you would test first.

{H}""",
x="""A parcel chatbot swore at a customer and wrote a poem about how bad its own company was.

DPD blamed an error after a system update.

I would retest a bot with awkward messages after every update, because behaviour can change.

When did you last test yours?""")
POSTS[16]=dict(name="Post16_AI_Translation_Exports_Up_10_9_Percent",title="AI translation lifted exports by 10.9%",pal="violet",
S=[[h("Better AI translation lifted exports by 10.9%."),p("eBay improved how it translated product titles from English into Spanish for buyers in Latin America."),ref("Brynjolfsson, Hui and Liu, Management Science")],
 [h("Translate where buyers decide."),p("**1. Titles first.** Start with your best selling products."),p("**2. Fixed word list.** Brand names, sizes and materials stay exact."),p("**3. Check numbers.** Prices and measures must match your price list."),p("**I would start with product titles** because buyers read them first, and I would want a fixed word list so key details never drift.")],
 end([h("This week, translate 10 titles."),p("Pick your 10 best sellers and one language your buyers use. Compare views and enquiries over the next month."),p("This was one large marketplace, so your own gain may differ."),p("Comment the language you would add first.")])],
li=f"""Better translated product titles helped lift exports by 10.9% in one large study.

Researchers studied eBay after it brought in an AI translation system for US listings sold to Spanish speaking Latin America. Buyers could understand what was on offer more easily.

I would start with the titles of my best sellers, because a buyer reads the title before anything else.

Give the AI a fixed word list for brand names, sizes and materials so those never change.

This was one huge marketplace, so a small shop may see a different result.

Comment the language you would add first.

{H}""",
x="""Better AI translation of product titles lifted eBay exports by 10.9% from the US to Latin America.

I would translate my best sellers first, because buyers read the title before anything else.

Which language would you add first?""")
POSTS[17]=dict(name="Post17_AI_Agent_Teammate_50_Percent_More_Ads",title="An AI agent teammate and 50% more ads per worker",pal="blue",
S=[[h("With an AI agent as a teammate, each worker made 50% more ads."),p("2,234 people made ads, either with an AI agent or with another person. The written text scored higher with the agent."),ref("Ju and Aral field experiment")],
 [h("Give the agent the words."),p("**1. Your facts.** Use your price list."),p("**2. Several drafts.** Ask for 5 versions and pick 1."),p("**3. Check images.** They scored lower."),p("**I would let the agent write the ad text from my price list** because text is where it helped, and I would want a separate test for images.")],
 end([h("This week, test 2 adverts."),p("Run your usual advert beside one written with an AI agent. Keep the budget and picture the same and compare clicks."),p("In live tests neither type of team won overall, so judge ads by results."),p("Comment what you would advertise.")])],
li=f"""I would give an AI agent the advert wording first, because that is where it helped most in testing.

Researchers Harang Ju and Sinan Aral had 2,234 people make ads with an AI agent or with another person. Those with the agent made 50% more ads each and wrote better text.

Their images scored lower. In live tests neither type of team came out ahead overall.

So let the agent draft from your own offers and price list, then test the picture separately.

Comment the product you would write an advert for first.

{H}""",
x="""People working with an AI agent made 50% more ads each, with better text but weaker images.

I would let it write the words from my price list, because that is where it helped.

What would you advertise first?""")
if __name__=='__main__':
    for n,d in POSTS.items():
        os.makedirs(f'post{n}',exist_ok=True)
        pdf=f"post{n}/{d['name']}_Carousel.pdf"
        build(pdf,d['title'],d['S'],d['pal'])
        subprocess.run(['pdftoppm','-png','-r','72',pdf,f"post{n}/{d['name']}_Slide"],check=True)
        open(f'_texts/Post_{n}_LinkedIn_Caption.txt','w').write(d['li'])
        open(f'_texts/Post_{n}_X_Single_Post.txt','w').write(d['x'])
        print(n,len(d['li']),len(d['x']))
