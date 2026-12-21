# How your posts reach people
## Abyan Hammad • LinkedIn, X and Threads • 21 December 2026

**Publishing and measurement companion to the 14-day plan.** Keep the original playbook. Use this document when choosing a post, packaging it for each feed and deciding what to test next. Use the separate Grokbot guide for conversations and follow-ups.

### Decisions at a glance

| Platform | Starting point reported by Abyan | First change | What earns a repeat |
|---|---|---|---|
| LinkedIn | About 60 views, mostly students among 500+ connections | Start with a graduate or employee problem. Show the service-design implication by slide three. | Relevant readers save, share, visit or ask about applying it. |
| X | About 30 views, roughly five originals daily | Three distinct daily posts plus four five-post trial days. Make the text useful without media. | Additional posts attract different interested people and improve daily results for the time invested. |
| Threads | About 300 views and little interaction, often using AI Threads | Test matched tagged and untagged morning posts. Check discovery source and who can respond. | More posts prompt genuine participation and people return. |

The counts are estimates. Confirm whether they represent views, impressions or accounts reached and the age of each post. Public indexing did not expose enough of the feeds to grade current media, establish suppression or identify a winning hour. A view is not necessarily a unique person. Treat this as a plan for finding the cause.

**Evidence key** • *Published* means a platform described the mechanism or released code. *Observed* means researchers found an association in their sample. *Test* means a decision proposed for this account. Source links appear throughout.

## 1 — What a recommendation system does

A useful working model has four questions. Which posts could this person see? Which are eligible? How likely is each to be useful or unwelcome? What mix makes sense together? The networks implement these steps differently. None of the sources establishes a universal initial batch of 100 people, a 60-minute expiry, a minimum number of likes or a guaranteed reach quota.

| Signal | LinkedIn | X For You | Threads |
|---|---|---|---|
| Matching | Professional interests, profile context and recent behaviour | Followed accounts and posts retrieved by interest and interaction patterns | Interests, accounts, communities, similar posts and format |
| Attention | Reading, returning and skipping. Earlier engineering work describes predicted short visits. | Predicted reading time, click duration and video continuation among model outputs | Predicted time spent and skipping |
| Positive response | Engagement history and professional relevance | Multiple predicted actions, including quotes, sharing and follows | Predicted likes, replies, saves, shares and follows |
| Negative feedback | Skips, quality controls and inauthentic activity | Negative predictions, mutes, blocks and eligibility filters | Skips, hides, mutes, preferences and filters |
| Relative importance | No complete public numerical formula in reviewed material | Selected public model defaults below | Meta names significant signal groups without publishing a full weighting table |

The strongest practical move is to make the subject and benefit obvious before asking for more attention. Keep the broad brand. Choose a narrow problem for each post.

## 2 — LinkedIn | turn the existing network into a starting audience

