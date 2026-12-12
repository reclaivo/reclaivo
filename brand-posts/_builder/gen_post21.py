import sys,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
H="#AIAutomation #AIAgents #SmallBusiness"
def h(t): return ("**"+t+"**",50,False)
def p(t): return (t,44,False)
def ref(t): return (t,32,"i")
n=21
name="Post21_Top_10_Companies_Hold_41_Percent_Of_The_S_and_P_500"
S=[[h("10 companies now hold 41% of the S&P 500."),p("Most are big tech names tied to AI. Nvidia alone is about 8% of the whole index."),ref("The Kobeissi Letter, May 2026")],
 [h("What that tells a small business."),p("**Investors are betting on AI.** About 41 cents of every dollar in the index goes into these 10 firms."),p("**The tools reach you next.** Booking, invoicing and follow ups are jobs an AI agent can already take on."),p("**I would not wait for the market to settle** because one small task can be tested this week, and I would want to review its work first.")],
 [h("This week, pick one repeat task."),p("Choose a job you do every week, such as chasing late invoices. Test an AI agent on it for 7 days."),p("Market size does not prove a tool will suit your business."),p("Comment the task you would hand over."),(EM,32,True)]]
li=f"""Where the stock market puts its money tells you where business tools are heading.

The 10 largest US stocks now make up a record 41% of the S&P 500, according to The Kobeissi Letter in May 2026. Nvidia alone is about 8% of the index.

For a small business that does not mean you should buy shares. It means AI tools are getting a lot of investment, and the ones for booking, invoicing and follow ups will keep improving.

I would test one repeat task with an AI agent this week, because a small test costs little, and I would check its work before trusting it.

This is a market snapshot, not proof that a tool will suit your business.

Comment the task you would hand over first.

{H}"""
x="""10 companies now hold 41% of the S&P 500, and Nvidia alone is about 8%.

Money is clearly going into AI.

I would test one repeat task with an AI agent this week, because a small test costs little.

Which task would you hand over first?"""
os.makedirs(f'post{n}',exist_ok=True)
pdf=f"post{n}/{name}_Carousel.pdf"
build(pdf,"Top 10 companies hold 41% of the S&P 500","" and S,"lime") if False else build(pdf,"Top 10 companies hold 41% of the S&P 500",S,"lime")
subprocess.run(['pdftoppm','-png','-r','72',pdf,f"post{n}/{name}_Slide"],check=True)
open(f'_texts/Post_{n}_LinkedIn_Caption.txt','w').write(li)
open(f'_texts/Post_{n}_X_Single_Post.txt','w').write(x)
print(len(x))
