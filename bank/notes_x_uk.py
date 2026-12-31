"""Fuller revision notes for UK politics and UK government (Components 1 and 2), aimed at exam answers.

build.py merges these after the notes in notes_politics.py.  'How to word it for the marks' follows the
9PL0 mark schemes: AO1 knowledge with precise, recent examples; AO2 analysis that links points to
the question; AO3 evaluation that weighs arguments and keeps a clear judgement running through the essay.
"""
from gen.model import Note

W = "How to word it for the marks"
E = "Essay plan"

NOTES = [
    Note("democracy", [
        ("Key content", [
            "<b>Direct democracy</b>: citizens make decisions themselves (referendums, e-petitions, recall). <b>Representative democracy</b>: citizens elect representatives who decide on their behalf, accountable at elections. The UK is a <b>liberal, representative, parliamentary</b> democracy with some direct elements.",
            "Features of a healthy democracy: free and fair elections, widespread participation, protection of rights, a free media, an independent judiciary, accountability, a pluralist range of groups.",
            "The <b>participation crisis</b> debate: turnout fell to 59.4% in 2001, recovered to 68.8% (2017) and fell to about 60% in 2024; party membership is low compared with the 1950s; but e-petitions, protest, pressure group membership and online campaigning have grown.",
            "Franchise: Great Reform Act 1832; Representation of the People Acts 1918 (women over 30 with property) and 1928 (equal franchise); voting age 18 in 1969; votes at 16 in Scottish referendum 2014 and Scottish/Welsh elections; the Labour government's plan to extend this UK-wide.",
            "Pressure groups: <b>insider</b> (BMA, NFU) and <b>outsider</b> (Extinction Rebellion, Just Stop Oil); <b>sectional/interest</b> and <b>cause/promotional</b>. Methods: lobbying, media campaigns, direct action, legal challenges (Miller cases).",
            "Factors in success: insider status, membership size, finance, public support, compatibility with government, effective leadership.",
            "Other influences: <b>think tanks</b> (Institute for Economic Affairs, Policy Exchange, IPPR – produce research and policy ideas), <b>lobbyists</b> (professional firms paid to influence decision-makers on behalf of clients), corporations, the media.",
            "Rights: common law, Human Rights Act 1998, Equality Act 2010; tension between individual and collective rights (e.g. protest rights under the Public Order Act 2023).",
        ]),
        (W, [
            "Name the type of democracy and then <b>analyse</b> its effect: 'referendums such as Brexit (72% turnout) give legitimacy on a single issue, but they can reduce complex questions to binary choices and undermine parliamentary sovereignty in practice'.",
            "Referendums are not legally binding unless Parliament makes them so (the 2011 AV referendum was binding).",
            "If the question mentions think tanks and lobbyists, deal with each specifically – answers about pressure groups only were capped at level 3.",
            "Use recent examples (within the last 5–10 years) and give figures.",
        ]),
        (E + ": Evaluate the view that the UK suffers from a participation crisis (30)", [
            "Line of argument in the introduction: e.g. participation has changed rather than collapsed.",
            "Turnout and party membership falling vs growth in e-petitions and single-issue activism.",
            "Youth participation: low turnout but high online and protest activity (climate strikes).",
            "Regional variation: 85% turnout in the Scottish independence referendum.",
            "Mini-judgement after each comparison; conclusion that follows the line of argument.",
        ]),
    ], keys=[("Legitimacy", "The rightful use of power, accepted by the people."), ("Pluralism", "Power dispersed among many competing groups."),
             ("Think tank", "Organisation that researches and develops policy ideas."), ("Lobbyist", "Professional paid to influence decision-makers for a client.")],
       mistakes=["Treating lobbyists as just 'lobbying' by pressure groups.", "Saying referendums can never be binding.",
                 "Leaving all evaluation to the conclusion instead of weighing arguments throughout."]),

    Note("parties", [
        ("Key content", [
            "Functions: represent, aggregate interests, recruit and train leaders, formulate policy, provide government and opposition, encourage participation.",
            "Funding: membership fees, donations (large donors, trade unions for Labour), state funding (<b>Short money</b> for opposition parties in the Commons, Cranborne money in the Lords). Political Parties, Elections and Referendums Act 2000 regulates donations.",
            "<b>Conservatives</b>: origins in Toryism; one-nation (Disraeli, Cameron's 'compassionate conservatism'), Thatcherism/New Right (free markets, privatisation), recent divisions over Europe, immigration, net zero.",
            "<b>Labour</b>: founded 1900 by trade unions and socialist societies; Old Labour (Clause IV, nationalisation), New Labour (Third Way, Blair), Corbyn's left turn, Starmer's move to the centre; Andy Burnham leader and PM since July 2026.",
            "<b>Liberal Democrats</b>: classical and modern liberalism; constitutional reform, PR, civil liberties; coalition 2010–15.",
            "Minor parties: SNP, Reform UK, Greens, Plaid Cymru, DUP; their impact on the system (2024: Reform 14% of the vote but 5 seats).",
            "Party systems: two-party, dominant-party, multi-party; arguments that the UK is now multi-party in votes but two-party in seats.",
        ]),
        (W, [
            "Discuss factions and their effect: 'divisions over Brexit led to factionalism (ERG vs One Nation group) and two changes of leader'.",
            "Describe ideas, not just policies: link current positions to party traditions.",
            "Use 'some regard Reform UK as populist' rather than labelling parties extremist.",
        ]),
    ], keys=[("Short money", "State funding for opposition parties in the Commons."), ("Factionalism", "Division within a party into rival groups.")],
       mistakes=["Getting sidetracked by current policy details.", "Labelling parties as extremist without qualification."]),

    Note("electoral-systems", [
        ("Key content", [
            "<b>FPTP</b> (Westminster): single-member constituencies, plurality wins. Strong single-party government, MP–constituency link, simple; but disproportional, safe seats, wasted votes, tactical voting (2024: Labour 34% of the vote, 63% of seats).",
            "<b>AMS</b> (Scottish Parliament, Senedd until 2026): constituency seats by FPTP plus regional list seats using d'Hondt to correct disproportionality; more proportional, coalitions common.",
            "<b>STV</b> (Northern Ireland Assembly, Scottish local): multi-member constituencies, ranked preferences, quota (Droop); proportional, voter choice between candidates of the same party.",
            "<b>Supplementary vote</b> (for mayors and PCCs until replaced by FPTP in 2023; a 2026 Act restores it for mayors): first and second preferences.",
            "Impact on government, parties and voters; the 2011 AV referendum rejected change (67.9% No).",
        ]),
        (W, [
            "Don't call AV or SV proportional – they are majoritarian.",
            "Compare systems directly on criteria: proportionality, strong government, voter choice, representation.",
            "Use data: Lib Dems 2015 – 7.9% of votes, 1.2% of seats; Greens 2024 – 6.8% of votes, 4 seats.",
        ]),
    ], keys=[("Proportionality", "Seat share matching vote share."), ("Wasted vote", "A vote that does not contribute to electing a representative.")],
       mistakes=["Calling AV or SV proportional systems.", "Describing systems without evaluating them."]),

    Note("voting-media", [
        ("Key content", [
            "Case studies: <b>1979</b> (Thatcher: Winter of Discontent, class dealignment begins), <b>1997</b> (Blair landslide: Black Wednesday, sleaze, New Labour, The Sun switched), and a recent election (2019: Brexit, 'red wall'; 2024: Labour landslide on 34%, Reform surge, record low two-party share).",
            "Social factors: class (dealignment), age (strongest predictor since 2017), education, ethnicity, region.",
            "Other factors: valence (competence, leadership), issue voting, rational choice, partisan dealignment, campaigns, tactical voting.",
            "Media: newspapers (partisan), broadcasters (impartial by law), social media (targeting, echo chambers); opinion polls (bandwagon and boomerang effects, 2015 and 1992 polling errors).",
        ]),
        (W, [
            "Weigh long-term factors (class, age) against short-term ones (leadership, campaigns) with data from specific elections.",
            "For media influence, distinguish reinforcing existing views from changing them.",
        ]),
    ], keys=[("Partisan dealignment", "Fewer voters identifying strongly with one party."), ("Valence", "Voters judging parties on competence and leadership.")],
       mistakes=["Using elections not on the specification without linking them.", "Assuming the media determines votes rather than reinforcing them."]),

    Note("constitution", [
        ("Key content", [
            "The UK constitution is <b>uncodified</b>, <b>unentrenched</b> and <b>unitary</b>. Sources: statute law, common law, conventions, authoritative works (Dicey, Bagehot, Erskine May), treaties.",
            "Principles: parliamentary sovereignty, rule of law, unitary state, parliamentary government, constitutional monarchy.",
            "Changes since 1997: devolution (1998 Acts), Human Rights Act 1998, House of Lords Act 1999, Constitutional Reform Act 2005 (Supreme Court 2009), Fixed-term Parliaments Act 2011 (repealed 2022), Brexit (2020).",
            "Debates: should it be codified? Is devolution creating a quasi-federal state? Should the Lords be elected?",
        ]),
        (W, [
            "Focus on the consequences asked about, rather than describing devolution or Brexit generally.",
            "Use 'unentrenched' and 'uncodified' accurately, and link to flexibility and parliamentary sovereignty.",
        ]),
    ], keys=[("Uncodified", "Not written in a single document."), ("Parliamentary sovereignty", "Parliament can make or unmake any law.")],
       mistakes=["Writing that the UK has no written constitution.", "Describing changes without assessing their significance."]),

    Note("parliament", [
        ("Key content", [
            "House of Commons: elected, legislative supremacy (Parliament Acts 1911, 1949), confidence, financial privilege; scrutiny through PMQs, select committees (Wright reforms 2010), opposition days.",
            "House of Lords: appointed (life peers), bishops (the last hereditary peers left in 2026); revising chamber, expertise, Salisbury convention.",
            "Legislative process: first reading, second reading, committee stage, report stage, third reading, ping-pong, royal assent; Private Members' Bills.",
            "Backbench influence: rebellions (Rwanda bill), committees, the Backbench Business Committee.",
        ]),
        (W, [
            "Compare the Commons and Lords' powers directly, with examples of defeats and amendments.",
            "Assess effectiveness of scrutiny with named committees and outcomes.",
        ]),
    ], keys=[("Salisbury convention", "The Lords do not block manifesto bills."), ("Select committee", "Committee that scrutinises a government department.")],
       mistakes=["Using pre-prepared paragraphs not linked to the question."]),

    Note("pm-executive", [
        ("Key content", [
            "Executive: PM, cabinet, ministers, civil service. Powers: royal prerogative, patronage, legislation, setting the agenda.",
            "Collective ministerial responsibility (resignation: Cook 2003; suspended for the 1975 and 2016 referendums) and individual ministerial responsibility (resignations: Rudd 2018).",
            "PM power depends on parliamentary majority, party unity, public popularity, events; prime ministerial vs cabinet government; presidentialisation.",
            "Examples: Thatcher, Blair, May, Johnson, Truss, Sunak, Starmer, Burnham (from July 2026).",
        ]),
        (W, [
            "Weigh factors such as majority and party unity with specific examples.",
            "Use 'presidential' carefully, distinguishing style from constitutional power.",
        ]),
    ], keys=[("Collective ministerial responsibility", "Ministers publicly support all government decisions."), ("Royal prerogative", "Powers exercised by ministers in the monarch's name.")],
       mistakes=["Listing powers without evaluating their limits."]),

    Note("relations", [
        ("Key content", [
            "Supreme Court: independent (Constitutional Reform Act 2005), judicial review, Miller cases (2017, 2019). Limits: cannot strike down Acts of Parliament.",
            "Parliament and executive: elective dictatorship (Hailsham) vs scrutiny.",
            "EU and the UK: sovereignty pooled until Brexit.",
            "Location of sovereignty: legal (Parliament) vs political (people).",
        ]),
        (W, [
            "Use examples where each branch checked another.",
            "Distinguish legal sovereignty from political sovereignty.",
        ]),
    ], keys=[("Judicial review", "Courts check whether government acted lawfully."), ("Elective dictatorship", "Government with a large majority dominates Parliament.")],
       mistakes=["Claiming the Supreme Court can overturn statutes."]),
]
