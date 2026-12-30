# LinkedIn Ghostwriter

A Claude skill that writes LinkedIn posts from patterns measured on 3,453 real posts by 23 agency, AI and B2B creators. Each rule comes with a number behind it, and a checker script scores your draft before you post.

## What's inside

```
linkedin-ghostwriter/
├── SKILL.md                          the workflow Claude follows
├── references/
│   ├── angles.md                     12 post angles, with numbers for AI and agency topics
│   ├── hook-library.md               14 hook patterns, first-word and length data, line-2 data
│   ├── craft-rules.md                body, rhythm, phrases that win and lose, closes, checklist
│   ├── teardowns.md                  9 top posts broken down beat by beat
│   ├── creator-playbooks.md          what each top creator does differently
│   ├── post-types.md                 trend, insight, carousel, remix, talking video and story templates
│   ├── what-the-data-says.md         method and the full tables
│   └── top-posts-index.csv           the 1,036 top posts, ranked and tagged, with links
└── scripts/
    └── check_draft.py                scores a draft and flags rule breaks
linkedin-ghostwriter.skill            the same folder, zipped, ready to upload to Claude
```

## How the data was built

1. **Scrape.** The last 200 posts from each of 23 creators were pulled with Apify in December 2026 (4,430 posts).
2. **Filter.** Video, image and carousel posts with captions under 600 characters were removed (the content lives in the media, not the text), plus quote posts with under 400 characters of the creator's own words. 3,453 posts remained.
3. **Score.** Each post got (reactions + 3 × comments + 2 × reposts) ÷ followers.
4. **Rank within each creator.** Every post was placed among its own creator's posts, from 0.00 (their worst) to 1.00 (their best). Comparing a creator only with themselves strips out audience size and loyalty, so what's left is the effect of the writing. A feature that makes no difference averages 0.50.
5. **Measure.** Angles, hooks, line 2, length, rhythm, phrases, closes, formats, timing and topic clusters were each tested this way.

## What the data found

- **Authority comes from proof.** In AI posts, giveaways (0.61), the writer's own results (0.59) and things they built (0.58) win. Opinions (0.50) and predictions (0.52) don't carry a post on their own.
- **Short, personal hooks win.** 6 to 8 words is the sweet spot. Opening with "I" or "My" lands at 0.55; opening with "You" (0.46) or "Most / Everyone / Nobody" (0.45) loses.
- **Line 2 in parentheses is the strongest single move** (0.62; 56% of those posts reached the top 30%).
- **Under 600 characters is the clearest loser** (0.40). 1,000 to 2,000 characters across 20+ short lines does best.
- **Multi-photo posts are the strongest format** (0.64 to 0.65). Carousels score below average but are 2.1x as likely to be heavily reposted. Link posts are the weakest.
- **"Comment WORD and I'll send it" is the best close** when there's something to give: about 3x the comments per reaction.
- **Wording that wins:** "I built a", "last week I", "what I did", "I'll send it over". **Wording that loses:** "your business", "3 things", "in 90 days", "full breakdown", "a call".
- **Timing:** Monday to Wednesday beat Thursday to Saturday, and a second post on the same day underperforms.

## Install

**Claude (web or desktop app):** download `linkedin-ghostwriter.skill` and upload it in Claude's skills settings, if your plan and organization allow custom skills.

**Claude Code:** copy the `linkedin-ghostwriter` folder into `~/.claude/skills/`.

## Use it

Ask Claude for a post the way you'd brief a ghostwriter, with the real detail:

> Write a LinkedIn post about the n8n workflow I built that cut our client reporting from 3 hours to 20 minutes. Readers are agency owners.

> Remix the structure of post #41 from the index for my story about firing a client.

> Trend post: OpenAI just launched [the news]. My take: it won't save anyone time until their files are in order. Check the facts first.

> Score this draft and tell me what to fix.

The skill asks for missing specifics instead of inventing them, writes three hook options, and checks the draft. For a trend post it asks for your take if you didn't give one: the angle is always yours.

## Use it inside a content system

This is the kind of writing guide I run my own LinkedIn content system on: ideas in a Google Sheet, drafts by Claude, approval in Slack. There is a free version with a step by step setup guide at [zajilabs.com/free-ai-systems/content-system](https://zajilabs.com/free-ai-systems/content-system/). To give it this skill, open the Ghostwriter Skill tab in your sheet, replace the text next to SKILL.md with the text of `SKILL.md` from here, and add one row for each reference file you want it to read (file name in the first column, the text in the second). `post-types.md`, `hook-library.md` and `craft-rules.md` are a good start. Leave out `top-posts-index.csv`: it is too big for a sheet cell.

## The checker

```
python3 linkedin-ghostwriter/scripts/check_draft.py draft.txt
```

It flags hard-rule breaks (em dashes, banned filler words, "it's not X, it's Y" constructions, emojis, hashtags, markdown, links) and gives a 0 to 100 score against the measured patterns. Tested on the 3,453 posts: drafts scoring 85+ reached the top 30% 49% of the time; drafts under 40, 16% of the time.

The hard rules are a house style. If yours differs, edit Step 8 in `SKILL.md` and the lists at the top of `check_draft.py`.

## Notes on the data

- The posts are public LinkedIn posts. First lines and links in `top-posts-index.csv` belong to their authors and are there for study, not for copying. The skill is built to reuse structure, never sentences.
- These are patterns across 23 creators, not guarantees. Follower counts are from the scrape date, so older posts are judged against a bigger audience than they had.
- The creators were picked for the agency, AI and B2B space. The patterns fit that kind of audience best.
