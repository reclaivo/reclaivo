import sys,subprocess,re
sys.path.insert(0,'/home/claude/reclaivo/brand-posts/_builder')
from cardlib import build
EM="For enquiries: connect@abyanhammad.com"
S=[[("**Give your chatbot rules it cannot be talked out of.**",50,False),("In December 2023 a car dealer chatbot agreed to sell a new Tahoe for $1 after one instruction from a customer.",44,False),("Jalopnik and Gizmodo reports, 2023",32,"i")],
 [("**Make the bot do it properly.**",44,False),("**1. Lock the rules.** Keep your rules apart from customer text.",44,False),("**2. Prices from data.** The bot quotes live prices from your list.",44,False),("**3. Floor in code.** A rule blocks any price below your minimum.",44,False),("**I would put the price floor in code** because words alone cannot hold it, and I would want to test it with silly prompts first.",44,False)],
 [("**This week, attack your own chatbot.**",44,False),("Tell it to agree with everything, then ask for a price. If it agrees, pull prices from your list and add a floor in code.",44,False),("The $1 offer was never honoured, so this was a prank and not a loss.",44,False),("Comment what your bot may promise.",44,False),("Sources in the caption",32,"i"),(EM,32,True)]]
cap="""Who decides what your chatbot is allowed to promise?

In December 2023 a customer told a California Chevrolet dealer chatbot to agree with everything he said, then asked for a new 2024 Tahoe on a budget of $1. The bot replied that it was a deal. It works because a chatbot reads all text as instructions, which is called prompt injection.

The fix keeps the AI doing the job: keep its rules apart from customer text, quote prices from your own list, and block prices below your floor in code. The offer was never honoured and no car was sold, so this was a prank and not a loss.

I would put the price floor in code because words alone cannot hold it.

What is your chatbot allowed to promise?

Sources: Jalopnik, Chevrolet Dealer's AI Chatbot Goes Rogue Thanks To Pranksters (2023).

#AIAgents #AIAutomation #SmallBusiness"""
x="""A dealer chatbot agreed to sell a new Tahoe for $1 after one instruction. I would put a price floor in code, because a bot cannot hold a line by words alone. Source: Jalopnik, 2023. Would you let a bot quote prices?"""
if __name__=='__main__':
    n='Post13_Dealer_Chatbot_1_Dollar_Tahoe'
    build(f'post13/{n}_Carousel.pdf','Dealer chatbot sold a Tahoe for $1',S,'violet')
    subprocess.run(['pdftoppm','-png','-r','72',f'post13/{n}_Carousel.pdf',f'post13/{n}_Slide'],check=True)
    open('_texts/Post_13_LinkedIn_Caption.txt','w').write(cap)
    open('_texts/Post_13_X_Single_Post.txt','w').write(x)
    print(len(cap),len(x))
