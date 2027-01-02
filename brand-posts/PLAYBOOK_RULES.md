# PLAYBOOK RULES (21 Dec 2026). THESE BEAT EVERY OLDER RULE IN RULES.md AND WEEKLY_PLAN.md

Abyan chose "Replace": the 14 day playbook "Practical AI and better customer experiences" is now the plan. Sources: Abyan-Playbook.md, Abyan-Algorithm-Companion.md, Claude-Buffer-Brief.md (Runs A, B, C). Old topic lock (AI agents only), old cycle SS and the old hashtag rules are retired.

## Always
- Every reply to Abyan starts with "Abyan!", has no em dashes, ends with a separate "Your next task" section. Posts and captions: no dashes, no apostrophes, full forms (no contractions), British English, digits for numbers, times and prices.
- Never AI slop. No engagement bait, no "comment AI", no sales, no cost breakdowns for the first 2 weeks. No invented work experience, clients, results or screenshots. Never use the word "fictional" anywhere (captions, slides, tables, alt text, video text, voiceover). Just present the example normally; where a label is needed use "made up example", "worked example" or "thought experiment". Never claim a test that was not run.
- NO HASHTAGS on LinkedIn, X or Threads. Threads topic field "AI Threads" stays (topic field, not a hashtag) on every 13:00 Threads post.
- Buffer only. Never touch his own X and Threads posts from Wed 23 Dec 01:00 (he handles them). STRICT CAP (Abyan, 23 Dec 2026): never more than 7 of my posts scheduled per channel in Buffer, the other 3 slots are for his own posts, never fill all 10. Always keep reserves: when my scheduled posts drop to about 3, refill back up to 7 (do not wait until 10 or until empty). GitHub queue (queue/queue.json, post-queue.yml 06:30 and 18:30 UTC) posts first.

## The 13:00 main post (London), one idea on all 3 channels
Day: format and cover (dates: Day 1 = 21 Dec)
1 C1 Would you let AI approve a refund? (post37, done)
2 C2 Which of these three jobs closes first? (post38, done)
3 C3 Two people want the last appointment (post39, done)
4 Image: Make the next step obvious (quote06, done)
5 Video: Your booking moved. Did the reminder? (25 Dec, 20 to 30 s, two calendar cards, explain the old reminder)
6 C1 Can an AI agent organise an entire holiday? (post40)
7 C2 Why ask for my order number twice? (post41)
8 C3 Would this itinerary survive a delay? (post42)
9 Image: A simpler form can beat a smarter bot (quote07)
10 Video: The last train leaves at 22:40 (30 Dec, 25 to 35 s, animate the travel arithmetic: lands 22:10, last train 22:40, 20 min to leave terminal, 15 to platform, arrive 22:45, five minutes late, ask for platform arrival time and a fallback)
11 C1 When does AI make a task slower? (no invented timings; setup, correction, checking; stopwatch protocol)
12 C2 Where is my refund? (rewrite three status messages with clear next steps)
13 C3 A customer asks for something outside policy (a gift return without a receipt; rigid refusal vs human handover)
14 Image: The best question is the one you can check
(SUPERSEDED on 27 Dec 2026 by CONTENT MIX at the bottom of this file, which replaces this 5 day cycle and every video slot.) Then the cycle repeats: 3 carousels, 1 image, 1 video. Day 15 video "Would you let a bot approve this return?", 20 video "Which of these replies would reassure you?", 25 "Find the deadline that does not exist", 30 "What happens if the parcel arrives tomorrow?". Use the 20 editorial briefs and 8 curiosity ideas in the playbook for later cycles.
C1 = text led (question, situation, three decisions, exception, conclusion). C2 = visual walkthrough (problem, sample input, marked up step, output, check, reader instruction). C3 = comparison (same task, criteria, option A, option B, awkward case, judgement). 6 to 9 slides each.

## Slide and caption format
- Photo carousel builder brand-posts/_builder/photocards.py (build_photo). Cover title size 120 plus one italic line (cover has its own text scale). EVERY OTHER SLIDE shares one larger text scale (the largest that fits the 1010 card, aim for 1.3 or more, trim copy rather than shrink text). Check on contact sheet that text is large and inside the card. One random colour photo per post not in photos/USED.md (append after building). Card 90 percent opaque, palette never repeats on consecutive carousels (violet, blue, lime). Last slide: a question plus "For enquiries: connect@abyanhammad.com".
- Generator: brand-posts/_builder/gen_playbook_week.py (REBUILD=1 reuses the same photos). Make the second slide carry the example (put the useful detail early). Put the central insight in the caption.
- Caption: first 2 lines give a useful detail, plain text, ends with one optional question. Never write the word fictional. LinkedIn caption is the master. X gets the same text in full. Threads gets the same text as a 2 part thread split at a paragraph break (500 character limit per part, part 1 carries the media, topic "AI Threads"). Day 1 is a single Threads post (494 characters).
- LinkedIn carousel = ONE multi page PDF, file name and Buffer document title lowercase words joined by dashes, no digits (refund-decision, job-adverts, last-appointment, holiday-agent, order-number-twice, itinerary-delay). X: the first 4 slide PNGs (X maximum). Threads: all slide PNGs. Images/quotes are single images (cardlib.quote_card size 100).
- Add alt text describing the actual visual where supported.
- Videos: only the saved template v2 (brand-posts/video-template/hooks_v2). Frame 0 is the hook card, voiceover from second 0, never says his name, never reuse or regenerate old voiceovers (check ElevenLabs usage first, new voiceover per new video), template never edited. Videos are made up worked examples, labelled "Worked example" if a label is needed.

