# What the data says

Method, the per-creator numbers, timing, and the top-30% comparisons. The hook, angle, body, phrase, close and format tables live in `hook-library.md`, `angles.md` and `craft-rules.md`.

## Method

**Source:** the last 200 posts (reposts without the creator's own text excluded) from 23 creators in the agency, AI and B2B space, scraped from LinkedIn with Apify on 3 December 2026. 4,430 posts came back.
- Charlie Phillips' profile hit a connection error in the first run, so he was scraped again on his own (200 posts).
- The same error stopped Bakhtawar Ashhar at 189 posts. She wasn't rerun.
- Shengkun Y. returned 41 posts.

**Filters (applied before anything else):**

| Removed | Posts |
|---|---:|
| Image posts with a caption under 600 characters | 520 |
| Video posts with a caption under 600 characters | 333 |
| Quote posts with under 400 characters of the creator's own text | 76 |
| Carousels with a caption under 600 characters | 48 |
| **Total removed** | **977** |

3,453 posts remained. Posts from the last 3 days and 20 posts written by someone else on a creator's feed (collaborations, company pages) were kept, scored on the feed owner's follower count.

**Score:** (reactions + 3 × comments + 2 × reposts) ÷ followers, with followers counted as at least 1,000. Comments weigh most because they take effort.

**Top 30%:** the 1,036 highest-scoring posts across all creators, with no creator allowed more than 10% of the slots (103). Three creators hit that cap: Syed Attaullah Shah, Cameron England and Bakhtawar Ashhar. No creator had under 1,000 followers, so the "10 best posts only" rule for small accounts never applied.

**Creator percentile (the main measure in this skill):** every post was ranked among its own creator's posts, from 0.00 (their worst) to 1.00 (their best). A feature that makes no difference averages 0.50. This cancels out the fact that some creators simply have more engaged audiences, so it isolates the effect of the writing. For each result, the standard error is about 0.29 divided by the square root of the number of posts; ** marks results more than two standard errors from 0.50 (unlikely to be noise).

**Text measures:** angles, hook types, topics and phrases were detected with keyword patterns written for this data set and checked against samples. Treat them as good directions rather than exact counts. Topic clusters come from a statistical model (NMF) run on the post text. Reading level is Flesch-Kincaid with an approximate syllable count.

**What the score can't see:** impressions (LinkedIn doesn't show them), and follower counts at the time of posting. Follower counts are today's, so older posts are judged against a bigger audience than they had. 83% of the top posts are from 2026.

## Per creator

| Creator | Followers | Posts scraped | After filters | In top 30% | Posts per week | Median score |
|---|---:|---:|---:|---:|---:|---:|
| Syed Attaullah Shah | 20,850 | 200 | 179 | 103 | 3.0 | 2.46% |
| Cameron England | 11,939 | 200 | 151 | 103 | 5.4 | 5.84% |
| Bakhtawar Ashhar | 5,014 | 189 | 139 | 103 | 1.6 | 1.24% |
| Oyinkro K | 15,054 | 200 | 163 | 100 | 2.5 | 0.62% |
| Ben Sharf | 19,462 | 200 | 183 | 83 | 2.9 | 0.50% |
| Jovan Miljevic | 4,894 | 200 | 170 | 77 | 0.9 | 0.49% |
| Daniella Wainwright | 21,329 | 200 | 196 | 71 | 5.4 | 0.45% |
| Charlie Phillips | 32,266 | 200 | 190 | 68 | 7.1 | 0.44% |
| Lior Pozin | 18,256 | 200 | 179 | 66 | 3.1 | 0.40% |
| Nick Saraev | 64,226 | 200 | 193 | 47 | 7.0 | 0.37% |
| Alec Paul | 13,529 | 200 | 79 | 43 | 4.7 | 0.67% |
| Amelia Miller | 44,492 | 200 | 125 | 38 | 7.2 | 0.33% |
| Tommy Clark | 54,088 | 200 | 180 | 34 | 4.3 | 0.30% |
| Peter Caputa | 40,847 | 200 | 197 | 33 | 5.5 | 0.22% |
| Shengkun Y. | 3,623 | 41 | 23 | 21 | 0.2 | 3.26% |
| Chris Do | 635,536 | 200 | 166 | 13 | 3.1 | 0.16% |
| Frank Sondors | 40,768 | 200 | 101 | 13 | 11.9 | 0.19% |
| Jordan Ross | 39,433 | 200 | 147 | 8 | 5.2 | 0.07% |
| Jeff Su | 100,653 | 200 | 157 | 6 | 2.6 | 0.20% |
| Jason Swenk | 15,462 | 200 | 141 | 3 | 4.3 | 0.16% |
| Guillermo Flor | 293,271 | 200 | 149 | 1 | 312.9 | 0.01% |
| Koka Sexton | 41,026 | 200 | 130 | 1 | 6.0 | 0.03% |
| Luis Xavier | 7,771 | 200 | 115 | 1 | 1.2 | 0.03% |

