> **21 Dec 2026: read PLAYBOOK_RULES.md first. It REPLACES everything below that conflicts (topic lock, cycle SS, hashtags, caption formats). Everything else below stays as reference.**

# Weekly plan (set by Abyan, 18 Dec 2026)

## Friday task
- Make 2 new explainer videos (video engine in brand-posts/videos, all video rules in RULES.md).
- Send them to Abyan for approval in chat. Do not schedule them until he approves.
- If he does not approve a video, replace its slot with 3 carousels instead.

## Saturday task
- Top up the ENTIRE next week of posts, plus extra, following the cycle (rule SS): video, 3 carousels, quote, video, 3 carousels, quote, video.
- LinkedIn: schedule as many as Buffer allows (13:00 UK).
- X and Threads: Buffer cap is 7 of my posts per channel (Abyan, 23 Dec 2026, strict, the other 3 slots are his own). Anything that does not fit goes into queue/queue.json (media in the repo). The GitHub workflow post-queue.yml posts it automatically at 06:30 and 18:30 UK, so a mid-week cap hit never stops posting.
- Keep at least 1 extra week of finished posts stored in queue/queue.json as a buffer.
- Only the 13:00 pipeline posts are touched. Never touch his own posts at 08:30, 11:30, 15:30, 17:30, 19:30.

## Always
- All captions follow his caption rules (human, hook, Lesson learned?, no dashes, no apostrophes, LinkedIn SEO with 5 hashtags).
- X and Threads posts always include images or the video. Threads topic "AI Threads".
- Report to him short: what was scheduled, what is stored in GitHub, what needs his approval.

## Buffer room rule (Abyan, 18 Dec 2026)
- Buffer cap is 7 of my scheduled posts per channel (Abyan, 23 Dec 2026, strict). Never fill all 10, the other 3 slots are for his own posts. When mine drop to about 3, refill back up to 7, never wait until 10 or empty. tools/post_queue.py enforces this (MAX_SCHEDULED).
- GitHub (post-queue.yml) tries to post the stored items first. Only if it fails (issue opened or problems in queue/last_run.json) does Abyan come back to Claude. Claude does not fill Buffer to cover for it.
- Quote 03 for Mon 28 is not made now. The Saturday task decides it as part of the top-up.

## Never stall on approvals (Abyan, 18 Dec 2026)
- Runs must be fully automatic. If a research step or connector asks for approval and Abyan does not reply, skip that step and use WebSearch or WebFetch instead. Never wait on an approval prompt.
- The only thing that waits for Abyan is the Friday video approval, and that never blocks the Saturday top-up.

## Trends step (Abyan, 18 Dec 2026)
- Every Saturday the task scrapes X, LinkedIn, Threads and Instagram with the Monid connector (use the Monid credit fully, be thorough), writes brand-posts/TRENDS.md, then writes all new captions around those themes. Verify any statistic with the original source before using it.

## LinkedIn in the queue (Abyan, 18 Dec 2026)
- queue/queue.json items may now use channel "linkedin" (text up to 3000 chars, media can be a PDF carousel, image or video; add "doc_title" for PDFs). The workflow posts them the same way as X and Threads. LinkedIn is not yet verified against the real API, so the first LinkedIn item is a test: check last_run.json.
- Monid credits can be used fully. Skip scraping only when Monid has no credit left or a run is blocked.
