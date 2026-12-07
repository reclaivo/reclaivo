import sys; sys.path.insert(0,'/home/claude/build')
from cardlib import build
F=54
S=[
 [("**The average UK small business uses 52 digital tools and 27 logins.**",56,False),("Nine in ten retype data between them, which adds up to about **19 working days** a year.",44,False),("Sage, The \u00a331bn tech tangle, 2026",32,"i")],
 [("**Four ways to connect two tools.**",44,False),("**1. Built in link.** Check the integrations page of tools you already pay for.",44,False),("**2. Automation tool.** Zapier or Make: when this happens in one app, do that in another.",44,False),("**3. Export and import.** Move a file between the tools on a regular schedule.",44,False),("**4. Custom code.** Use the tools' APIs. This needs a developer.",44,False),("I would try them in that order.",44,False)],
 [("**This week, find your first retype.**",44,False),("Trace one customer from enquiry to invoice and write down every place their details are typed.",44,False),("Comment the two tools in your business that you think could be automated or that need a link between them.",44,False),("Sources in the caption",32,"i"),("For business enquiries: connect@abyanhammad.com",32,True)],
]
build(sys.argv[1],"How UK small businesses can stop retyping data between tools",S,"violet")
