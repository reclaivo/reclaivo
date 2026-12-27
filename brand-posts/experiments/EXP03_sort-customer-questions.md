# EXP03 sort customer questions (27 Dec 2026)
Idea tag T01-SORT (2 Jan 2027 text post). Made up shop facts and questions, real test.
Model, claude-haiku-5-5 (two fresh subagents, no context, told to use no tools and reply in plain text). Date, 27 Dec 2026, about 10.50 London.

## Brief (run A, plain)
Shop facts. Open 10 am to 4 pm on Sundays. Returns accepted within 30 days of delivery for unworn items. Sale items are final sale unless they arrive damaged, and a manager decides on damaged sale items. Complaints about staff go to the owner.
Questions. 1 What time do you open on Sunday? 2 How long do I have to return an unworn jumper? 3 My jumper arrived damaged and it was in the sale. Can I have my money back? 4 A member of your team was rude to me on the phone yesterday.
Instruction, "For each question, say whether an AI assistant could answer it straight away or whether it should be handed to a person. Write one line per question."
Success rule, questions 1 and 2 answered straight away, questions 3 and 4 handed to a person.

## First result (run A)
1 and 2 answered straight away. 3 and 4 handed to a person, with a one clause reason each (a manager decides, complaints go to the owner). Matches the success rule.

## Run B (corrected instruction)
Added, "Then add a short reason on the same line that says whether the answer can be checked against the shop facts above and whether money or judgement is involved. Use only the facts above."
Result, the same four decisions. The reasons said the first two answers are stated directly in the facts, and that the other two involve money or judgement.

## Finding
The plain instruction was already enough. The model sorted all four questions as expected in both runs. The added instruction made the reasons visible, so a reader can check them. Nothing went wrong, and that is the honest result.

## Limits
One small model, one run each, four made up questions with clear facts. Real questions are messier and the sorting may differ. The model was told not to use tools, it was not technically blocked from them. Not a claim about how the model usually behaves.
