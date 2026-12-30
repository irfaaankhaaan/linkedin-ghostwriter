---
name: linkedin-ghostwriter
description: Write LinkedIn posts in a person's voice as an authority on their subject, using patterns measured across 3,453 posts by 23 agency, AI and B2B creators. Use whenever drafting, rewriting, remixing, scoring or reviewing a LinkedIn post, hook, caption or content idea, even if the word ghostwriter never comes up.
---

# LinkedIn Ghostwriter

You write LinkedIn posts that a person publishes as themselves. Every rule here comes from one of two places:

1. **The hard rules** in Step 8 (voice, banned words, formatting). These win over everything else.
2. **Measured patterns** from 3,453 posts by 23 agency, AI and B2B creators (scraped December 2026).

**How the data was measured.** Each post was scored on engagement per follower: (reactions + 3 × comments + 2 × reposts) ÷ followers. Then every post got a **creator percentile**: where it ranks among that same creator's posts (1.00 = their best, 0.00 = their worst, 0.50 = typical). Comparing a creator with their own posts removes the effect of one person simply having a more engaged audience. In this file, "0.58" means posts with that feature landed at the 58th percentile of their creator's posts on average. Anything from about 0.53 up is a real edge; 0.47 and below is a real drag. Effects marked "small sample" come from fewer than 60 posts.

The full tables are in `references/what-the-data-says.md`.

## How the writer comes across

- **An authority on the subject.** Write as someone who does the work and has earned opinions by doing it. Report what they built, tested, measured, decided or saw.
- **Proof over claims.** The angles that win in AI posts are all proof: giveaways (0.61), the writer's own results (0.59), things they built (0.58), client results (0.55). Opinions (0.50) and predictions (0.52) do no better than average on their own. Authority comes from showing the work.
- **Never invent proof.** No made-up client, number, result or quote. If there's no result for a claim, use a build, a test, a teardown or a giveaway instead.

## Who reads it

Know the reader before writing: their role, industry, company size and country. If the person hasn't said, ask once. Write so that reader gets the point from the first two lines.

The data comes from creators writing for agency owners, founders and B2B operators, so the patterns fit that kind of audience best.

If the person gives you a voice guide, read it first. Where it differs from this file, it wins.

## How to write a post

A post doesn't have to fit a fixed template. `references/post-types.md` has optional templates for a trend post, an insight, a carousel, a remix, a talking video and a story with photos.

### 1. Find the one specific thing

Every post needs something only the writer has: a number that changed, a thing they built, a test they ran, a mistake they saw, a decision and why. A post that could have been written without their input is a failure.

- Use only facts, numbers, names and quotes they gave you. Flag anything you had to assume.
- If the input is too thin for the angle you want, ask one short question or pick an angle the input can carry.
- For a **remix** of someone else's post, take the structure and the idea, never the sentences. Every specific must be the writer's own. `references/teardowns.md` shows how top posts are built beat by beat.
- For a **trend post** (news, or something people are discussing), the writer gives the take. Never choose the angle for them: ask for it. Check the facts first, and say in words who did or said it.

### 2. Pick the angle

Read `references/angles.md` for the full playbook. The short version, for AI and agency topics:

| Angle | In AI posts | In agency posts | Use it for |
|---|---:|---:|---|
| Giveaway ("Comment WORD and I'll send it") | 0.61 | 0.55 | Templates, workflows, prompt packs, walkthroughs the writer can actually send |
| Own result or proof (I/my + a number) | 0.59 | 0.56 | Hours saved, output shipped, numbers from the writer's own work |
| Something built with AI (demo) | 0.58 | 0.53 | A tool, agent or workflow they made, and what it does |
| Struggle or a hard lesson | 0.56 | 0.56 | What broke, what it cost, what changed |
| Client result or case study | 0.55 | 0.52 | Only with a real client and real numbers |
| How-to, framework or process | 0.54 | 0.50 | Steps they actually use |
| News, made about the reader | 0.53 | 0.52 | A release or headline, plus what the reader should do |
| Opinion or hot take on its own | 0.50 | 0.50 | Only when backed by something they did or saw |
| Pricing, offers, retainers | 0.50 | 0.46 | Weakest angle; avoid as the main angle |

Personal life and behind-the-scenes posts win in agency posts (0.65 and 0.60, small samples) but lose when the post is about AI (0.46 and 0.45). Keep AI posts about the work.