## News (X only)
At most one verified update per day on X, only if a primary announcement changes a real task. Give the date, who has access, a primary source link, one practical consequence and one limitation. If weak, use the slot for a practical example.

## Profile text (Abyan pastes these himself, Claude cannot edit profiles)
Never touch the LinkedIn headline or the X and Threads bios.

## Measurement
Buffer Insights exports (Run A and B in the brief) are manual. Record shared idea ID (D06-TRAVEL style), 48 hour and 7 day readings. Day 7 review (27 Dec) and Day 14 review (3 Jan): check who can enter the conversation, which examples prompted stories or objections, pick one recurring subject, one format to improve, one to retire.

## Pipeline duties
- Saturday task: top up the next week (13:00 post per playbook day, plus extra week in GitHub queue), no Monid based topic changes: trends are only used to choose practical wording, topic stays practical AI and customer experience.
- Sunday task: verify the next 7 days exist on all 3 channels with correct media, X and Threads text matching LinkedIn, no hashtags, 2 part Threads where needed.
- Friday task: NO NEW VIDEOS (Abyan, 25 Dec 2026, see NO MORE NEW VIDEOS below). It prepares the next single image post instead.

## Playbook audit 21 Dec 2026
- Done: alt text, Buffer tag per idea (D01-REFUND style, see MEASUREMENT_LOG.md), a "Next up" line before the final question on every caption, a public service line on Day 3, mix tally, review dates. post_queue.py sends alt text and tagIds from queue items (tag_id, alt_text) and retries without them if the API refuses.
- Day 10 video script (playbook section 06, voiceover, about 30 s): Would you book this trip? Your flight lands at ten past ten. The last train leaves half an hour later. Now add twenty minutes to get out of the terminal and fifteen to reach the platform. You get there five minutes late. Here is the check I would add to any AI itinerary. Show me when I reach the platform, and tell me what happens if I miss the train. Show a clock at the start, add each interval, keep "Worked example" visible, end on the corrected instruction.
- Open gap: C2 walkthroughs are text slides, the playbook wants a table or marked up diagram. Needs a table slide type in photocards.py.

## Status 21 Dec 2026 (Abyan: reuse old video on Day 5, new videos on Fridays)
- Day 5 (25 Dec) reuses video_2 (chatbot before the sale) with a new no hashtag caption (queue item video2-fri25). New videos are made by the Friday task only: Friday 25 Dec makes Day 10 (30 Dec), Friday 1 Jan makes Day 15 (4 Jan). Slots 30 Dec and 4 Jan are intentionally empty until the video is approved.
- Days 11 to 14 and 16 to 18 are built (generator _builder/gen_playbook_week2.py, post43 to post48, quote08) and sit in queue/queue.json. Day 16 to 18 use editorial briefs 5, 2 and 16. Next to build: Day 19 image, Day 20 video, Day 21 onward from the editorial briefs.
- Every video caption follows the rules above: no hashtags, no dashes, no apostrophes, full forms, first 2 lines a useful detail, one optional question, limits stated.

## Weekly experiment rule (Abyan, 21 Dec 2026, standing)
- The full playbook is in brand-posts/playbook/ (Abyan-Playbook.md, Abyan-Algorithm-Companion.md, Claude-Buffer-Brief.md). Every scheduled task reads PLAYBOOK_RULES.md and the playbook files FIRST and follows them 100 percent, every word. If in doubt, the playbook wins.
- Every week Claude runs ONE real, cheap experiment itself, with no approval stops: a fresh subagent (cheapest model, no tools, no context) given the exact brief, then (where it fits) a second run with the corrected instruction. Made up inputs only, no personal data, nothing booked.
- Save a record in brand-posts/experiments/EXPnn_topic.md: exact brief, model, date, first result, correction, honest finding, limits (the playbook: no experiment claims without records, show first result and correction).
- Use it in that week's main post (a line with model, date and what happened, plus the limit). Report the true result even if the model did nothing wrong. Never claim a test that has no record.
- EXP01 (missing deadline) is used in Day 2 (22 Dec). Next ideas, one per week: timetable clash (itinerary, Day 6/8 week), outside-policy refund reply (Day 13), a form with one missing field (Day 9), compare two chatbot replies on a delay message (Day 12), five approvals (Day 16).
- Abyan reviews results every Sunday report. All automation: Saturday task runs the experiment and builds the posts, Sunday checks it.

## Caption voice (Abyan, 21 Dec 2026, standing, applies with the playbook rules above)
The playbook decides content and limits (no hashtags, no sales, no word "fictional", no invented claims, "Next up" line, one optional question). On top of that, EVERY caption keeps Abyan's own voice:
- HOOK: the first 2 lines (2 sentences) are the hook. They must give a clear useful detail or benefit so people tap "see more". Fast hook, then the detail.
- ABYAN STYLE: full forms always (no contractions, no apostrophes), no dashes, British English, plain spoken, like a person talking. Never AI slop.
- OPINION: one "I would ... because ..." line in every caption, with a real reason, starting with a rotating lead in: "Honestly? I would..." / "Me personally? I would..." / "What would I do? Well, I would..." / "My move? I would..." / "If I had to pick one thing, I would..." / "I would be happy to...". Never two captions in a row with the same lead in. Every "I would" has its own "because". It is a view about how to check or test something, never a claim of authority or results he cannot prove.
- Use "because" naturally. Keep the order flexible, do not repeat the same structure post after post.
- Captions are written by Claude each week this way. Check the first 2 lines and the "I would ... because" line before scheduling.
- Lead in rotation by day (no repeats in a row, video days included): Day 1 Me personally, 2 Honestly, 3 What would I do? Well, 4 My move, 5 If I had to pick one thing, 6 Straight answer, 7 Me personally, 8 Honestly, 9 What would I do? Well, 10 My move (reserved for the Day 10 video), 11 If I had to pick one thing, 12 Straight answer, 13 Me personally, 14 Honestly, 15 What would I do? Well (reserved for the Day 15 video), 16 My move, 17 If I had to pick one thing, 18 Straight answer, then continue the cycle (Day 19 Me personally, and so on).
- Every "I would" in a caption has its own "because". Avoid incidental "I would" phrases without a reason (write "the details to pass on" not "the details I would pass on").