**Published.** [LinkedIn Engineering](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed) describes a mix of network, followed and suggested content. A viewer’s professional information, reading, return visits, engagement and skips help predict relevance. [LinkedIn’s March feed update](https://news.linkedin.com/2026/ImprovingTheFeed) describes better semantic matching and less generic or manipulative content. A new creator can be considered for recommendations beyond existing connections. The sources do not say every connection receives every post.

**Why your audience matters.** A generic business automation pitch gives a graduate little to contribute. A missing application deadline is familiar to a student and illustrates a real business problem with extracting information from documents. This is a way to connect audiences while retaining a recruiter-friendly profile.

**Test for the next carousel**

1. Cover — “Which of these three jobs closes first?”
2. Show three fictional extracts. A closes 12 May. B says interviews start 8 May. C closes 10 May.
3. Reveal C as the earliest **known** closing date. B is unknown. Explain why the distinction matters.
4. Highlight the sentence supporting each date. Label the sample as fictional.
5. Show the same issue in a support ticket. A promised update date is different from a promised delivery date.
6. End with an instruction the reader can use. “Quote the source sentence beside each date. Leave missing deadlines blank.”

Caption opening — “An interview date can look like an application deadline in a tidy spreadsheet. Here’s a three-row check I’d use before relying on an AI summary.”

**Attention.** [LinkedIn’s dwell-time engineering article](https://www.linkedin.com/blog/engineering/feed/leveraging-dwell-time-to-improve-member-experiences-on-the-linkedin-feed) documents use of predicted short dwell as a negative signal. It is historical evidence of a mechanism. It gives no current minimum reading time. Avoid filler slides. A clear first example is a better test than delaying the answer. If actual reading duration is unavailable, record saves and useful reactions separately. They cannot reconstruct dwell time.

**AI assistance.** [LinkedIn’s later quality update](https://news.linkedin.com/2026/how-linkedin-is-tackling-ai-slop) identifies generic, repetitive, low-substance material and describes reduced views across content it classified that way. Its reported 40% reduction concerns that category overall. It cannot be applied as a deduction to an individual Claude-assisted draft. Require a real editorial decision, inspectable example and limitation. Never claim to have run a test you have only designed.

**Observed.** [Buffer’s cross-platform study](https://buffer.com/resources/state-of-social-media-engagement-2026/) found LinkedIn documents strong for engagement. [Metricool’s LinkedIn study](https://metricool.com/press-release-linkedin-study-2026/) illustrates how clicks and swipes can affect engagement totals. Neither establishes that documents always produce more followers. Compare your three carousel types with the same outcome measure.

## 3 — X | what the released code actually says

**Published.** The [xAI For You repository](https://github.com/xai-org/x-algorithm#how-it-works) describes retrieval from followed authors and other sources, personalised predictions, ranking adjustments and eligibility checks. This account of For You does not specify every aspect of search, Following or conversation order.

- **Discovery.** The published design includes an adjustment for authors below an impressions threshold and a discount on some out-of-network candidates. Neither guarantees exposure. “New author” in this context concerns impressions. A recently opened account is not guaranteed a launch bonus.
- **Repetition.** Additional posts from one author can receive decreasing scores within a ranked selection. That supports giving each post a distinct purpose. It does not define a posts-per-day cap or a mandatory interval.
- **Attention.** The system predicts several kinds of time spent, including continued video viewing. Opening a video and continuing to watch are different events. Put a useful comparison in frame one.
- **Filtering.** Already seen items, muted keywords, blocked authors and other restrictions can remove candidates. [X’s recommendation policy](https://help.x.com/en/rules-and-policies/recommendations) also distinguishes being available from being eligible for wider recommendation.

### Selected public defaults and their limits

The [VM ranker parameter file](https://github.com/xai-org/x-algorithm/blob/main/vm-ranker/params.rs) reviewed for this report was marked synchronised on 17 December 2026. These are selected coefficients for predicted actions in one scoring component. They can change with configuration and experiments.

| Predicted outcome | Coefficient |
|---|---:|
| Quote | 7.000 |
| Reply | 5.000 |
| Follow author | 4.000 |
| Share | 2.118 |
| Repost | 1.000 |
| Like | 0.708 |
| Open link | 0.200 |
| Not interested | −61.800 |

**Why raw comparisons mislead.** In an illustrative calculation, a 1% predicted chance of quoting contributes 0.07, while a 20% chance of liking contributes 0.1416. The smaller coefficient can make a larger contribution. Other predictions and adjustments still apply. You cannot turn actual engagement counts into this score or infer that provoking arguments is a winning tactic. The repository explains that not every component or experiment is public.

**Test.** At 09:00 post one observation. At 13:00 keep the shared post. At 18:00 add a counterexample or verified update. Example for the travel series — “Landing at 22:10 for a 22:40 train looks fine. Allow 20 minutes to leave the terminal and 15 to reach the platform. You arrive five minutes late. Ask the planner for platform arrival time.” Label the timings as an example. At most one news update daily, with date, source, access limits and practical consequence. Skip low-value announcements.

## 4 — Threads | investigate 300 views and silence

**Published.** [Meta’s December explanation](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/) names prior engagement, repeated interactions with an author and the topic, format and reception of a post among important factors. Early response can influence wider distribution. No precise early deadline is given.

[Meta’s topic and Insights update](https://about.fb.com/news/2025/03/new-threads-features-more-personalized-experience-you-control/) reports more views on average with a topic. Eligible posts can also appear on Instagram or Facebook. Those are reasons to inspect the source of views before attributing all of them to AI Threads.

**Diagnostic sequence**

1. Verify the post is public and check whether responses are limited to followers or subject to approval. Record the settings without changing them.
2. In Threads Insights, record discovery source if available. Separate views from interactions, repeat participants and follows. Mark absent breakdowns unknown.
3. Compare two posts with equally specific choices. Example A — “Your hotel desk closes at midnight. Would you trust an AI travel planner to confirm late check-in, or call yourself?” Example B — “Your last train leaves 30 minutes after landing. Would you trust the AI itinerary or check the transfer yourself?”
4. Alternate one genuinely relevant AI Threads topic and no topic on the morning slot. Reverse the assignment on the same weekday next week. Exclude unrelated subjects. Keep structure and media similar. Record topic tags separately from community placement.
5. If tagged posts attract more viewers but no more participants, use tags selectively for discovery. If both groups are quiet, compare an open question with a two-choice dilemma next. If a narrow audience participates but few follow, make the next instalment obvious.

[Meta’s creator guidance](https://about.fb.com/news/2024/10/find-your-community-with-new-threads-educational-insights/) associates original Threads material with successful creators. Its suggested weekly frequency cannot settle three versus five daily posts. Keep the two native slots conversational.

## 5 — Links, scheduling, hashtags and AI

| Question | Evidence and action |
|---|---|
| Does an external link kill reach? | No universal rule follows from these sources. Metricool’s 2026 LinkedIn study, p. 31, found a weaker association for personal profiles than company pages. [Buffer’s 2025 X study](https://buffer.com/resources/links-on-x/) found weaker link-post performance. Different formats, users and dates limit causal conclusions. X’s positive link-open coefficient alone cannot tell us the total effect. Threads supports tracking link visits. Include a source when the claim needs it. |
| Should every link go in a comment? | No demonstrated universal advantage. Make the post useful on its own. Test an optional further-reading link against a similar self-contained post. Judge traffic by visits and discovery by audience outcomes. Never withhold essential attribution. |
| Does Buffer limit distribution? | The reviewed evidence does not establish an automatic penalty. [Buffer’s scheduling review](https://buffer.com/resources/scheduled-posts/) is older vendor evidence. First check actual publication, cropping, truncation, document conversion, captions and tags. Keep the scheduler if delivery is correct. |
| Can the 13:00 copy be identical? | No cross-network duplication penalty was established here. Make the shared version self-contained. Adapt the media to each preview. Avoid near-identical repeats within X under its [authenticity rules](https://help.x.com/en/rules-and-policies/authenticity). |
| How many hashtags? | Begin with ordinary searchable words on LinkedIn and X. Use a tag when it identifies a real subject. Excessive or irrelevant tags can be spam on X. Treat Threads topics separately. No magic numerical quota. |
| Can Claude write it? | Use Claude for structure and editing. Replace broad claims with a concrete decision. Label simulations. Check current policy separately for realistic synthetic media. No blanket penalty for assisted text across all three was established. |

## 6 — Format choices in the five-post rotation

| Slot | First thing readers see | What to measure |
|---|---|---|
| Text-led carousel | “Would you let AI issue a refund?” with the disputed parcel on slide two | Useful questions, shares and attributable follows |
| Walkthrough | One annotated input and its intended output | Saves, requests for clarification and errors readers identify |
| Comparison | A single test rule and comparable cases | Shares, alternative solutions and profile actions |
| Motivational image | “Make the next step obvious” plus a specific action | Compare three images. Switch weak generic quotes to annotated diagrams. |
| Video | Show the conflict immediately, for example a 22:45 arrival beside a 22:40 departure | Watch seconds divided by duration, completion and relevant actions where available |

Try 20–35 seconds initially. Put the situation in the opening three seconds, demonstrate one check, finish with the consequence and add readable captions. These are editing choices. They are not ranking thresholds. Compare similarly long clips. A low start rate suggests testing the first frame. An early drop suggests cutting explanation. Strong viewing with few follows suggests clarifying what comes next. Never infer a retention curve from views alone.

## 7 — Two-week experiment card

London time. Day numbers match the existing content calendar. Keep topics, manual networking time and quality as consistent as practical. Record absences and holidays. A December start overlaps Christmas and New Year, so replicate unusual results during ordinary weeks.

| Test | Days 1–7 | Days 8–14 | Decision |
|---|---|---|---|
| LinkedIn | Daily 13:00. Preserve rotation. | Same. Compare relevant subjects and formats. | No timing conclusion yet. Later alternate 13:00 and 16:00 across matched weekdays if independent scheduling is possible. |
| X | 09:00, 13:00, 18:00 | Add 11:00 and 21:00 only on days 8, 10, 12 and 14. | Compare with days 1, 3, 5 and 7. Keep five for a longer trial only if daily audience gains justify effort without weakening the shared post. |
| Threads | 08:30, 13:00, 19:00. Morning tag on odd days, no tag on even days. | Same hours. Continue odd/even rule so each weekday flips condition. | Compare eligible pairs. Track missing pairs and repeat if sparse. |

**Measurement.** In [Buffer Insights](https://support.buffer.com/en-us/articles/getting-started-with-buffers-analytics-features-UVAe3hwLD8) use post-level rows and daily follower changes separately. Use native insights for missing fields where available. Save 48-hour and seven-day readings separately. Last posts mature on days 16 and 21. Keep originals and conversation activity separate.

- Record platform, post ID, London timestamp, age, topic, format, shared/native, link, tag, exposure metric, interactions, unique outside participants, watch metrics, attributed follows and daily effort.
- Report raw counts and medians. For conversation compare posts with at least one useful outside response divided by eligible posts. For follower efficiency use 1,000 × directly attributed follows / matching exposures. Otherwise report net followers by day only.
- Check what happens when the biggest post is removed. Four five-post days and three examples per carousel type are exploratory. If one result changes the conclusion, continue testing.
- **If reach suddenly drops across several formats**, check public visibility, publication errors, account notices, restrictions, ordinary seasonality and recent repetitive posting. A single weak post is insufficient evidence of a hidden restriction. Avoid delete-and-repost cycles.

**Decision after the fortnight.** Keep one subject earning repeated interest, revise one opening that loses people and retire one low-value slot. Preserve the recruiter-facing profile. The aim is an audience that comes back for the next practical test.