"Median score" is the creator's typical post: engagement as a percentage of followers. "Posts per week" is all scraped posts divided by the weeks between the creator's oldest and newest post. Guillermo Flor's figure is real: his 200 posts span four and a half days.

Accounts between 4,000 and 25,000 followers filled 73% of the top 30%. Engagement per follower falls as an account grows, so mid-size accounts come out ahead on this score. Their patterns are also the easiest to use for a growing account.

## Timing and spacing

Posting day and hour are in UTC. The creators live in different time zones, so read these as directions.

| Day (UTC) | Posts | Creator percentile |
|---|---:|---:|
| Monday | 611 | 0.52 |
| Tuesday | 712 | 0.52 |
| Wednesday | 645 | 0.52 |
| Sunday | 209 | 0.50 |
| Friday | 435 | 0.48 |
| Thursday | 643 | 0.48 ** |
| Saturday | 198 | 0.45 ** |

| Hour (UTC) | Posts | Creator percentile |
|---|---:|---:|
| 00:00 to 05:59 | 177 | 0.44 ** |
| 06:00 to 09:59 | 647 | 0.50 |
| 10:00 to 13:59 | 1,123 | 0.51 |
| 14:00 to 17:59 | 1,076 | 0.50 |
| 18:00 to 23:59 | 430 | 0.51 |

| Days since the creator's previous post | Posts | Creator percentile |
|---|---:|---:|
| Same day | 1,261 | 0.48 ** |
| 1 to 2 days | 1,428 | 0.50 |
| 3 to 6 days | 580 | 0.52 |
| 7+ days | 161 | 0.58 ** |

A creator's second post on the same day does worse than their usual post, and a post after a longer break does better. Never post twice in one day.

## Top 30% against the rest

These compare the 1,036 selected posts with the other 2,417. They're kept for reference; the creator-percentile tables in the other files are the fairer test.

**Format mix of the top 30%:** single image 634, text 136, video 117, multi-photo 90, carousel 31, link or article 27, poll 1.

**Median top post:** about 1,210 characters, 213 words, 17 lines, about 12 words per line, first line of 11 words.

| Feature | Top 30% | Rest |
|---|---:|---:|
| List of 3+ items | 45.2% | 34.2% |
| Any number or $ figure | 58.6% | 51.5% |
| "I, my, me" per 100 words | 2.6 | 1.5 |
| P.S. | 15.9% | 8.4% |
| "Comment WORD" | 4.8% | 2.8% |
| A link in the text | 10% | 19% (all posts) |
| Any emoji | 46.7% | 36.0% |
| Any hashtag | 9.9% | 15.2% |
| Quote post | 0.2% | 0.9% |

Emojis look like a win here, but within each creator they make no difference (39.6% against 39.0%), so the difference comes from which creators use them.

**Life-event posts:** 68 of the top 1,036 are graduations, new jobs, hiring updates, birthdays, weddings, holidays and "We did it!!" launches. They score on congratulations from the creator's network and are marked `life_event = yes` in `top-posts-index.csv`.

## Does the checker score predict performance?

`scripts/check_draft.py` was run on all 3,453 competitor posts and its data score compared with each post's creator percentile:

| Checker score | Posts | Creator percentile | In top 30% |
|---|---:|---:|---:|
| 0 to 39 | 361 | 0.41 | 16% |
| 40 to 54 | 828 | 0.45 | 21% |
| 55 to 64 | 954 | 0.51 | 29% |
| 65 to 74 | 799 | 0.53 | 38% |
| 75 to 84 | 413 | 0.57 | 45% |
| 85 to 100 | 98 | 0.61 | 49% |

Every step up in score is a step up in performance. The overall correlation is modest (Spearman 0.18), which is expected: the score checks form, and the angle and the specific detail carry the rest.