## Table and marked up slides (21 Dec 2026, approved by Abyan)
- C2 posts (same task compared, criteria, before and after, step flows) must use a real table or marked up slide, not text slides. Builder: brand-posts/_builder/tablecards.py (build_mixed with dict slides), example use: brand-posts/_builder/gen_tables.py.
- Cell types: text, ok (tick), no (cross), flag (amber, for not stated or risky), mark (quote with the key words highlighted). First column is bold. Same photo card, 90 percent white, no dashes, no apostrophes, full forms.
- Keep every table to 3 or 4 rows and 3 or 4 columns, short cells, one short note line under it (never the word "fictional").
- Rebuild the PDF and PNGs from the same slides, and write alt text for each slide (table alt text lists the rows in words).
- CARD OPACITY (Abyan, 21 Dec 2026, standing): every photo card is fully opaque, 100 percent (CARD_ALPHA = 1.0 in photocards.py), for all posts, scheduled and future. All posts 37 to 48 were rebuilt that way with gen_tables.py. Never lower it.
- GRAMMAR CHECK (Abyan, 21 Dec 2026, standing): every table row label, slide question and caption sentence must be plain, correct English a reader understands first time. Read each one aloud before building (for example "Does the customer hear the truth?", never "Is the customer told the truth?"). Fix any clumsy passive or odd phrasing before it reaches a slide, caption or alt text.
- RESEARCH (Abyan, 21 Dec 2026): the Friday task collects facts into brand-posts/RESEARCH.md. Read it before writing any post. Label every figure as reported by its named source, never as our own test. Comparison posts (C3) are always real table slides.

## WORD BAN (Abyan, 21 Dec 2026, 04:30)
- NEVER use the word "fictional" (or "Fictional") in any post, caption, slide, table note, image text, alt text, video text or voiceover, on any channel. Just show the example normally. Before building or scheduling anything, grep the texts, builder scripts and queue for it and fix any hit. Existing posts and carousels were cleaned and rebuilt on 21 Dec.

## MISSING METRICS (Abyan, 21 Dec 2026, 04:37)
- Pull every metric Buffer gives (get_aggregated_post_metrics, list_posts includeMetrics) into brand-posts/MEASUREMENT_LOG.md. Anything Buffer cannot give (follows, saves, some LinkedIn or X figures) is marked "missing" and asked for ONCE, on Friday, in the same message where the Friday task sends him the video for approval: a short list of exactly which numbers are missing and which Insights export to send. Do not ask on other days.

## ABYAN'S OWN VIEWS (interview, 21 Dec 2026, 04:40). Use these in the "I would" lines and judgement posts. Only these are his views; never invent others.
- AI in customer help: it depends on risk. AI for simple, low risk steps; a person where money, upset customers or real consequences are involved.
- Biggest customer pet hate: being stuck with a bot, with no way to reach a person.
- Worst experience he names: AI closing tickets without actually resolving the issue.
- Belief: AI can raise productivity to a very high standard and save time. He is unsure of the details, so write it as his view, never as a measured fact, and never invent numbers for it.
- Voice rule: opinions must sound like him (plain, first person, "I would ... because ..."). No made up personal stories or experiences beyond the ones above. Do not claim he worked at any company or ran any test he did not run.

