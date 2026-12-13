"""A* deep dives for Edexcel A-level Politics (9PL0): electoral data, checks and balances, ideology and an annotated 30-mark essay."""
from _svg import *

PARTIES = [("Labour", 33.7, 411, "red"), ("Conservative", 23.7, 121, "blue"), ("Reform UK", 14.3, 5, "teal"),
           ("Lib Dem", 12.2, 72, "orange"), ("Green", 6.7, 4, "green"), ("SNP", 2.5, 9, "gold")]


def _bars(i, name, votes, seats, col):
    y = 60 + i * 52
    seat_pct = seats / 650 * 100
    return g(text(150, y + 10, name, 13, "end", weight="700"),
             f'<rect x="160" y="{y - 6}" width="{votes * 8}" height="16" fill="{C[col]}" fill-opacity=".45"/>',
             text(166 + votes * 8, y + 2, f"{votes}% of votes", 11, "start", cls="mu"),
             g(f'<rect x="160" y="{y + 12}" width="{seat_pct * 8}" height="16" fill="{C[col]}"/>',
               text(166 + seat_pct * 8, y + 20, f"{seat_pct:.1f}% of seats ({seats})", 11, "start", weight="700"), s=2))


FPTP = svg(820, 400,
    text(410, 24, "UK general election 2024 (Great Britain parties shown)", 15, weight="700"),
    *[_bars(i, *p) for i, p in enumerate(PARTIES)],
    g(text(600, 360, "Labour: 34% of votes → 63% of seats", 13, weight="700", fill=C["red"]),
      text(600, 380, "Reform: 14% of votes → under 1% of seats", 13, weight="700", fill=C["teal"]), s=3),
)
FPTP_CAPS = [
    "Vote shares in the 2024 general election: Labour won about a third of the votes, and Reform UK came third on votes.",
    "Seat shares under first-past-the-post. Seats are won by the largest plurality in each of 650 constituencies, so <b>votes are not converted proportionally</b>.",
    "Labour won a landslide (411 seats) on the lowest winning vote share since 1945, while Reform's 4 million votes were spread thinly and won only 5 seats. The Lib Dems' <b>concentrated</b> vote won 72 seats on less than Reform's share. Evidence for: strong single-party government. Evidence against: disproportionality, wasted votes, safe seats.",
]

CB = svg(820, 420,
    box(410, 60, 220, 56, "Congress|(legislature)", "blue", 15),
    box(150, 330, 220, 56, "President|(executive)", "red", 15),
    box(670, 330, 220, 56, "Supreme Court|(judiciary)", "purple", 15),
    line(320, 80, 245, 300, "blue", 2.5), text(205, 180, "override veto (2/3);|impeach; confirm|appointments (Senate);|power of the purse", 11, "end", fill=C["blue"], weight="700"),
    line(230, 300, 300, 90, "red", 2.5), text(330, 200, "veto bills;|recommend legislation", 11, "start", fill=C["red"], weight="700"),
    line(262, 330, 555, 330, "red", 2.5), text(410, 312, "nominates justices; pardons", 11, fill=C["red"], weight="700"),
    line(560, 350, 265, 350, "purple", 2.5), text(410, 372, "judicial review: rules executive actions unconstitutional", 11, fill=C["purple"], weight="700"),
    line(585, 300, 500, 88, "purple", 2.5), text(520, 240, "judicial review: strikes|down Acts of Congress", 11, "end", fill=C["purple"], weight="700"),
    line(520, 80, 600, 300, "blue", 2.5), text(575, 140, "impeach justices; propose|amendments; set court size", 11, "start", fill=C["blue"], weight="700"),
)

