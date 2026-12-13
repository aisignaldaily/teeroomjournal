#!/usr/bin/env python3
"""Flag AI-sounding writing in guide markdown before publishing.

Usage: python3 style_check.py src/guides/<slug>.md [more.md ...]
       python3 style_check.py --all        (every guide, report only)
Exit code 1 if a new/changed guide has problems to fix. Fix every FIX line;
WARN lines are judgement calls.
"""
import glob
import os
import re
import sys

PHRASES = [
    # stock AI openers, transitions and filler
    r"the short answer", r"in short,", r"bottom line", r"here'?s the (?:thing|deal|catch|kicker)",
    r"whether you'?re", r"whether you are", r"in today'?s", r"when it comes to", r"it'?s (?:important|worth) (?:to note|noting)",
    r"keep in mind", r"it'?s no secret", r"let'?s (?:dive|break|take a look|explore)", r"dive (?:in|into)", r"delve",
    r"navigate the", r"the (?:world|landscape|realm) of", r"game[- ]changer", r"seamless(?:ly)?", r"robust",
    r"elevate", r"embark", r"look no further", r"at the end of the day", r"ultimately,",
    r"crucial", r"peace of mind", r"hassle[- ]free", r"top[- ]notch", r"a testament to", r"plethora", r"myriad",
    r"in conclusion", r"to sum up", r"overall,", r"that said,", r"needless to say", r"rest assured",
    r"we'?ve got you covered", r"you'?re not alone", r"stands out as", r"boasts", r"ensure(?:s)? that",
    r"not just .{1,40}? but (?:also )?", r"more than just", r"tailored to", r"cutting[- ]edge", r"state[- ]of[- ]the[- ]art",
]
OPENERS = [r"^the short answer", r"^short answer", r"^quick answer", r"^in short", r"^if you'?re (?:looking|wondering|shopping)",
           r"^choosing (?:the|a) ", r"^when it comes to", r"^whether you"]


def body(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def prose(text):
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") or s.startswith("<") or s.startswith("```") or s.startswith("!["):
            continue
        out.append(line)
    return "\n".join(out)


def first_words(text, n=6):
    t = re.sub(r"[*_#>\[\]()]", "", prose(body(text))).strip().lower()
    return " ".join(t.split()[:n])


def check(path, others):
    raw = open(path, encoding="utf-8").read()
    b = prose(body(raw))
    words = max(1, len(b.split()))
    per_k = 1000 / words
    fixes, warns = [], []
    low = b.lower()
    for p in PHRASES:
        n = len(re.findall(p, low))
        if n:
            fixes.append(f"stock phrase /{p}/ x{n}: rewrite in plain words")
    opening = re.sub(r"[*_]", "", b.strip().split("\n\n")[0]).strip().lower()
    for p in OPENERS:
        if re.search(p, opening):
            fixes.append(f"templated opener /{p}/: start with the answer itself (a number or a pick)")
    dashes = b.count("—") + b.count(" -- ")
    if dashes * per_k > 2:
        fixes.append(f"em dashes: {dashes} ({dashes*per_k:.1f}/1000 words, max 2): use commas, colons or full stops")
    bold = len([m for m in re.findall(r"\*\*([^*]+)\*\*", b) if not m.strip().endswith("?")])
    if bold * per_k > 6:
        fixes.append(f"bold: {bold} ({bold*per_k:.1f}/1000 words, max 6): bold only the one figure per section that matters")
    tm = re.search(r"^title:\s*(.+)$", raw, re.M)
    if tm and len(tm.group(1).strip().strip('"\'')) > 60:
        warns.append(f"title is {len(tm.group(1).strip())} chars: Google shows about 60; put the searcher phrase first and cut the rest")
    bullets = len(re.findall(r"^\s*[-*] ", b, re.M))
    if bullets * per_k > 25:
        warns.append(f"bullets: {bullets} ({bullets*per_k:.0f}/1000 words): turn some lists into sentences")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", b)) if len(s.split()) > 2]
    if len(sents) > 20:
        lens = [len(s.split()) for s in sents]
        mean = sum(lens) / len(lens)
        sd = (sum((x - mean) ** 2 for x in lens) / len(lens)) ** 0.5
        if sd < 6:
            warns.append(f"sentence lengths too even (mean {mean:.0f}, spread {sd:.1f}): mix short and long sentences")
    starts = [s.split()[0].lower() for s in sents if s.split() and s.split()[0][0].isalpha()]
    for i in range(len(starts) - 2):
        if starts[i] == starts[i + 1] == starts[i + 2] and starts[i] not in ("the", "a"):
            warns.append(f"three sentences in a row start with '{starts[i]}'")
            break
    triads = len(re.findall(r"\b\w+, \w+,? and \w+\b", b))
    if triads * per_k > 6:
        warns.append(f"lists of three: {triads}: vary rhythm, not everything comes in threes")
    fw = first_words(raw)
    for o, ofw in others.items():
        if o != path and fw and fw == ofw:
            fixes.append(f"opening words match {os.path.basename(o)}: write a different first line")
    heads = re.findall(r"^##\s+(.+)$", body(raw), re.M)
    stock = [h for h in heads if h.strip().lower() in ("quick picks", "the bottom line", "final thoughts", "conclusion", "verdict")]
    if stock:
        warns.append(f"stock section names {stock}: name sections after the reader's question")
    return fixes, warns


def main(argv):
    allmode = "--all" in argv
    files = sorted(glob.glob("src/guides/*.md")) if allmode else [a for a in argv if a.endswith(".md")]
    others = {f: first_words(open(f, encoding="utf-8").read()) for f in glob.glob("src/guides/*.md")}
    bad = 0
    for f in files:
        fixes, warns = check(f, others)
        if fixes or warns:
            print(f"== {f}")
            for x in fixes:
                print("  FIX  " + x)
            for x in warns:
                print("  WARN " + x)
        if fixes:
            bad += 1
    if not bad:
        print("style_check: no FIX items")
    return 1 if (bad and not allmode) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