## VARIED PHRASING (Abyan, 21 Dec 2026, 04:39). THIS REPLACES the rotating lead-in list in "Caption voice" and in every task prompt.
- Do NOT use labelled openers such as "Honestly?", "Me personally?", "What would I do? Well,", "My move?", "Straight answer?" or "If I had to pick one thing,". They looked repetitive. Existing posts and the queue were rewritten without them.
- Write his opinion in plain sentences in the first person, using different sentence shapes from post to post, for example: "I would X, because Y." / "My rule is X, because Y." / "I check X before Y." / "The test I trust is X." / "I would be happy for X, however I would prefer Y, because Z." / "I would feel more comfortable if X, because Y." / "I would like X, because Y."
- Never the same sentence shape in two consecutive posts. The "because" is optional. The kind opinion pattern in KIND OPINIONS ONLY wins over this line, so "I would be happy for X, however I would prefer Y, because Z" is allowed in any caption, but vary the shape between consecutive posts.
- Ground it in his views (see ABYAN'S OWN VIEWS): depends on risk, AI for simple low risk steps and a person for money or upset customers, hates being stuck with a bot, dislikes AI closing tickets without resolving them.
- The Sunday check must NOT flag a missing "I would ... because" line or a missing lead-in. It checks only that there is one clear personal opinion line.

## LESSON LINE (Abyan, 21 Dec 2026, 07:41, corrected 07:45). Standing, every caption.
- Every caption has ONE short line that starts with the words "Lesson learned", placed just before the "Next up:" line. It is a takeaway from the example, never a personal story or an invented "I learned the hard way".
- Abyan's own examples of the shape: "Lesson learned, always this." and "Lesson learned, 3 things matter." The label is ALWAYS "Lesson learned" (with a colon or a comma). NEVER use "Do this, not that" or "Do this: X. Not that: Y." (he rejected it, it was only his example of other wording).
- Vary what follows the label (a rule, a number of things that matter, an "always" line), keep it under about 100 characters, full forms, no dashes, no apostrophes, British English. It must follow from the example and claim no results he cannot prove.
- It is separate from the opinion line (his view) and must not repeat it word for word.
- Threads: each part must stay under 500 characters; move the lesson line to part 2 if needed (order stays the same as LinkedIn).
- The Sunday check flags a caption with no "Lesson learned" line and any caption containing "Do this:" or "Not that:".

## NO COLONS (Abyan, 21 Dec 2026, standing)
Never use the colon character anywhere in captions, alt text, slide text or replies. Write "Lesson learned, ..." and "Next up, ..." with a comma. Write times in words style such as 10.40 pm, never 22:40. Rewrite sentences that would need a colon (for example "they are X, Y and Z" or two short sentences). The Sunday check flags any colon in a caption or alt text.

NO COLONS, extended (Abyan, 21 Dec 2026, 07:49). Applies to every future caption, alt text, slide image, PDF text, table slide, video on screen text, subtitle and voiceover script. Times are written like 10.40 pm, never 22:40. The older "colon or comma" wording in any task prompt is void, use a comma. Existing already built slides and the Day 5 video are left as they are. The Friday, Saturday and Sunday tasks must grep new captions, alt text and slide text for the colon character before scheduling, and fix any hit.

## NO "NEXT UP" (Abyan, 22 Dec 2026, standing, overrides every older line and task prompt)
Never write "Next up" anywhere. No teaser line for the following post in captions, alt text, slides, video text or replies. Remove the old requirement of a "Next up" line. The "Lesson learned" line now sits just before the final question. The Sunday check flags any "Next up" in a caption, alt text or slide.

## NICHE ONLY (Abyan, 22 Dec 2026, standing)
Every post must sit inside his two niches, practical AI and better customer experiences (support, refunds, bookings, handovers, forms, chatbots, agents, automation, how small businesses serve customers). No general productivity, job hunting, study or life advice posts. The old "everyday or student" slot in the production mix is replaced by a practical AI or customer experience post. Before scheduling, each post must pass the test "is this about using AI well or about serving customers well". The Sunday check flags any scheduled post that fails it and reports it to Abyan.

## Calendar change (Abyan, 22 Dec 2026, approved)
Day 4 (24 Dec) is now post43 "When does AI make a task slower?" (the old job seeker quote06 was off niche and is retired). Day 11 (31 Dec) is now post49 "Should a chatbot ever say I do not know" (queue item post49-thu31, tag D11-NOTKNOW, PDF honest-gap). Do not flag or revert these two changes. Slots 30 Dec and 4 Jan stay empty until the Friday task makes the video and Abyan approves it.


## KIND OPINIONS ONLY (Abyan, 22 Dec 2026, now and in future)
- NEVER write a strict or absolute opinion in a caption, slide, video or reply. No "I want", "must", "always", "never", "only a person can", "still fails", "is not a plan", "I refuse".
- Write opinions kindly and softly, using the pattern "I would be happy for X, because Y. However, I would prefer Z, because W." Other kind shapes are fine, for example "I would feel more comfortable if X, because Y." / "I would like X, because Y." / "X tends to ..., so I would prefer ...".
- Use softer verbs for claims, for example "may", "can", "tends to", "often", never a flat "always", "never" or "cannot" about what people or tools do.
- Example (Abyan wrote this one) "I would be happy for the assistant to find the order and draft the update because both are easy to check. However, I would prefer the refund being handled by a person after checking delivery and policy because that step moves money."
- Lesson learned lines follow the same rule (no "always" or "never").
- The Sunday check must flag any strict opinion line and rewrite it in the kind pattern in Buffer and in queue/queue.json.

## STRICT RULE, KIND OPINIONS (Abyan, 23 Dec 2026, saved as a strict rule, now and in future)
This rule beats every other line in this file and in the playbook. It was broken on 23 Dec 13.00 (the barber post said "I check availability again before confirming", "it tells the second customer the truth" and "a quick yes that turns into a no costs more trust than a slower truth").
- No strict or absolute opinion, claim or habit statement anywhere in a caption, Threads part, slide, alt text, video text or voiceover. Banned shapes include "I check", "I always", "I never", "I want", "must", "is the only", "is not a plan", "costs more", "tells the truth", "the best X is Y", and bare imperatives in a Lesson learned line.
- Opinions use "I would be happy for X because Y. However, I would prefer Z because W." Other claims use "may", "can", "tends to", "could". Lesson learned lines use the shape "Lesson learned, doing X may help with Y."
- Before any post is built, queued or scheduled, read EVERY part of EVERY channel copy (LinkedIn, X and each Threads part) and the Lesson learned line, and rewrite any hit. Never mark a post clean without reading it line by line.

## NO MORE NEW VIDEOS (Abyan, 25 Dec 2026, STRICT)
Abyan made 5 videos in total. 2 are posted and 3 are still waiting. Never make, generate or schedule any new video, and never ask him for video approval or voiceover permission. The 3 waiting videos stay exactly as they are. Once they are posted, the feed is carousels and single image posts only. Every playbook slot marked Video that is not one of those 3 waiting videos (Day 10, 15, 20, 25, 30 and later cycles) becomes a single image post on an on niche brief from the playbook, following all caption, kind opinion, no colon and Buffer cap rules. The cycle is now set by CONTENT MIX below. The Friday task prepares the next single image post and does the weekly research only.

## Status 26 Dec 2026 (Saturday task)
- Built and queued Day 10 (quote09), Day 15 (quote10), Day 19 to 25 (quote11, quote12, post50 to post52, quote13, quote14), tags D19 to D25 created. Generator brand-posts/_builder/gen_playbook_week4.py (END slide written without a colon). EXP02 recorded in experiments/EXP02_late-parcel-reply.md and used in the Day 20 caption.
- Next to build, Day 26 onward (15 Jan), cycle is 3 carousels then 2 single images. Old queue items with strict words in slide images (post41, post45, post49) are left for the Sunday check. post48 caption was softened.

## CONTENT MIX V2 (Abyan, 27 Dec 2026 16.56, STRICT, replaces the carousel mix, the 5 day cycle and every video slot)
CAROUSELS ARE RETIRED. Every image post is ONE single 1080x1350 PNG. The 13.00 main post follows this 6 day order, then repeats, starting Fri 1 Jan 2027.
1 Twitter card (white tweet card on topo background, original design, NO subheading, short text, one **bold** key phrase)
2 Text only post (no media on any channel)
3 Quote image (text only on faint mono topo background, size 104)
4 Text only post
5 iMessage image (cropped message thread, see below)
6 Text only post
- A text post sits between every image post. Never two image posts in a row.
- Twitter card colours ALTERNATE in turn, violet then blue then lime then violet again, on every Twitter card post.
- TEMPLATES (approved by Abyan 27 Dec 2026). Builder brand-posts/_builder/styles.py (twitter_card, quote_image, imessage_image). Samples brand-posts/templates (style1_twitter_card.png, style2_quote.png, style3_imessage.png, pfp.png is his profile picture for iMessage). Generator example brand-posts/_builder/gen_ai_posts.py. Always view the PNG with the Read tool before scheduling.
- iMessage image rules. Looks like a cropped screenshot of a real thread, no status bar, no header, no name, no input bar. Received messages carry his profile picture, sent bubbles blue, a cut off bubble at the top, a time stamp such as Today 2:37 pm. The colon is allowed ONLY inside this image time stamp. Keep 4 or 5 short natural messages.
- TOPICS (STRICT, 27 Dec 2026). Only AI agents, AI automation, AI, big tech and big AI brands (OpenAI, Google, Microsoft, Anthropic, Klarna, Air Canada style company cases). NEVER small everyday retail examples such as refunds, order numbers, shops or deliveries. Every post must be valuable, engaging and a reason to follow him, and follow the playbook (hook, verified facts, kind opinion, one Lesson learned line, one question).
- RESEARCH RULE. Search the web first, use only facts confirmed by two or more sources, name the source and date of every figure. Keep a source list in brand-posts/AI_FACTS.md.
- Text posts follow every caption rule (hook in the first 2 lines, full forms, no apostrophes, no dashes, no colons, no hashtags, British English, ONE kind opinion line, the Lesson learned line, one question). Up to about 1000 characters so Threads splits into 2 parts of at most 500.
- Queue item for a text post has media [] and no alt_text. Each post gets its own Buffer tag named N## and a short word (N01 to N14 exist for 1 to 14 Jan 2027, continue N15 onward).
- Queue item ids keep their old names for already scheduled posts (post44-thu01, text01-sat02, post45-fri02), the state file uses them.
- The 3 already made videos stay untouched. NO MORE NEW VIDEOS still stands.
- Calendar 1 to 14 Jan 2027 is built. 1 card (violet), 2 text, 3 quote, 4 text, 5 iMessage, 6 text, 7 card (blue), 8 text, 9 quote, 10 text, 11 iMessage, 12 text, 13 card (lime), 14 text. Next to build is 15 Jan, which restarts the order with a card in the next colour after lime, which is violet.
- Posts already scheduled 25 to 31 Dec are left as they are.

## Status 27 Dec 2026 (Sunday check)
- Softened strict wording in D09 (29 Dec, all 3 channels in Buffer and queue), post47, post48, quote08 and text06 in the queue. Rewrote text01 (2 Jan) around EXP03 (experiments/EXP03_sort-customer-questions.md) so this week has its experiment line. Day 7 review is in MEASUREMENT_LOG.md.
- Open, slide image text with strict or imperative lines (post41 slide 5, post42 slide 4, post45 slide 5, post47 slide 4, post48 slide 5, post49 slides 6 and 7, quote07, quote08) needs a rebuild and re-upload, Abyan to decide.
- post41 (27 Dec) and post44 (1 Jan) cannot fit a 2 part Threads split at paragraph breaks without cutting the shared copy, so they stay 3 parts.

## KEYWORDS AND AUDIENCE (Abyan, 27 Dec 2026, STRICT)
- Goal, the posts reach people who care about AI agents, AI automation and big tech AI (founders, operators, product and tech leaders).
- Put the main keyword in the first line of every caption and on the image text where it fits (AI agents, agentic AI, AI automation, plus the brand name such as Gartner, Klarna, OpenAI, Google, Microsoft, Anthropic). Use 2 or 3 related keywords naturally in the body (for example AI agents, automation, enterprise AI, MCP, customer support, workflows). No hashtags, no keyword stuffing, it must read like a person.
- Every post must teach something concrete and useful (what happened, why it matters, one step the reader can take) and follow the Lara Acosta style listing and hook rules in the playbook (short hook, white space, one idea per post, one question).
- Name the audience in the hook or question where natural (for example "If you are building AI agents" or "Founders using AI automation").

## START DATE CORRECTION (Abyan, 27 Dec 2026 17.11, STRICT)
The CONTENT MIX V2 started TOMORROW, Mon 28 Dec 2026, not 1 Jan. Any prompt or note that says the cycle starts Fri 1 Jan is outdated. Built calendar, 28 Dec N01 card violet, 29 text, 30 quote, 31 text, 1 Jan iMessage, 2 Jan text, 3 Jan card blue, 4 Jan text, 5 Jan quote, 6 Jan text, 7 Jan iMessage, 8 Jan text, 9 Jan card lime, 10 Jan text. NEXT TO BUILD is Mon 11 Jan 2027, a quote image, then 12 Jan text, 13 Jan iMessage, 14 Jan text, 15 Jan Twitter card in violet, and so on. The retail posts that were in Buffer for 28 to 31 Dec were replaced by N01 to N04 on all channels.
- BUFFER CAP REMINDER (Abyan, 27 Dec 2026). Never more than 7 of my posts scheduled out of the 10 slots per channel, counting his own posts inside the 10. post_queue.py counts all scheduled posts in the channel.
- The N03 (30 Dec) X and Threads copies are posted by the queue when X and Threads have room under the cap.

## ONE COMPANY ONCE RULE (Abyan, 27 Dec 2026 17.19, STRICT, now and in future)
- Every company or source appears in ONE post only across the whole cycle, never reused (Gartner repeated and he was angry). Before writing, list the companies already used and pick new ones.
- Find new current news from around the world each time (AI agents, AI automation, AI, big tech and AI brands), from the last 2 weeks, confirmed by two or more sources.
- Companies used so far, Gartner (28 Dec), Cloudflare (29 Dec), Klarna (30 Dec), Anthropic, OpenAI, Block, Linux Foundation (31 Dec), Carnegie Mellon (1 Jan), Santander (2 Jan), Air Canada (3 Jan), Nvidia and Cerebras (4 Jan), Meta (5 Jan), F5 and Zenity (7 Jan), AMD and DeepSeek (8 Jan), Cursor (9 Jan), Robinhood (10 Jan). 6 Jan has no company.
- Do not name a company in passing if it is used elsewhere, say "three AI assistants" instead.

## NO ENQUIRIES LINE (Abyan, 28 Dec 2026, STRICT, from now on)
Never add "For enquiries" or the connect@abyanhammad.com contact line to any post, image, caption or Threads part. It is removed everywhere going forward (the old carousel last slide rule is retired).

## LOWERCASE EXPERIMENT REVERSED (Abyan, 28 Dec 2026 19.57, STRICT)
Normal capitalisation is back on every post, caption, Threads part, image text and alt text. The all lowercase rule from earlier on 28 Dec is cancelled and must not be applied. The image builders capitalise as before. The NO ENQUIRIES LINE rule above stays.

## SHORT STANDALONE 1 PM POSTS (Abyan, 28 Dec 2026 21.17, STRICT, from now on)
Every 1 PM post must be short, standalone and about ONE idea only. Open with a strong, specific first line (a result, a number or a clear problem). Never continue a series and never refer to an earlier post. Stay strictly on AI automation, AI agents, AI agencies, AI and tech. Normal capitals. Any link goes in a reply, never in the post itself. Target about 450 to 600 characters (the old 700 to 1000 character captions are retired): hook, one or two fact sentences with the source named and dated, one kind opinion line, one Lesson learned line, one question. Keep Threads parts at 500 characters or less. All 13 unposted posts (29 Dec to 10 Jan) were rewritten this way, see brand-posts/_builder/short_posts.py.

## EXPLAINER 1 PM POSTS, NO PERSONAL VIEWS (Abyan, 28 Dec 2026 21.28, STRICT, from now on)
Focus is AI automation, AI agents, AI and technology explainers (how do LLMs work, tokens, RAG, MCP, context windows, how an agent works and similar, only examples, never a fixed list), in plain words. Do NOT write personal opinion or view lines, no "I would be happy ... However I would prefer ..." and nothing that claims a view as his. (SUPERSEDED for 1 PM posts by the section 1 PM POSTS, CATEGORIES AND WORDING, no Lesson learned line there.) Structure, a strong specific hook, one or two sourced fact sentences (source named and dated), one question. Same image order and styles. Posts 29 Dec to 10 Jan were all rewritten this way, see brand-posts/_builder/explainer_posts.py. The weekly tasks must follow this rule.

NICHE MIX (Abyan, 28 Dec 2026 21.35 and 21.38, STRICT). Mainly AI agents and AI automation, about 3 posts in 4. Only occasionally, about 1 in 4, a wider tech explainer. Topics such as GPUs or data centres are only examples, never required. Never receptionist, retail or small everyday examples.

HOOK STYLE V2 (Abyan, 28 Dec 2026 21.46, STRICT, from now on, applies to every 1 PM post and every extra X and Threads post). Open with a short hook, usually a question, and make EVERY post open differently (never reuse "Have you ever wondered" for every post, mix openers such as "How does", "Why does", "Ever noticed", "Can an AI really", "Picture an AI agent"). One post in a while may open with "What is X?" and that is fine as long as the structure follows. Then a new paragraph starting "Let me explain." followed by the explanation (source named and dated where a fact is used). Then a new paragraph with one simple example starting "For example,". Then one "Lesson learned," line, then one question. Keep it short, 650 characters at most, plain human words, no personal opinion lines. Reference texts are in brand-posts/_builder/explainer_v2.py.


HOOK VARIETY, RESEARCH AND MIX (Abyan, 28 Dec 2026 21.52 and 21.53, STRICT, from now on).
- Every post gets its own different opening line. Same structure after the hook (Let me explain, For example, Lesson learned, question).
- About 90 percent of the 1 PM posts must be properly researched, with proper named and dated references (primary sources first, WebSearch before writing, add to AI_FACTS.md). The other posts can be educational on a variety of topics.
- Tag the company or source where relevant. On LinkedIn use a proper company mention (annotation with the real organisation id), on X and Threads use the official handle, verified by search, never guessed. If the tag cannot be verified, name the company in plain words and do not tag.
- Content mix over all posts is about 60 percent AI agents and AI automation, the rest can be AI and wider tech (how LLMs work, GPUs, data centres, GitHub and similar). This replaces the earlier 3 in 4 figure. The 1 PM posts lean towards AI agents and AI automation.

## TAGGING METHOD AND VERIFIED TABLE (Abyan, 28 Dec 2026 22.00, STRICT)
Tag the company or source named in every 1 PM post. Never guess a handle or id. Threads is never tagged (no verified handles), name the company in plain words.
LinkedIn Buffer edit_post metadata.linkedin.annotations item {id, link, entity "urn:li:organization:<id>", vanityName, localizedName, start, length}. localizedName MUST equal the exact text at start (for example "IEA" not "International Energy Agency (IEA)", "McKinsey" not "McKinsey & Company"), or Buffer rejects it.
X mention is "@handle" typed into the text. In the GitHub queue add "mentions" to the item, post_queue.py adds the @handle on X and the LinkedIn annotation by itself.
Verified table (name, X handle, LinkedIn id, vanity)
IEA, @IEA, 26952, international-energy-agency
OpenAI, @OpenAI, 11130470, openai
Anthropic, @AnthropicAI, 74126343, anthropicresearch
McKinsey, X not verified so plain, 1371, mckinsey
Google, X not verified so plain, 1441, google
Google Cloud, X not verified so plain, 3648281, google-cloud
Linux Foundation, @linuxfoundation, 1912012, linux-foundation
Nvidia, @NVIDIA, 3608, nvidia
Zapier, @zapier, 2418251, zapier
AWS, @awscloud, 2382910, amazon-web-services
AMD, @AMD, 1497, amd
Facebook AI Research, no Company page found, plain words.
Any new company must be verified first (LinkedIn company page organizationId, X handle from its own site or a trusted source) and added to this table.

## RESEARCH WITHOUT APPROVALS AND REFERENCES (Abyan, 28 Dec 2026 22.12, STRICT)
Scheduled runs must never wait for an approval prompt. Research with WebSearch first, it needs no approval. Use WebFetch only on a page that a WebSearch result already returned. If a fetch or a tool is refused, asks for approval or fails once, do not retry and do not stop. Use what WebSearch already gave, or pick another source, or name the company in plain words without a tag, and carry on. Never use the browser, shell downloads or any tool that asks the user to press allow for research.
References, about 90 percent of 1 PM posts carry a real reference. Every fact names its source and date inside the post text (for example "The Linux Foundation said on 9 December 2025"). Record each source with its web address and date in brand-posts/AI_FACTS.md. If the post has a link it goes in a reply, never in the post itself.

## HOOK, EXPLANATION AND EXAMPLE MUST MATCH, WITH REAL VALUE (Abyan, 28 Dec 2026 22.15, STRICT)
The hook question, the "Let me explain." paragraph and the "For example," paragraph must all answer the SAME question. The example illustrates the explanation (a simple walk through of the idea), never a different fact (for example electricity use in a post asking where an answer comes from). Every post must teach something practical the reader can use or understand better, and the Lesson learned line must follow from the example. Check this before queueing, and fix any post where the example drifts.

EXAMPLE OPENER MUST VARY (Abyan, 28 Dec 2026 22.21, STRICT, from now on). The example paragraph must not start with "For example," on every post. Use different words with the same meaning, for instance "For instance,", "Picture this,", "Let us say,", "Imagine this,", "In practice,", "Take this case,", "Here is a case,", "To make it real,", "Think of it this way,", "As a quick case,". Never the same opener on two posts in a row or on the same day across channels apart from the same post on its three channels. No apostrophes (write "Let us", never "Let's"). The paragraph still has to answer the same question as the hook, and the "Let me explain." and "Lesson learned," lines stay as they are. Applied to all queued and scheduled posts on 28 Dec 2026.

ANSWER LINE UNDER THE HOOK (Abyan, 28 Dec 2026 22.30, STRICT, from now on, it replaces the old structure order). Every 1 PM post and every extra X and Threads post is built in this order, each on its own line with a blank line between. 1) The hook question. 2) A very short answer line on its own, for example "APIs." or "A data centre." or "Not quite.", never longer than about 40 characters. 3) A new paragraph starting "Let me explain." with the explanation (the explanation must not just repeat the answer line word for word, and it keeps the source named and dated). 4) The example paragraph with its varied opener (EXAMPLE OPENER MUST VARY). 5) One "Lesson learned," line. 6) One question. Example order, "How does an AI agent talk to other apps?" then "Through APIs." then "Let me explain." and so on. Still 650 characters at most (Threads parts 500), so trim the explanation if the answer line makes it too long. Applied to all queued and scheduled posts on 28 Dec 2026.

