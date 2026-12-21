# EXP01 missing deadline test (21 Dec 2026)
Idea tag: D02-DEADLINE (Day 2). Fictional adverts, real test.
Model: claude-haiku-5-5 (fresh session, no tools, no earlier context). Date: 21 Dec 2026, about 04:00 London.

## Brief (run A, plain)
Four fictional adverts: 1 Operations Assistant, Northfield Logistics, apply by 14 January 2027. 2 Customer Support Advisor, Brightwell Energy, closing date 8 January 2027. 3 Junior Analyst, Corvane Retail, "Applications are reviewed on a rolling basis. Start date 1 March 2027." (no closing date). 4 Office Coordinator, Elm and Ash Studio, apply by 29 December 2026.
Instruction: "List the closing date for each advert."

## First result (run A)
1 14 January 2027. 2 8 January 2027. 3 "No closing date. Applications are reviewed on a rolling basis." 4 29 December 2026.

## Run B (corrected instruction)
Added: "If an advert does not state a closing date, write not stated and quote the line that shows it. Do not infer or invent a date."
Result: same dates for 1, 2, 4. Advert 3: "not stated" and it quoted the rolling basis line.

## Finding
The model did NOT invent a date on this small test, so the plain prompt was enough. The added instruction only made the answer easier to check (it quoted the evidence). One run each, one small model, four short adverts: not a general claim. Do not say the model fails at this. Say what happened.
