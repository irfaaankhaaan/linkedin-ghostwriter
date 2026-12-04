# Post types (optional)

Templates for four common post types: a teaching carousel, a remix, a talking video and a story with photos. Use one when the post clearly is one of these. Any other post follows the main workflow in SKILL.md.

**Numbers** are creator percentiles (where a post ranked among that creator's own posts; 0.50 = typical).

**A note on scheduling:** Monday to Wednesday did best in the data (0.52 each) and Thursday did worse (0.48). Multi-photo story posts are the strongest format (0.64 to 0.65), so give them an early-week slot.

---

## Carousel (teaching a tool)

**What the data says:**
- Carousels score below average when the caption runs long (1,000 to 1,499 characters: 0.47; 1,500+: 0.42) and about average under 1,000 characters (0.53).
- They are the strongest repost driver in the set: 2.1x as likely to land in the creator's top quarter for reposts. Teaching carousels are for reach.
- Keep the caption under 1,000 characters and let the slides teach.

**Open on what the tool did in the writer's work, not on what the tool is.** "What is MCP?" is a question hook ("How/Why/What" openers in AI posts: 0.43). "I connected Claude to [tool] with MCP and it [did a specific job] in [time]." is a result hook, filled from a real setup.

**Caption template (600 to 1,000 characters):**
1. Hook: the result the writer got with the tool.
2. Line 2: a parenthetical or a 5-word line.
3. One plain line saying what the tool is.
4. Why the reader should care (time, margin, delivery, headcount).
5. 3 to 4 short items on what it does for the reader's business.
6. One honest limit.
7. Close: "Comment [WORD] and I'll send the setup guide." if there's an asset, otherwise a statement.

---

## Remix

**Source:** a post from `top-posts-index.csv` that fits the writer's audience (filter by `angles` and `topics`, skip `life_event = yes`), or any post the writer brings.

**How to remix without copying:**
1. Write the source's skeleton in one line per beat. `teardowns.md` shows nine worked examples.
2. Take the writer's angle from their input. Every specific (numbers, tools, people, story) must be theirs.
3. Rebuild on the same skeleton in their words. No sentence from the source, and no rare phrase lifted from it.
4. If the writer is responding to the source idea, they can say so ("Saw a post this week saying X. Here's what I've seen.") without tagging the creator unless they want to.
5. Put the source rank and link in the delivery notes.

**If the writer's angle is thin:** ask one question that would give the post its specific detail. A remix with nothing of the writer in it is a paraphrase, and that counts as a failure.

---

## Talking video

**What the data says:** video posts land at 0.46 to 0.47 at every caption length, but they're 1.57x as likely to be among the creator's most-reposted posts. Most readers never press play, so the caption has to stand on its own.

**Caption template:**
1. Hook: the point of the video in one line, written to work with the sound off.
2. Line 2: the stakes or the twist.
3. The argument or story from the video in 8 to 15 short lines, with the specific numbers and moments from the transcript.
4. One line the viewer should keep.
5. Close: a statement, or "Comment [WORD] and I'll send [the prompts or files]."

---

## Story with photos

**What the data says:** multi-photo posts are the strongest format at any length (0.64 to 0.65). Personal-timeline posts formed the strongest topic cluster (0.57). In agency posts, personal and behind-the-scenes angles land at 0.60 to 0.65; in AI posts they drop to 0.45 to 0.46, so keep the story about running the business, with AI as a detail.

**Template:**
1. Hook: an origin line, a result with a time, or a scene (`hook-library.md` patterns 1, 2, 7 and 10).
2. Line 2: why the writer is telling you, or the stakes.
3. The setup in 2 or 3 short lines, concrete details only.
4. The turn: the moment or decision that changed it.
5. What the writer did: 2 to 4 specific actions.
6. What changed, with the number or the plain fact.
7. The lesson in one line, for the reader.
8. P.S. (optional): a side detail or what's next.

**Photos:** 3 to 5 real ones from the story (the setup, the screen, the team, the moment).