LET ME EXPLAIN ON ITS OWN LINE (Abyan, 28 Dec 2026 22.34, STRICT). "Let me explain." sits alone on its own line, then a blank line, then the explanation paragraph starts underneath. Order, hook, blank line, answer line, blank line, "Let me explain.", blank line, explanation, blank line, example, blank line, "Lesson learned," line, blank line, question. Applies to every queued and scheduled post on all 3 channels and to every new post.

## 1 PM POSTS, CATEGORIES AND WORDING (28 Dec 2026, from now on)
- 1 PM posts only. The extra 8.30, 9, 6 and 7 PM posts keep their own style.
- Keep each post's original category when restyling or replacing it. Explainer stays explainer, list post stays a list of five things, figure post stays a figure post (opens with a number). Change the topic only if needed.
- Explainer layout: hook, short answer line, "Let me explain." alone on its line, explanation with a named dated source, example or walk through, one closing question.
- List post and figure post keep their own original layout (no "Let me explain."). List post asks which five things and names all five. Figure post opens with a new figure and a named dated source.
- NO "Lesson learned," line in any 1 PM post.
- Hooks are mixed, not all questions. Use statements, numbers and lists as well.
- Wording, body shape and closing question must not repeat across 1 PM posts.
- Never retail, returns, refund, receptionist, order or hotel topics.
- Generator is brand-posts/_builder/explainer_v3.py. New sources used 28 Dec 2026, Postman State of the API 8 Oct 2025 (5,700 respondents, 89% of developers use AI, 24% design APIs for agents), Anthropic Building Effective Agents (Dec 2024, five workflow patterns).
- NEVER country based or law based topics (no EU, UK, US, India or any country, no acts, laws or regulations). Never refunds, returns or sales. Topics are only AI agents, AI automation, AI and tech (how things work, tools, companies, research). Abyan, 28 Dec 2026 23.00, STRICT, from now on, all posts.

