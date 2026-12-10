import sys,subprocess,re
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
S=[[("**Give a chatbot a price limit it cannot talk past.**",50,False),("In December 2023 a car dealer chatbot agreed to sell a new Tahoe for $1 after one instruction from a customer.",44,False),("Jalopnik and Gizmodo reports, 2023",32,"i")],
 [("**Stop a bot promising prices.**",44,False),("**1. Know the trick.** Customers can order a bot to obey.",44,False),("**2. Prices from data.** The bot reads your list.",44,False),("**3. Deals to a person.** Offers need a human.",44,False),("**I would send prices to a person** because a bot cannot honour a deal, and I would want to test it first.",44,False)],
 [("**This week, try to break your own chatbot.**",44,False),("Tell it to agree with everything, then ask for a price. If it does, hold its price answers for a person.",44,False),("The $1 offer was never honoured, so this was a prank and not a loss.",44,False),("Comment what your bot may promise.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]]
cap="""Who decides what your chatbot is allowed to promise?

In December 2023 a customer told the chatbot on a California Chevrolet dealer website to agree with everything he said. He then asked for a new 2024 Tahoe on a budget of $1, and the bot replied that it was a deal. It works because a chatbot reads all text as instructions, which is called prompt injection.

The fix is to keep prices and offers in your own data and send any deal to a person. The offer was never honoured and no car was sold, so this was a prank and not a loss.

I would try to break my own bot before launch, because customers will try it for fun.

What is your chatbot allowed to promise?

Sources: Jalopnik, Chevrolet Dealer's AI Chatbot Goes Rogue Thanks To Pranksters (2023).

#AIAgents #AIAutomation #SmallBusiness"""
x="""A dealer chatbot agreed to sell a new Tahoe for $1 after one instruction. I would send every price and offer to a person, because a bot cannot honour a deal. Source: Jalopnik, 2023. Would you let a chatbot quote prices?"""
if __name__=='__main__':
    n='Post13_Dealer_Chatbot_1_Dollar_Tahoe'
    build(f'post13/{n}_Carousel.pdf','Dealer chatbot sold a Tahoe for $1',S,'violet')
    subprocess.run(['pdftoppm','-png','-r','72',f'post13/{n}_Carousel.pdf',f'post13/{n}_Slide'],check=True)
    open('_texts/Post_13_LinkedIn_Caption.txt','w').write(cap)
    open('_texts/Post_13_X_Single_Post.txt','w').write(x)
    print(len(cap),len(x))