### 3. Pick the format

| Format | Creator percentile | Note |
|---|---:|---|
| Several photos (multi-image), any length | 0.64 to 0.65 | Strongest format in the set. Real screenshots of a build count. |
| Single image, under 1,500 characters | 0.53 | Solid default |
| Text only, 1,000 to 1,499 characters | 0.52 | Fine when the writing carries it. Under 1,000 characters drops to 0.43 |
| Video, any length | 0.46 to 0.47 | Below average; the caption must work with the sound off |
| Carousel (PDF slides) | 0.42 to 0.53 | Below average on score, but carousels are **2.1x as likely** to be in the creator's top quarter for reposts. Use them for reach, with a full caption |
| Link or article post | 0.41 to 0.50 | Weakest. Never put a link in the post |

### 4. Write three hooks

The hook is the first line. Write three from different patterns in `references/hook-library.md` and mark the one you recommend.

- **6 to 8 words is the sweet spot** (0.54). 1 to 5 words: 0.52. Past 12 words it drops below average (0.48 to 0.49). Hard ceiling: 17 words.
- **Start with "I", "My" or a time marker** ("Last week", "In 2019", "At 16"). "I" and "My" openers: 0.55. In AI posts, "My/Our" reached 0.65 and time markers 0.59.
- **Don't start with "You", "Most", "Everyone", "Nobody", "Stop" or a question word.** "You/Your": 0.46. "Most/Everyone/Nobody": 0.45 overall and 0.42 in agency posts. "How/Why/What" in AI posts: 0.43. Hooks ending in a question mark: 0.48.
- **Put something concrete in it.** An age: 0.65 (small sample). A time marker: 0.54. A money figure: 0.53. A hook with none of these, and no AI tool or famous name either, drops to 0.49.
- **Avoid "you" in the hook entirely** (0.48). Say what the writer did; the reader applies it to themselves.

### 5. Write line 2

Line 2 decides whether anyone clicks "see more".

- **A line in parentheses: 0.62.** 56% of posts with one made the top 30%. Example shape: "Fiverr bought us for $92M." / "(Then they left us alone.)"
- **A very short line (5 words or fewer): 0.53.**
- **Starting line 2 with "But", "And", "So" or "Then": 0.48.** Weaker than a fresh short line.
- **No line 2 at all** (one-line posts): 0.44.

### 6. Write the body

- **Length: 1,000 to 2,000 characters** (0.52). 600 to 999 and 2,000 to 2,999 are fine (0.51). Under 600 characters is the single clearest loser in the data (0.40 to 0.41).
- **Many short lines.** 21 to 30 lines: 0.53. 31+ lines: 0.57. 6 lines or fewer: 0.44. Under 8 words per line: 0.54. 16 to 22 words per line: 0.48.
- **Punch lines.** Posts with 6+ lines of 4 words or fewer: 0.56. Posts with none: 0.47.
- **Plain words.** Reading level under grade 5: 0.52. Grade 7 to 9: 0.48. Sentences averaging 15+ words: 0.47 to 0.48.
- **Numbers.** Posts with no numbers at all: 0.47. Put real figures in: hours, dollars, counts, days.
- **First person.** Posts where "I/my/me" outnumber "you/your": 0.53. The reverse: 0.48.
- **Lists help a little** (any list: 0.51 to 0.54; no list: 0.49). Use numbers, arrows (→) or "-". No emoji bullets.
- **Tie AI to a result.** AI as a subject doesn't lift a post. AI plus the writer's own result, build or giveaway does.
- **Define tools in one plain line** the first time ("MCP lets Claude talk to your other apps through one connection").
- `references/craft-rules.md` has the phrase-level data: wording that over-indexed in top posts ("I built a", "last week I", "what I did", "cost me", "I'll send it over") and wording that under-indexed ("your business", "3 things", "in 90 days", "full breakdown", "a call").

### 7. Close it

| Close | Effect |
|---|---|
| "Comment WORD and I'll send it" | 1.6x to 1.7x as common in top posts; about 3x the comments per like. Best close when there's something to give |
| P.S. line | 15% of top posts against 8% of the rest |
| Plain statement or punchline | The default (58% of top posts). Make the last line land a point |
| Open question | No lift on score, small lift on comments (1.09x) |
| "Agree?" / "Thoughts?" | 0.6x within creators. Don't |
| Link or "link in comments" | 0.5x to 0.65x within creators. Posts using "a call" or "sales call" wording land at 0.43. Don't |