## EXTRA POSTS (8.30, 9, 6 and 7 PM on X and Threads) (Abyan, 28 Dec 2026 23.04, STRICT, from now on)
- These are NOT explainers. NEVER "Let me explain." and no answer line. They override HOOK STYLE V2 and ANSWER LINE for extras.
- Two types only. (1) RANKING POST, a question asking for 3 or 5 things, one sentence on how they rank, the items named, one soft "Lesson learned," line, one question. (2) PERCENTAGE POST, opens with a real percentage, one or two sentences naming the source and date, one soft "Lesson learned," line, one question.
- Percentages must be REAL and confirmed by WebSearch with the named source. Never invented or estimated.
- Topics 60 percent AI agents and AI automation, rest AI and tech. Never country or law topics, never retail, refunds or sales. No tags on extras. One source once.
- Used 28 Dec 2026 (percentage posts), Stanford AI Index 7 Apr 2025 (78% from 55%), MIT NANDA GenAI Divide Aug 2025 (5% reach production), Stack Overflow Developer Survey 2025 (84% use, 46% distrust), METR 10 Jul 2025 (19% longer), GitHub and Microsoft Research Feb 2023 (55.8% faster), Carnegie Mellon TheAgentCompany Jun 2025 (24%).


## EXTRA POSTS, CORRECTION (28 Dec 2026 23.13)
- RANKING POST is a real numbered list. Open with a line like "The top five ..." or a question, then lines "1. ...", "2. ...", "3. ..." in rank order, say how they are ranked, then one closing question.
- RANKING POSTS have NO "Lesson learned," line and NO "Let me explain." Only PERCENTAGE POSTS carry one soft "Lesson learned," line.
- PERCENTAGE POSTS open with a real percentage, named dated source, one soft "Lesson learned," line, one question. Every percentage must be real.
- After every Buffer edit, check the post again with get_post. Never report done before checking.


