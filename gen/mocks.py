"""Assemble mock papers to the 9PL0 structure (84 marks, 2 hours).  Every question offers a choice, as Pearson's do:
  Paper 1: Q1 source question 30 (EITHER (a) OR (b)) · Q2 essay 30 (a)/(b) on UK Politics · Q3 essay 24 (a)/(b) on a core idea
  Paper 2: Q1 source 30 (a)/(b) · Q2 essay 30 (a)/(b) on UK Government · Q3–Q7 one per optional idea, 24 (a)/(b) - answer ONE idea
  Paper 3 (3A USA, 3B Global): Q1 examine 12 (a)/(b) · Q2 analyse 12 · Q3 three 30-mark essays (a)(b)(c) - answer TWO
Bank parts carry their kind: "source30", "essay30", "essay24", "examine12", "analyse12".  Least-used first; reproducible."""
import random
from collections import Counter
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS, IDEOLOGIES, OPTIONS, OPTION_NAME
from gen.model import Q

CODES = ["3A", "3B"]


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    return sec(q) in PAPERS[paper]["sections"]


def take(pool, k, rng, used, distinct=True):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda q: used[q.id] + rng.random() * 0.6)
    out, seen = [], set()
    for q in cands:
        if distinct and q.topic in seen and len({c.topic for c in cands}) >= k:
            continue
        out.append(q)
        seen.add(q.topic)
        if len(out) == k:
            break
    return out if len(out) == k else None


def combine(qid, parts, title):
    main = Counter(q.topic for q in parts).most_common(1)[0][0]
    return Q(qid, main, [replace(q.parts[0]) for q in parts], also=sorted({q.topic for q in parts} - {main}), title=title)


def assemble(paper, n, questions, used, option=None, seed=0):
    rng = random.Random(1000 * paper + n + seed + (CODES.index(option) * 100 if option else 0))
    pool = [q for q in questions if eligible(q, paper)]
    plan = []          # (section heading or None, qid, kind, k, section filter, title)
    if paper in (1, 2):
        s1, s2 = (1, 2) if paper == 1 else (3, 4)
        name = "UK Politics" if paper == 1 else "UK Government"
        plan = [(f"SECTION A · {name} – answer ONE part of Question 1 and ONE part of Question 2", "Q1", "source30", 2, (s1,), "Source question"),
                (None, "Q2", "essay30", 2, (s1,), "Essay")]
        if paper == 1:
            plan.append(("SECTION B · Core Political Ideas – answer EITHER (a) OR (b)", "Q3", "essay24", 2, (s2,), "Core political ideas"))
        else:
            for i, ideo in enumerate(IDEOLOGIES):
                plan.append(("SECTION B · Optional Political Ideas – answer the questions on ONE political idea, EITHER (a) OR (b)" if i == 0 else None,
                             f"Q{3 + i}", "essay24:" + ideo, 2, (s2,), ideo.capitalize()))
    else:
        s = OPTIONS[option]
        plan = [("SECTION A – answer EITHER (a) OR (b)", "Q1", "examine12", 2, (s,), "Examine"),
                ("SECTION B – answer Question 2", "Q2", "analyse12", 1, (s,), "Analyse"),
                ("SECTION C – answer TWO of (a), (b) and (c)", "Q3", "essay30", 3, (s,), "Essays")]
    qs, sections, ok = [], [], True
    for head, qid, kind, k, secs, title in plan:
        if head:
            sections.append((head, len(qs)))
        if kind.startswith("essay24:"):
            ideo = kind.split(":")[1]
            cands = [q for q in pool if q.topic == ideo and q.kind == "essay24"]
            parts = take(cands, k, rng, used, distinct=False)
        else:
            cands = [q for q in pool if q.kind == kind and sec(q) in secs]
            parts = take(cands, k, rng, used)
        if not parts:
            ok = False
            continue
        for q in parts:
            used[q.id] += 1
        qs.append(combine(f"P{paper}{option or ''}-{n:02d}-{qid}", parts, title))
    printed = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    mid = f"P{paper}-{n:02d}" if paper != 3 else f"P{option}-{n:02d}"
    return {"id": mid, "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": 84 if ok else 0, "printed": printed,
            "sections": sections, "option": option, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
