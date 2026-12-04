#!/usr/bin/env python3
"""Check a LinkedIn draft against the hard rules and the measured patterns.

Usage:
    python3 check_draft.py draft.txt
    python3 check_draft.py - < draft.txt
    python3 check_draft.py draft.txt --json

Hard rules: any failure means the draft must be rewritten (exit code 1).
Data score: 0 to 100, built from patterns measured on 3,453 competitor posts
(creator percentile, see references/what-the-data-says.md). Aim for 75+.
"""
import json
import re
import sys

BANNED = [
    "unleash", "game changing", "game-changing", "game changer", "game-changer", "dive into", "deep dive",
    "straightforward", "unlock", "it's worth noting", "at the end of the day", "delve", "elevate", "seamless",
    "robust", "empower", "transformative", "harness", "embark", "realm", "tapestry", "testament to",
    "navigate the landscape", "in today's fast-paced world", "fast-paced world", "crucial", "pivotal", "foster",
    "underscore", "moreover", "furthermore", "that being said", "in conclusion", "synergy", "leverage",
    "circle back", "touch base", "align on", "bandwidth", "low-hanging fruit", "move the needle", "reach out",
    "ideate", "operationalize", "holistic", "ecosystem", "here's the thing", "the truth is",
]
SUPERLATIVES = ["best", "only", "first", "revolutionary", "ultimate", "definitive", "unmatched", "world-class",
                "cutting-edge", "industry-leading"]
CONTRAST = [r"\bit'?s not (just |only |about )?[^.\n]{1,60}[,;.]\s*it'?s\b",
            r"\b(isn'?t|wasn'?t|is not|was not) (just |only )?about [^.\n]{1,60}[,;.]?\s*(it'?s|it is|it was) about\b",
            r"\bnot only\b[^.\n]{1,80}\bbut( also)?\b",
            r"\b(this|that) isn'?t [^.\n]{1,40}[,;.]\s*(this|that|it)'?s\b"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF⭐⭕‼⁉™ℹⓂ〰〽㊗㊙]")
MATH_BOLD = re.compile("[\U0001D400-\U0001D7FF]")
DASHES = re.compile("[\u2014\u2013\u2015]")
LINK = re.compile(r"https?://|www\.|lnkd\.in|bit\.ly", re.I)
TOOLS = r"\b(ai|chatgpt|gpt|claude|openai|anthropic|gemini|llm|agents?|n8n|zapier|make|cursor|mcp|automation|premiere|resolve|slack|notion|hubspot|apify)\b"
TIME = r"\b(in|after|within|over) (\d+|one|two|three|a) (days?|weeks?|months?|years?|hours?|minutes?)\b|\blast (week|month|year|night)\b|\byesterday\b|\btoday\b|\bthis (week|month|year)\b|\b(19|20)\d\d\b|\bone night\b"


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith("le"):
        n -= 1
    return max(n, 1)


def fk_grade(text):
    sents = [s for s in re.split(r"[.!?\n]+", text) if s.strip()]
    words = re.findall(r"[A-Za-z']+", text)
    if not sents or not words:
        return 0.0
    return 0.39 * len(words) / len(sents) + 11.8 * sum(syllables(w) for w in words) / len(words) - 15.59


def first_word_group(hook):
    w = re.sub(r"[^\w$']", "", (hook.split() or [""])[0]).lower()
    if w in ("i", "i'm", "i've", "i'd", "i'll", "im", "my", "our", "we", "we're", "we've"):
        return "good"
    if w in ("last", "yesterday", "today", "in", "at", "after", "before", "since") or re.match(r"^(19|20)\d\d$", w):
        return "good"
    if w in ("you", "your", "you're", "most", "everyone", "nobody", "no", "every", "all", "stop", "don't", "dont",
             "never", "quit", "how", "why", "what", "who", "are", "is", "do", "does", "can", "should"):
        return "bad"
    return "neutral"