DEEP = [
    dict(topic="electoral-systems", title="FPTP in numbers: the 2024 general election",
         intro="Top answers use <b>precise, recent data</b> as evidence and link it to an argument about the system's purpose.",
         blocks=[
             ("anim", "Votes vs seats, 2024", FPTP, FPTP_CAPS),
             ("table", ["System", "Used for", "Proportionality", "Key strength", "Key weakness"], [
                 ["FPTP", "Westminster, English local", "Low", "Strong, stable single-party government; MP–constituency link", "Disproportional; wasted votes; safe seats"],
                 ["AMS", "Scottish Parliament, Senedd (to 2026)", "Fairly high", "Constituency link plus top-up proportionality", "Two classes of representative; coalitions"],
                 ["STV", "NI Assembly, Scottish local", "High", "Voter choice within parties; few wasted votes", "Complex; large multi-member constituencies"],
                 ["SV", "London Mayor (until 2024 change to FPTP)", "Majoritarian", "Winner has broader support", "Wasted second preferences"],
             ]),
             ("tip", "Make comparisons <b>evaluative</b>: “AMS in Scotland has produced minority and coalition government (e.g. SNP–Green 2021–24), which shows proportionality can come at the cost of decisive government, the very trade-off FPTP's defenders emphasise.”"),
             ("pitfalls", ["Out-of-date data (use 2024, not 2019, as the main example).", "Describing how a system works without evaluating its effects.", "Saying AMS is used for the Welsh Senedd from 2026 (Wales is moving to a closed list system)."]),
         ]),
    dict(topic="us-constitution", title="Checks and balances at a glance",
         intro="Use the diagram to recall <b>at least two checks in each direction</b>, then evaluate how effective they are in practice with recent examples.",
         blocks=[
             ("fig", CB, "The separation of powers in the US Constitution, with the main checks each branch holds."),
             ("flow", ["Amendment proposed: 2/3 of both Houses (or a convention called by 2/3 of states)", "Ratified by 3/4 of states (38 of 50)", "27 amendments since 1789; only 17 since the Bill of Rights"]),
             ("tip", "Evaluate effectiveness: checks are weaker under <b>unified government</b> and stronger under <b>divided government</b>. For example, executive orders and emergency declarations let presidents act without Congress, while courts and the Senate's confirmation power act as the main remaining constraints."),
             ("check", [("Why is the US Constitution described as codified, entrenched and judiciable?", "It is written in one document; it can only be changed by a special, difficult process; and the Supreme Court can rule actions unconstitutional (Marbury v Madison, 1803).")]),
         ]),
    dict(topic="us-supreme-court", title="An annotated 30-mark essay",
         intro="30-mark US questions are marked equally on <b>AO1 knowledge</b>, <b>AO2 analysis</b> and <b>AO3 evaluation</b>. Every paragraph needs an argument, counter-argument and judgement that build to the conclusion.",
         blocks=[
             ("essay", "Evaluate the view that the US Supreme Court has become too powerful. You must consider this view and the alternative to it in a balanced way. [30]", [
                 ("The Supreme Court's power comes from judicial review, established in Marbury v Madison (1803). Whether it is 'too' powerful depends on whether its rulings make policy that should belong to elected branches. This essay argues that the Court has become too powerful in practice, because recent rulings have reshaped policy on major issues, although it remains constrained in important ways.",
                  "<b>Introduction:</b> defines the key term, sets out the criterion for judgement and states a line of argument from the start."),
                 ("The Court has overturned long-standing precedent to decide contested policy. In Dobbs v Jackson (2022) it overturned Roe v Wade, returning abortion law to the states; in Loper Bright (2024) it ended Chevron deference, shifting power from federal agencies to judges; and in Trump v United States (2024) it gave presidents broad immunity for official acts. Unelected justices with life tenure have therefore made decisions with greater policy impact than most legislation.",
                  "<b>AO1 + AO2:</b> precise, recent cases used analytically: the point is about <b>policy-making power</b>, not just listing cases."),
                 ("However, supporters argue the Court is simply applying the Constitution (originalism) and in Dobbs actually returned power to elected state legislatures, which suggests restraint rather than overreach. This is a strong counter-argument, but it is weakened by the same Court's willingness to strike down state laws when they conflict with its view, as in New York State Rifle & Pistol Association v Bruen (2022).",
                  "<b>AO3:</b> the counter-argument is taken seriously and then judged, which is what moves an answer into the top level."),
                 ("The Court is also checked. It cannot enforce its own rulings, Congress can propose amendments or change the Court's size, and the Senate confirms nominees. Yet these checks are rarely used: amendments are almost impossible to pass in a polarised Congress, so in practice the Court's rulings are close to final.",
                  "<b>AO2/AO3:</b> analyses the formal checks, then evaluates their real effectiveness."),
                 ("Overall, while the Court's power is constitutionally limited and its rulings can be framed as restraint, its willingness to overturn precedent on major issues, combined with weak practical checks and life tenure, means it now exercises more policy influence than an unelected body should. The view is therefore largely convincing.",
                  "<b>Conclusion:</b> a clear, substantiated judgement that follows from the paragraph judgements."),
             ], "Level 5 (25–30): comprehensive knowledge; perceptive analysis; fully substantiated judgements throughout leading to a convincing conclusion."),
             ("pitfalls", ["A list of cases without an argument.", "Leaving the judgement until the conclusion.", "Using only old cases (Roe, Brown) when recent ones are available."]),
         ]),
    dict(topic="liberalism", title="Liberalism: thinkers and the 24-mark structure",
         intro="Ideology questions are marked on <b>accurate use of the named thinkers</b> and <b>comparative analysis</b> of agreement and disagreement.",
         blocks=[
             ("table", ["Thinker", "Key idea", "Use it on"], [
                 ["John Locke", "Social contract; government by consent; natural rights (life, liberty, property)", "The state; human nature"],
                 ["Mary Wollstonecraft", "Women are rational beings entitled to the same rights and education", "Society; the individual"],
                 ["J.S. Mill", "Harm principle; negative liberty; individuality", "The individual; the state"],
                 ["John Rawls", "Veil of ignorance; justice as fairness; difference principle", "The state (modern liberalism); equality"],
                 ["Betty Friedan", "Legal and social barriers prevent women's self-realisation", "Society; the state's role in equality"],
             ]),
             ("flow", ["Paragraph theme (e.g. the state)", "Where liberals agree (with a thinker)", "Where they disagree: classical vs modern (two thinkers)", "Judge the extent: deeper agreement or real division?"]),
             ("model", "To what extent do liberals agree about the role of the state? [24] (one paragraph shown)", 6, [
                 "All liberals agree the state must be limited and based on consent, as Locke argued that legitimate government protects natural rights and can be resisted if it does not.",
                 "Classical liberals see the state as a 'necessary evil': Mill's harm principle limits intervention to preventing harm to others (negative liberty).",
                 "Modern liberals favour an enabling state: Rawls argues that rational people behind a veil of ignorance would choose redistribution to benefit the least advantaged.",
                 "This is a real difference about the <b>extent</b> of the state, but both justify it by individual freedom.",
                 "So the disagreement is over means (how much intervention) rather than ends (protecting individuality).",
                 "Judgement: liberals agree more than they disagree about the purpose of the state.",
             ], "Each paragraph uses two or more thinkers accurately and ends with a judgement on the 'extent' of agreement."),
             ("pitfalls", ["Name-dropping thinkers without their ideas.", "Treating liberalism as one view.", "No judgement on 'to what extent'."]),
         ]),
]
