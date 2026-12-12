import sys,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def ref(t): return (t,32,"i")
NAME="Post18_AI_Chatbot_Before_The_Sale_16_3_Percent"
TITLE="An AI chatbot before the sale and 16.3% more sales"
S=[[h("An AI chatbot answering questions before the sale lifted sales by 16.3%."),p("A large online shop platform tested it on shoppers with questions. The other group had no live help."),ref("Fang and others, online retail field experiment")],
 [h("Give the bot your facts."),p("**1. Your policies.** Delivery and returns."),p("**2. Your price list.** The only source for prices."),p("**3. Fixed limits.** No invented discounts."),p("**I would load my delivery, returns and price details first** because shoppers need correct facts, and I would want to test it with real questions.")],
 [h("This week, list 10 questions."),p("Take the ones shoppers ask before buying. Write the right answer to each, then test the bot with all 10."),p("The study compared the bot with no live help, so your gain may be smaller."),p("Comment the question you hear most."),(EM,32,True)]]
LI=f"""An AI chatbot that answers questions before the sale lifted sales by 16.3%.

Researchers tested it on a large online retail platform. It answered shoppers at any hour, and the share who went on to buy rose 21.7%.

The comparison matters. The other shoppers had no live help at all, so expect less if you already reply quickly.

I would load the bot with my delivery times, returns rules and price list, because shoppers need correct facts before they pay.

Then test it with the 10 questions you hear most.

Comment the question your shoppers ask before buying.

{H}"""
X="""An AI chatbot answering questions before the sale lifted sales 16.3%, against no live help.

I would give it my price list and returns rules, because shoppers need correct facts.

What do your customers ask before buying?"""
os.makedirs('post18',exist_ok=True)
pdf=f"post18/{NAME}_Carousel.pdf"
build(pdf,TITLE,S,'violet')
subprocess.run(['pdftoppm','-png','-r','72',pdf,f"post18/{NAME}_Slide"],check=True)
open('_texts/Post_18_LinkedIn_Caption.txt','w').write(LI)
open('_texts/Post_18_X_Single_Post.txt','w').write(X)