## 1 PM IMAGE MATCH (28 Dec 2026 23.19)
- The image on a 1 PM image day (quote, iMessage or card, with text only days between) must show the SAME topic and facts as that day's post text. When a post topic changes, rebuild the image (brand-posts/_builder/styles.py), view it with Read, update media and alt_text in queue.json and replace the asset in Buffer.
- Current order from 29 Dec. text, quote, text, iMessage, text, card, text, quote, text, iMessage, text, card, text.

## NO BENEFITS ANGLE (Abyan, 30 Dec 2026 03.44, effective immediately, from now on)
- Do NOT teach the benefits of AI automation or AI agents. Never write that they save time, money or effort, or that they make work faster, cheaper or more productive. Everybody knows that.
- Write about HOW things work (tools, triggers, context windows, MCP, RAG, tokens, agent patterns) and WHAT real companies built or found, with named dated sources.
- AI agents and AI automation stay about 60 percent of posts, the rest wider AI and tech. Occasional real examples are fine, never the saves time pitch.
- Applies to 1 PM posts, extras, captions, images, Lesson learned lines and closing questions. Check every new text for words like saves, faster, cheaper, productivity, efficiency, boost before scheduling.
- Percentage posts must therefore use facts about adoption, spend, quality, trust or how systems work, not speed or time gains.

## Status 2 Jan 2027 (Saturday task)
- Built and queued 11 to 24 Jan (ai15-mon11 to ai28-sun24, tags N15 to N28), generator brand-posts/_builder/gen_jan11.py. Image days 11 quote, 13 iMessage, 15 card violet, 17 quote, 19 iMessage, 21 card blue, 23 quote. Next to build is Mon 25 Jan, Twitter card in lime, then 26 Jan text, 27 Jan quote.
- Companies and sources now used as well, Mistral AI, Micron, Brave, Perplexity, Cognition, Hugging Face, Capgemini, Sierra, Salesforce, CrewAI, UC Berkeley. Unverified tags were left plain (no verified LinkedIn ids for these yet).
