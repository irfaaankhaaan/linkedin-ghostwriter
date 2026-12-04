# Craft rules

Body, rhythm, wording, closes and format choice, with the numbers behind each rule. The checklist at the end is the manual version of `scripts/check_draft.py`.

**How to read the numbers.** "Creator percentile" is where a post ranked among that same creator's posts (0.50 = typical). ** marks a result unlikely to be noise. Phrase results only count phrases used in 30+ posts by 4+ different creators, so one creator's habit can't drive them.

## Body shape

| Feature | Group | Posts | Creator percentile |
|---|---|---:|---:|
| Length | under 300 characters | 225 | 0.41 ** |
| | 300 to 599 | 186 | 0.40 ** |
| | 600 to 999 | 994 | 0.51 |
| | 1,000 to 1,499 | 1,037 | 0.52 |
| | 1,500 to 1,999 | 514 | 0.52 |
| | 2,000 to 2,999 | 493 | 0.51 |
| Lines (non-empty) | 1 to 6 | 528 | 0.44 ** |
| | 7 to 12 | 927 | 0.49 |
| | 13 to 20 | 1,133 | 0.50 |
| | 21 to 30 | 574 | 0.53 ** |
| | 31+ | 291 | 0.57 ** |
| Words per line | under 8 | 338 | 0.54 ** |
| | 8 to 15 | 1,858 | 0.50 |
| | 16 to 22 | 618 | 0.48 |
| Punch lines (4 words or fewer) | none | 1,173 | 0.47 ** |
| | 3 to 5 | 593 | 0.52 |
| | 6+ | 484 | 0.56 ** |
| Reading level (Flesch-Kincaid) | under grade 5 | 1,395 | 0.52 ** |
| | grade 7 to 8.9 | 598 | 0.48 |
| Average sentence | 15 to 19 words | 363 | 0.48 |
| | 20+ words | 77 | 0.47 |
| Numbers in the post | none | 559 | 0.47 ** |
| | 3 to 5 | 776 | 0.51 |
| Lists | none | 1,951 | 0.49 |
| | 1 to 2 list lines | 140 | 0.54 |
| | 6 to 9 items | 446 | 0.52 |
| Voice | "I/my/me" outnumber "you/your" | 1,731 | 0.53 ** |
| | "you/your" outnumber "I/my/me" | 1,722 | 0.48 ** |
| Questions in the body | 1 | 726 | 0.52 |
| | 2 to 3 | 267 | 0.49 |

**In practice:**
- Aim for 1,000 to 2,000 characters across 20 to 30 short lines. Under 600 characters is the clearest losing choice in the whole data set.
- Break lines short. Use at least 3 to 6 punch lines of 4 words or fewer ("That's rare.", "It worked.", "Not anymore.").
- Write at a primary-school reading level: short words, short sentences. This reads as confident to an expert audience, not simple.
- Put real numbers in. A post with none is below average.
- Tell it from "I". Advice addressed to "you" from start to finish does worse.
- One rhetorical question in the body is fine. Several in a row isn't.

## Wording that wins and loses

**Over-indexed** (creator percentile of posts containing the phrase):

| Group | Phrases |
|---|---|
| Giving something | "I'll send it over" 0.72, "send it over" 0.71, "pick a" 0.69, "I'll send it" 0.67, "pick one" 0.62 |
| Specific personal narrative | "what I did" 0.68, "my head" 0.68, "I built a" 0.65, "last week I" 0.64, "I've had" 0.64, "cost me" 0.64, "I still" 0.63, "I left" 0.63 |
| Results and money | "results are" 0.70, "turned into" 0.66, "10 minutes" 0.66, "more money" 0.65, "from 0" 0.63, "paid for" 0.63, "get paid" 0.62 |
| Steps | "step 1" 0.64, "step 2" 0.63 |
| Agency language | "agency for" 0.72, "agency and" 0.66, "the owner" 0.64, "my agency" 0.63, "agencies are" 0.63 |
| Other | "Claude and" 0.65, "we don't" 0.63 (100 posts, 16 creators) |

**Under-indexed:**

| Group | Phrases |
|---|---|
| Sending people away | "breaking down" 0.33, "read it" 0.37, "money back" 0.39, "watch the" 0.39, "bit.ly" links 0.40, "full breakdown" 0.43, "here https lnkd" (a link in the post) 0.43 in 241 posts by 18 creators |
| Selling a call | "a call" 0.43, "sales call" 0.43, "to buy" 0.44 |
| Generic advice to "you" | "in your business" 0.34, "your data" 0.36, "you want the" 0.37, "your money" 0.37, "your ICP" 0.40, "your business" 0.45 in 260 posts by 19 creators |
| Promise and filler phrases | "in 90 days" 0.35, "the details" 0.38, "the three" 0.38, "3 things" 0.39, "the plan" 0.39, "in place" 0.40, "for example" 0.41, "easier to" 0.41, "is why" 0.42, "create a" 0.42 |
| Jargon | "B2B tech" 0.38, "tech companies" 0.40, "project management" 0.40, "LinkedIn content" 0.41 |

**In practice:** say what the writer did, last week, with a number, and offer to send something. Don't point the reader to a link, a call, a video or a "full breakdown", and don't lecture "your business".

## Topics (clusters found in the text)

The posts were grouped by the words they use (14 clusters). The ones that matter most for AI and agency writers:

