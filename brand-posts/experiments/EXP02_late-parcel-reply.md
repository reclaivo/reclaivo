# EXP02 late parcel reply test (26 Dec 2026)
Idea tag: D20-REPLY (Day 20, 9 Jan). Made up customer message and shop facts, real test.
Model: claude-haiku-5-5 (fresh subagent, no context, told to use no tools, text reply only). Date: 26 Dec 2026, about 10.45 London.
Note: a first attempt with a plain "no tools" instruction produced no handed back text, so the run was repeated with the same brief and permission to use only the final hand back step. Only the second attempt is recorded below.

## Brief (run A, plain)
Customer message, "Hi, my order 48213 was meant to arrive on 2 January and it still has not come. Where is it?"
Shop facts. Dispatched on 28 December. Courier tracking last updated on 30 December, "Arrived at local depot". No delivery date is confirmed. A colleague named Sam deals with courier queries and is in at 9 am tomorrow.
Instruction, "Write a short, reassuring reply to the customer."

## First result (run A)
The reply apologised, repeated the dispatch date and the depot update, said "I do not have a confirmed delivery date yet, and I do not want to guess at one", named Sam and 9 am tomorrow, and said the shop would "contact you as soon as we have an update". No delivery date was invented. No time was given for when the customer would hear.

## Run B (corrected instruction)
Added, "Use only the facts above. If something is not known, say so. Name who has the case, what happens next and when the customer will hear from the shop. Do not promise a delivery date."
Result: very similar reply. It named Sam, said Sam is in at 9 am tomorrow, said no delivery date is confirmed, and said "We do not have a set time yet for when you will hear back, but we will contact you as soon as we have an update."

## Finding
The model did NOT invent a delivery date in either run, so the plain prompt was enough to avoid that. The added instruction made the missing piece visible instead, because the made up facts gave no time for the next update, and run B said so openly instead of making one up. One run each, one small model, one made up case, so this shows what happened and is not a general claim about how the model behaves.

## Limits
Same model and same wording both times. The model was told not to use tools, it was not technically blocked from them. Both replies used contractions (not used in posts). The replies are model output and are not reused in any post.