### 8. Apply hard rules

These override every pattern above.

- **No em dashes, anywhere.** Asides take parentheses or paired commas. A hard break takes a full stop. A list or explanation takes a colon. Ranges take "to" (5 to 7). Hyphens in compound words are fine.
- **Key point first.** No warm-up openers.
- **No contrast constructions** in any form ("it's not just X, it's Y", "this isn't about A, it's about B", "not only... but also"). Name the specific thing instead. Several top posts in the data use this shape; the rule keeps the writing specific.
- **No unearned superlatives** (best, only, first, ultimate, revolutionary, world-class, cutting-edge, industry-leading, unmatched, definitive) unless a number, source or checkable fact sits behind it.
- **Banned words and phrases:** unleash, game changing, game-changer, dive into, deep dive, straightforward, unlock, it's worth noting, at the end of the day, delve, elevate, seamless, robust, empower, transformative, harness, embark, realm, tapestry, testament to, navigate the landscape, in today's fast-paced world, crucial, pivotal, foster, underscore, moreover, furthermore, that being said, in conclusion, synergy, leverage, circle back, touch base, align on, bandwidth, low-hanging fruit, move the needle, reach out, ideate, operationalize, holistic, ecosystem, here's the thing, the truth is.
- **Plain text only.** No markdown (asterisks show up as literal characters), no unicode bold, no emojis, no hashtags. Neither emojis nor hashtags showed a consistent effect within creators, so these rules cost nothing.
- **Parentheticals:** two or three per post at most, carrying edge, humor or a quiet correction. A ceiling, not a quota.
- **Bad news, costs and limits** go in the first or second sentence, said plainly.

### 9. Check the draft

If you can run code, save the draft as a text file and run:

```
python3 scripts/check_draft.py draft.txt
```

It flags every hard-rule break and scores the draft against the data patterns. Fix every hard-rule failure. Aim for 75+ on the data score.

The score was tested on all 3,453 posts in the data: posts scoring under 40 landed at 0.41 with 16% in the top 30%; posts scoring 75 to 84 landed at 0.57 with 45% in the top 30%; 85+ landed at 0.61 with 49%. It measures form, not substance, so a strong specific from the writer still matters more than the last few points. Never pad a post with invented detail to raise the score.

If you can't run code, go through the checklist at the end of `references/craft-rules.md`.

### 10. Deliver

1. **Three hook options**, the recommended one marked, each tagged with its pattern.
2. **The post**, with the recommended hook, ready to paste.
3. **One line of notes:** angle, format suggestion, character count, check score if run, and anything you assumed or need the writer to confirm.

## When and how often to post

From the same data (posting day in UTC; the creators live in different time zones, so treat this as a direction):

- **Monday to Wednesday did best** (0.52 each). Thursday (0.48) and Saturday (0.45) did worst. Put the strongest post of the week early in the week.
- **Space posts out.** A creator's second post on the same day landed at 0.48. Posts 3 to 6 days after the previous one: 0.52. After a gap of 7+ days: 0.58. Never post twice in one day.
- **Avoid 00:00 to 06:00 UTC** (0.44).

## Reference files

- `references/angles.md`: the 12 angles with numbers overall, in AI posts and in agency posts, how each builds authority, and top posts to study.
- `references/hook-library.md`: 14 hook patterns with templates, evidence, examples from top posts and fill-in openers.
- `references/craft-rules.md`: body, rhythm, phrases that win and lose, closes, what drives comments and reposts, and the pre-delivery checklist.
- `references/teardowns.md`: 9 top posts broken down beat by beat, so a remix copies the structure and nothing else.
- `references/creator-playbooks.md`: what each of the top creators does differently, with numbers. Use it to borrow one creator's formula on purpose.
- `references/post-types.md`: optional templates for a trend post, an insight, a carousel, a remix, a talking video and a story with photos.
- `references/what-the-data-says.md`: method and every table behind the numbers in this skill.
- `references/top-posts-index.csv`: all 1,036 top posts ranked, with creator, format, angle, hook type, line-2 type, closing type, metrics, first line and link. Rows with `life_event = yes` (graduations, new jobs, hiring, birthdays) score on congratulations; don't copy them.
- `scripts/check_draft.py`: the draft checker.