| Cluster (main words) | Posts | Creator percentile | In top 30% |
|---|---:|---:|---:|
| Personal timeline (I'm, years, life, started, ago) | 260 | 0.57 ** | 43% |
| Money, clients and results (month, clients, results, offer, paid, close) | 203 | 0.56 ** | 53% |
| LinkedIn and content (post, hook, comments, followers, reach) | 322 | 0.52 | 41% |
| AI agents and automation (agents, automation, tools, build, hours) | 221 | 0.50 | 38% |
| Agencies (agency owners, team, clients, revenue) | 228 | 0.51 | 11% |
| AI tools and prompts (Claude, prompt, ChatGPT, model) | 291 | 0.51 | 18% |
| Software product promotion (data, analysis, software, partners) | 182 | 0.46 | 11% |
| Course promotion with links (bit.ly, school, client, money) | 136 | 0.44 ** | 18% |
| Link-heavy announcements (https, free, breakdown, startup) | 167 | 0.41 ** | 10% |

AI and agency topics are neutral on their own. They win when they're told through a personal timeline or money and client results, and they lose when the post becomes a promotion with a link.

## Closes

| Close | What the data says |
|---|---|
| "Comment WORD and I'll send it over" | 1.6x to 1.7x as common in top posts, 0.95 comments per reaction against 0.31 for other top posts. Used by 10 of 23 creators |
| "DM me WORD" | Mostly one creator (Cameron England); only 0.10 comments per reaction. Moves the conversation out of the comments |
| P.S. line | 15% of top posts against 8% of the rest. Good for the offer, the giveaway or a side detail |
| Plain statement or punchline | 58% of top posts. The default; make it land a point |
| Open question | No lift on score (1.04x within creators); comments 1.09x |
| "Agree?" / "Thoughts?" | 0.63x within creators |
| A link, or "link in comments" | 0.58x and 0.65x within creators |

## What drives comments and what drives reposts

Comments count 3x and reposts 2x in the score, and they come from different things.

**Comments** (median comments per reaction against the creator's usual ratio):
- Giveaway: 1.28x
- Ending on a question: 1.09x
- News or a famous name: 1.07x
- Two or more questions in the body: 1.07x
- Opinion or hot take: 1.05x
- Lowest: posts under 600 characters 0.75x, personal life 0.80x, video 0.85x, multi-photo 0.86x

**Reposts** (how often the post landed in the creator's top quarter for reposts per reaction, against a 15% base):
- Carousel: 2.13x
- Video: 1.57x
- 2,000+ characters: 1.42x
- Names a famous person or company: 1.23x
- Giveaway: 1.19x
- How-to or framework: 1.18x
- Lowest: personal life 0.50x, under 600 characters 0.50x, multi-photo 0.68x

**In practice:** a multi-photo post with a personal angle wins on score but rarely gets reshared. A long carousel or framework post with a named company gets reshared but scores lower. Pick based on what the post is for: reach (reposts) or response (score and comments).

## Format by length

| Format and length | Posts | Creator percentile |
|---|---:|---:|
| Multi-photo, 1,500+ characters | 47 | 0.65 ** |
| Multi-photo, 1,000 to 1,499 | 62 | 0.65 ** |
| Multi-photo, under 1,000 | 38 | 0.64 ** |
| Single image, under 1,000 | 511 | 0.53 ** |
| Single image, 1,000 to 1,499 | 628 | 0.53 ** |
| Carousel, under 1,000 | 96 | 0.53 |
| Single image, 1,500+ | 636 | 0.52 |
| Text only, 1,000 to 1,499 | 97 | 0.52 |
| Text only, 1,500+ | 167 | 0.50 |
| Carousel, 1,000 to 1,499 | 90 | 0.47 |
| Video, under 1,000 | 190 | 0.47 |
| Video, 1,500+ | 105 | 0.47 |
| Video, 1,000 to 1,499 | 124 | 0.46 |
| Text only, under 1,000 | 305 | 0.43 ** |
| Carousel, 1,500+ | 36 | 0.42 |
| Link or article, under 1,000 | 256 | 0.41 ** |

For carousels, keep the caption under 1,000 characters and let the slides carry the teaching. For text-only posts, go past 1,000 characters.

## Checklist before delivering

Hard rules (any failure means rewrite):
- [ ] No em dashes or en dashes anywhere.
- [ ] No banned word or phrase from SKILL.md.
- [ ] No contrast construction ("it's not X, it's Y" and its variants).
- [ ] No emojis, no hashtags, no markdown, no unicode bold.
- [ ] No invented fact, number, client, result or quote.
- [ ] No link in the post.

Data patterns (aim for most):
- [ ] Hook of 6 to 12 words (17 max), one sentence.
- [ ] Hook starts with I, My, We or a time marker, not You, Most, Everyone, Nobody, Stop or a question word.
- [ ] Hook has something concrete: a number, money, a time, an age or a named tool.
- [ ] Line 2 is short (5 words or fewer) or a parenthetical.
- [ ] 1,000 to 2,000 characters.
- [ ] 20+ short lines, mostly under 12 words.
- [ ] At least 3 punch lines of 4 words or fewer.
- [ ] At least 3 real numbers.
- [ ] More "I/my" than "you/your".
- [ ] Close is a statement, a P.S. or "Comment WORD and I'll send it over".
- [ ] 2 to 3 parentheticals at most.