def check(text):
    text = text.replace("\r\n", "\n").strip()
    tl = text.lower().replace("’", "'")
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    hook = lines[0] if lines else ""
    l2 = lines[1] if len(lines) > 1 else ""
    hook_words = len(hook.split())
    words = re.findall(r"[A-Za-z0-9$%'’]+", text)

    hard, warn = [], []
    if DASHES.search(text):
        hard.append("Em dash or en dash found. Use parentheses, commas, a colon or a full stop.")
    for b in BANNED:
        if re.search(r"(?<![\w-])" + re.escape(b) + r"(?![\w-])", tl):
            hard.append(f"Banned word or phrase: '{b}'.")
    for rx in CONTRAST:
        m = re.search(rx, tl)
        if m:
            hard.append(f"Contrast construction: '{m.group(0)[:70]}'. Name the specific thing instead.")
    if EMOJI.search(text):
        hard.append("Emoji found. The hard rules allow none.")
    if re.search(r"(^|\s)#[A-Za-z]\w*", text):
        hard.append("Hashtag found. The hard rules allow none.")
    if re.search(r"\*\*|__|^#{1,6}\s|^\*\s", text, re.M):
        hard.append("Markdown found (asterisks, underscores or # headings). LinkedIn shows them as literal characters.")
    if MATH_BOLD.search(text):
        hard.append("Unicode bold or italic found.")
    if LINK.search(text):
        hard.append("Link found. Posts with links landed at 0.41 to 0.43; never put a link in the post.")
    for s in SUPERLATIVES:
        if re.search(r"\b" + re.escape(s) + r"\b", tl):
            warn.append(f"Superlative '{s}': keep it only if a number, source or checkable fact sits behind it.")
    if re.search(r"\b(agree|thoughts)\?\s*$", tl):
        warn.append("Ends on 'Agree?' or 'Thoughts?' (0.6x within creators).")
    parens = len(re.findall(r"\([^)]{3,}\)", text))
    if parens > 3:
        warn.append(f"{parens} parentheticals. The ceiling is 2 to 3.")

    # data score
    items = []

    def add(name, pts, max_pts, note):
        items.append(dict(item=name, points=pts, max=max_pts, note=note))

    c = len(text)
    if 1000 <= c <= 2000:
        add("Length", 15, 15, f"{c} characters (sweet spot 1,000 to 2,000)")
    elif 600 <= c < 1000 or 2000 < c < 3000:
        add("Length", 10, 15, f"{c} characters (fine; 1,000 to 2,000 is best)")
    elif c >= 3000:
        add("Length", 5, 15, f"{c} characters (very long)")
    else:
        add("Length", 0, 15, f"{c} characters (under 600 lands at 0.40)")

    if 6 <= hook_words <= 8:
        add("Hook length", 10, 10, f"{hook_words} words (6 to 8 is best)")
    elif hook_words <= 5 or 9 <= hook_words <= 12:
        add("Hook length", 7, 10, f"{hook_words} words")
    elif hook_words <= 17:
        add("Hook length", 3, 10, f"{hook_words} words (past 12 drops below average)")
    else:
        add("Hook length", 0, 10, f"{hook_words} words (over the 17-word ceiling)")

    g = first_word_group(hook)
    add("Hook first word", {"good": 8, "neutral": 4, "bad": 0}[g], 8,
        {"good": "starts with I, My, We or a time marker", "neutral": "neutral opener",
         "bad": "starts with You, Most, Everyone, Stop or a question word (0.43 to 0.46)"}[g])

    hl = hook.lower()
    concrete = bool(re.search(r"\d|\$|£", hook)) or bool(re.search(TIME, hl)) or bool(re.search(TOOLS, hl))
    pts = 7 if concrete else 0
    note = "has a number, time, money or named tool" if concrete else "nothing concrete (number, time, money, tool)"
    if re.search(r"\b(you|your)\b", hl):
        pts = max(0, pts - 3)
        note += "; uses 'you' (0.48)"
    add("Hook specifics", pts, 7, note)
    add("Hook is a statement", 0 if hook.endswith("?") else 3, 3, "question hook (0.48)" if hook.endswith("?") else "statement")

    if not l2:
        add("Line 2", 0, 10, "missing (one-line posts: 0.44)")
    elif re.match(r"^\(.*\)$", l2):
        add("Line 2", 10, 10, "parenthetical (0.62)")
    elif len(l2.split()) <= 5:
        add("Line 2", 8, 10, "very short (0.53)")
    elif re.match(r"^(but|and|so|then|now)\b", l2, re.I):
        add("Line 2", 3, 10, "starts with But/And/So/Then (0.48)")
    else:
        add("Line 2", 5, 10, "ordinary sentence (0.50); try a parenthetical or 5 words or fewer")

    n = len(lines)
    add("Line count", 10 if n >= 21 else 7 if n >= 13 else 4 if n >= 7 else 0, 10, f"{n} lines (21+ is best)")
    punch = sum(1 for l in lines if len(l.split()) <= 4)
    add("Punch lines", 8 if punch >= 6 else 6 if punch >= 3 else 3 if punch >= 1 else 0, 8, f"{punch} lines of 4 words or fewer")
    nums = len(re.findall(r"\$?\d[\d,\.]*[kKmM%]?", text))
    add("Numbers", 7 if nums >= 3 else 4 if nums >= 1 else 0, 7, f"{nums} numbers")
    i_n = len(re.findall(r"\b(i|my|me|i'm|i've)\b", tl))
    you_n = len(re.findall(r"\b(you|your|you're)\b", tl))
    add("First person", 6 if i_n >= you_n else 0, 6, f"I/my/me {i_n} vs you/your {you_n}")
    grade = fk_grade(text)
    add("Reading level", 5 if grade < 5 else 3 if grade < 7 else 0, 5, f"grade {grade:.1f} (under 5 is best)")

    tail = " ".join(lines[-4:])
    last = lines[-1] if lines else ""
    if re.search(r"(?i:comment|type|reply)\s+['\"“”]?[A-Z]{3,}\b", tail) or any(re.match(r"^p\.?s\.?", l, re.I) for l in lines[-3:]):
        add("Close", 8, 8, "keyword CTA or P.S.")
    elif last.endswith("?"):
        short = len(last.split()) <= 4
        add("Close", 0 if short else 3, 8, "short question close (0.6x)" if short else "open question (no lift)")
    elif LINK.search(last):
        add("Close", 0, 8, "link close (0.58x)")
    else:
        add("Close", 6, 8, "statement or punchline")
    add("Parentheticals", 3 if 1 <= parens <= 3 else 1 if parens == 0 else 0, 3, f"{parens} (1 to 3 is the target)")

    score = sum(i["points"] for i in items)
    stats = dict(characters=c, words=len(words), lines=n, hook_words=hook_words, punch_lines=punch, numbers=nums,
                 reading_grade=round(grade, 1), parentheticals=parens)
    return dict(hard_rule_failures=hard, warnings=warn, data_score=score, breakdown=items, stats=stats)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    src = sys.argv[1]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    r = check(text)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
    else:
        print("HARD RULES:", "PASS" if not r["hard_rule_failures"] else f"FAIL ({len(r['hard_rule_failures'])})")
        for h in r["hard_rule_failures"]:
            print("  x", h)
        for w in r["warnings"]:
            print("  ! ", w)
        print(f"\nDATA SCORE: {r['data_score']}/100")
        for i in r["breakdown"]:
            print(f"  {i['item']:20s} {i['points']:>2}/{i['max']:<2}  {i['note']}")
        print("\nSTATS:", ", ".join(f"{k} {v}" for k, v in r["stats"].items()))
    sys.exit(1 if r["hard_rule_failures"] else 0)


if __name__ == "__main__":
    main()
