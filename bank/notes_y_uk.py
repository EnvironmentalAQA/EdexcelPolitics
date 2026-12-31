"""In-depth notes: UK politics and UK government, with essay plans written the way the mark scheme rewards."""
from gen.model import Note


def D(topic, sections, plan=None, keys=(), mistakes=()):
    secs = list(sections)
    if plan:
        secs.append(("Essay plan: " + plan[0], plan[1]))
    return Note(topic, secs, keys=list(keys), mistakes=list(mistakes))


NOTES = [
    D("democracy", [
        ("In depth: direct and representative democracy compared", [
            "<b>Direct democracy</b>: citizens make decisions themselves (referendums, recall petitions, e-petitions that trigger debate at 100,000 signatures). Strengths: legitimacy, political education, settles divisive questions (1997 devolution referendums). Weaknesses: tyranny of the majority, complex issues simplified (2016 EU referendum), low turnout weakens legitimacy (2011 AV referendum 42%), undermines parliamentary sovereignty in practice.",
            "<b>Representative democracy</b>: elected representatives decide on behalf of citizens and are held to account at elections. Strengths: expertise, deliberation, protects minorities, accountability. Weaknesses: unrepresentative social make-up, low turnout (2024 general election about 60%), unelected Lords, FPTP distorts outcomes.",
            "<b>Participation crisis debate</b>: evidence for – falling turnout since 1992 (78%), falling party membership compared with the 1950s, low trust in politicians. Evidence against – high turnout in referendums (2014 Scotland 85%, 2016 EU 72%), growth of pressure groups and online activism, surges in party membership (Labour under Corbyn, the Greens and Reform UK more recently).",
        ]),
        ("In depth: pressure groups, rights and franchise", [
            "Insider groups (BMA, NFU) have access to ministers; outsider groups (Extinction Rebellion, Just Stop Oil) use direct action. Factors in success: resources, size, public support, insider status, the government's majority and ideology. Examples: Marcus Rashford's free school meals campaign (2020) succeeded through media and public opinion; Snowdrop campaign (1996) led to a handgun ban.",
            "Pluralism (power spread among many groups) versus elitism (groups with money and access dominate – business lobbying, think tanks such as the IEA influencing the 2022 mini-budget).",
            "Rights: Human Rights Act 1998 incorporates the ECHR; courts issue declarations of incompatibility but cannot strike down statute. Tension between individual and collective rights (Public Order Act 2023 restricting protest; Investigatory Powers Act 2016).",
            "Franchise: Representation of the People Acts extended the vote (1918, 1928, 1969 to 18). Votes at 16 already in Scottish and Welsh devolved elections; the Labour government has committed to votes at 16 for general elections.",
        ]),
    ], ("Evaluate the view that the UK is suffering from a participation crisis (30)", [
        "Introduction: define participation (voting, membership, activism); set out the line of argument – there is a crisis in traditional participation but not in participation overall.",
        "Paragraph 1: turnout – fell sharply from 1992 to 2001 (59%) and was about 60% in 2024; balance this with very high referendum turnout. Judgement: voters engage when the issue matters.",
        "Paragraph 2: party membership – far below the 1950s, but surges in recent years show parties can still mobilise.",
        "Paragraph 3: pressure groups and digital participation – e-petitions, online campaigns and protest have grown, showing participation has changed form rather than collapsed.",
        "Conclusion: reach a clear judgement linked to the evidence; e.g. the UK has a crisis of trust and traditional participation, but not a general participation crisis.",
        "Mark-scheme tip: AO3 rewards a sustained judgement throughout; each paragraph should argue, counter-argue and reach a mini-judgement.",
    ]), [("Pluralism", "power is dispersed among competing groups"), ("Legitimacy", "the rightful exercise of power, often based on consent")],
       ["Describing pressure group methods without evaluating why some succeed and others fail."]),
    D("parties", [
        ("In depth: party ideas and the party system", [
            "<b>Labour</b>: origins in the trade unions and socialism (Clause IV, 1918). Old Labour – nationalisation, Keynesian economics, welfare state (Attlee). New Labour (Blair) – Third Way, accepted market economy, minimum wage, devolution, HRA. Corbyn – return to more socialist ideas (public ownership of rail and utilities). Starmer – moved to the centre, emphasis on fiscal responsibility, economic growth, Great British Energy.",
            "<b>Conservatives</b>: one-nation tradition (Disraeli, Macmillan, Cameron's compassionate conservatism), New Right/Thatcherism (privatisation, free markets, reduced union power, strong state on law and order), later divisions over Europe and Brexit; under Johnson 'levelling up'; post-2024 opposition and competition from Reform UK on the right.",
            "<b>Liberal Democrats</b>: classical and modern liberal roots; constitutional reform (PR, Lords reform), civil liberties, pro-European; coalition 2010–15 damaged them (tuition fees), recovered to 72 seats in 2024 through targeted campaigning.",
            "Minor parties: SNP (independence, dominant in Scotland 2015–2023, heavy losses in 2024), Greens (four MPs in 2024), Reform UK (about 14% of the vote in 2024 but only five seats – a striking FPTP distortion), Plaid Cymru, the DUP and Sinn Féin in Northern Ireland.",
        ]),
        ("In depth: funding and the debate on the party system", [
            "Funding: membership fees, donations (largest from individuals and businesses), trade union affiliation to Labour, short money for opposition parties in Parliament. Political Parties, Elections and Referendums Act 2000 set limits on campaign spending and requires disclosure of donations above a threshold. Debate on state funding: would reduce reliance on wealthy donors but cost taxpayers and entrench existing parties.",
            "Is the UK a two-party system? For: only Labour and the Conservatives have led governments since 1945; FPTP rewards concentrated support. Against: in 2024 the two main parties won under 60% of the vote combined; multi-party politics in devolved bodies; strong regional parties; dominant-party periods (Labour 1997–2010).",
        ]),
    ], ("Evaluate the extent to which the UK still has a two-party system (30)", [
        "Introduction: define a two-party system (two parties dominate votes, seats and government) and set out a judgement.",
        "Seats and government: Labour and the Conservatives still win the vast majority of seats and are the only parties of government – supports a two-party system.",
        "Votes: their combined vote share has fallen sharply; Reform, the Lib Dems and the Greens took a large share in 2024 – evidence of multi-party voting.",
        "Devolved and regional politics: SNP in Scotland, NI parties – multi-party systems at other levels.",
        "Conclusion: the UK has a two-party system in Westminster seats and government because of FPTP, but a multi-party system in votes; judge which matters more.",
    ]), [("Third Way", "New Labour's blend of market economics and social justice"), ("Short money", "state funding given to opposition parties in the Commons")],
       ["Writing about party history without linking it to current policy and evidence from recent elections."]),
    D("electoral-systems", [
        ("In depth: how each system works and its effects", [
            "<b>First past the post</b> (Westminster, English local elections): single-member constituencies, plurality wins. Effects: strong single-party government usually, strong constituency link, but disproportionate results, safe seats, wasted votes, tactical voting, and minority-vote majorities (Labour won about 63% of seats on about 34% of the vote in 2024).",
            "<b>Additional member system</b> (Scottish Parliament, Senedd until 2026, London Assembly): voters have two votes – constituency (FPTP) and regional list (d'Hondt top-up). More proportional, keeps a constituency link, but creates two types of member and often coalitions or minority government.",
            "<b>Single transferable vote</b> (Northern Ireland Assembly, Scottish local elections): multi-member constituencies, preferential voting, Droop quota. Highly proportional, voter choice between candidates of the same party, suits power-sharing; but large constituencies and complex counting.",
            "<b>Supplementary vote</b> (for mayors until the Elections Act 2022 replaced it with FPTP; restored for mayors by the English Devolution and Community Empowerment Act 2026): first and second preferences, top two go to a run-off.",
            "Referendums: used for constitutional questions (1975 EEC, 1997 devolution, 2011 AV, 2014 Scotland, 2016 EU). Not usually legally binding (the 2011 AV vote was an exception), but hard for governments to ignore.",
        ]),
        ("In depth: comparing systems and the reform debate", [
            "Disproportionality measures: the gap between vote share and seat share; FPTP routinely produces the largest gaps.",
            "Case for reform: fairness, more voter choice, ends wasted votes and safe seats, reflects multi-party voting. Case against: weak coalition government, loss of constituency link, 2011 AV referendum rejected reform 68–32, extremist parties could win seats.",
            "Devolved experience: AMS in Scotland has produced stable minority and coalition governments, undermining the claim that PR always leads to instability.",
        ]),
    ], ("Evaluate the view that FPTP should be replaced for general elections (30)", [
        "Introduction: define FPTP and set the judgement – e.g. its flaws outweigh its strengths in a multi-party era.",
        "Representation: FPTP distorts outcomes (2024 vote–seat gap); AMS and STV are more proportional.",
        "Government: FPTP gives strong, accountable single-party government; but 2010 and 2017 hung parliaments show it does not always do so.",
        "Voter choice and wasted votes: safe seats and tactical voting reduce real choice under FPTP.",
        "Conclusion: weigh representation against stable government; reach a consistent judgement.",
    ]), [("Droop quota", "(votes ÷ (seats + 1)) + 1, the votes needed to win a seat under STV"), ("Safe seat", "constituency where one party is very likely to win")],
       ["Explaining how systems work without analysing their effects with recent election data."]),
    D("voting-media", [
        ("In depth: factors affecting voting", [
            "<b>Class</b>: once dominant (Butler and Stokes, 1960s); class dealignment since the 1970s; in 2019 the Conservatives won more working-class (C2DE) voters than Labour.",
            "<b>Age</b>: the strongest demographic predictor in recent elections – younger voters back Labour and the Greens, older voters the Conservatives and Reform.",
            "<b>Education</b>: graduates more likely to vote Labour, Lib Dem or Green; Brexit linked education to identity.",
            "<b>Ethnicity, region and gender</b>: ethnic minorities historically more Labour; North–South and urban–rural divides; small gender gaps, larger among young voters.",
            "<b>Rational choice and valence</b>: voters judge parties on competence and leaders (Blair 1997, Starmer 2024 benefited from Conservative unpopularity after the mini-budget and partygate).",
            "Partisan dealignment means more volatile voters; issue voting has grown (Brexit in 2017 and 2019).",
        ]),
        ("In depth: elections to know and the media", [
            "1979: Thatcher wins after the Winter of Discontent; valence of competence. 1997: Labour landslide (179 majority), New Labour image and Conservative sleaze. 2017: hung parliament; age divide; Corbyn's surge with young voters. 2019: Conservatives win 'Red Wall' seats on 'Get Brexit Done'. 2024: Labour wins about 411 seats on about 34% of the vote; Conservatives fall to 121; Reform and Lib Dems gain.",
            "Media: the press is partisan (The Sun backed winners in several elections); TV must be impartial (Ofcom); leader debates since 2010; social media and targeted advertising; opinion polls may create bandwagon or boomerang effects.",
            "Media impact debate: reinforcement theory says media mostly reinforce existing views; agenda setting says media decide what voters think about.",
        ]),
    ], ("Evaluate the view that social class is no longer important in explaining voting behaviour (30)", [
        "Introduction: define class voting and dealignment; give a line of argument.",
        "For: class dealignment; Conservatives winning working-class voters in 2019; age and education now better predictors.",
        "Against: class still shapes values and interests; economic issues and the cost-of-living crisis remain decisive; Labour regained working-class seats in 2024.",
        "Other factors: valence, leadership and issue voting explain short-term change.",
        "Conclusion: class is less important than age and education, but still contributes indirectly.",
    ]), [("Partisan dealignment", "decline in voters' long-term attachment to a party"), ("Valence", "judgement of a party's competence")],
       ["Using elections only as narratives; use them as evidence for a specific factor."]),
    D("constitution", [
        ("In depth: principles of the UK constitution", [
            "Uncodified (no single document), unentrenched (changed by ordinary statute), unitary (sovereignty at Westminster despite devolution).",
            "Twin pillars (Dicey): parliamentary sovereignty and the rule of law.",
            "Key changes since 1997: devolution, HRA 1998, House of Lords Act 1999 (most hereditary peers removed), Freedom of Information Act 2000, Constitutional Reform Act 2005 (Supreme Court created 2009), Fixed-term Parliaments Act 2011 (repealed 2022), Brexit (sovereignty returned from the EU).",
            "Evaluation of the reforms: devolution has been entrenched in practice and is effectively irreversible; HRA strengthened rights but courts cannot strike down legislation; Lords reform remains incomplete.",
        ]),
    ], ("Evaluate the view that the UK constitution should be codified (30)", [
        "For: clarity, entrenched rights, limits on executive dominance (prorogation 2019).",
        "Against: flexibility (rapid response to crises such as Covid), parliamentary sovereignty, politicisation of judges.",
        "Practical issues: agreeing content, the UK's evolutionary tradition.",
        "Conclusion: argue whether the benefits of entrenchment outweigh the loss of flexibility.",
    ]), [("Entrenchment", "special procedure needed to change a law"), ("Sewel convention", "Westminster does not normally legislate on devolved matters without consent")],
       ["Saying the UK has no constitution – it has an uncodified one."]),
    D("parliament", [
        ("In depth: functions and how well they are performed", [
            "Legislation: bills pass through first reading, second reading, committee stage (public bill committee), report, third reading, then the Lords and royal assent. Government dominates the agenda; few amendments succeed against a large majority.",
            "Scrutiny: PMQs (often theatre), ministerial questions, select committees (more effective since the Wright reforms 2010 – elected chairs and members), urgent questions, opposition days.",
            "Representation: MPs balance constituency, party and conscience; the House is more diverse than ever but not a microcosm of society.",
            "The House of Lords: life peers, bishops (the last hereditary peers were removed in 2026); expertise and independence (crossbenchers), revising chamber; Salisbury convention means it does not block manifesto bills.",
            "Large majorities weaken Parliament (Blair 1997, Johnson 2019, Starmer 2024); hung parliaments strengthen it (May 2017–19, repeatedly defeated over Brexit).",
        ]),
    ], ("Evaluate the view that Parliament is effective in scrutinising the executive (30)", [
        "Select committees: cross-party, evidence-based, influential reports; but cannot force policy change.",
        "Lords: frequent government defeats; but Parliament Acts limit its power.",
        "Opposition and PMQs: high profile but often adversarial theatre.",
        "Executive dominance: whips, the payroll vote, large majorities.",
        "Conclusion: Parliament's effectiveness varies with the size of the government's majority.",
    ]), [("Payroll vote", "ministers and PPSs bound by collective responsibility"), ("Wright reforms", "2010 changes making select committees more independent")],
       ["Describing parliamentary functions without judging effectiveness with examples."]),
    D("pm-executive", [
        ("In depth: power of the PM and cabinet", [
            "PM's powers: patronage (appoints and dismisses ministers), sets the government's agenda, chairs cabinet, leader of the largest party, prerogative powers exercised through ministers (military action, treaties), media presence.",
            "Limits: size of the majority, party unity, cabinet heavyweights, events, the media, public opinion, the Lords, the courts.",
            "Case studies: Thatcher (dominant until removed by her party in 1990), Blair (huge majorities, sofa government, Iraq weakened him), Cameron (coalition constraints, resigned after the referendum), May (lost her majority, cabinet resignations over Brexit), Johnson (won 2019 landslide, forced out after ministerial resignations in 2022), Truss (49 days – undone by the markets after the mini-budget), Sunak, Starmer (landslide in 2024, but forced to resign in 2026 after rebellions over welfare cuts and heavy election losses; replaced by Andy Burnham).",
            "Presidentialism debate: spatial leadership, personalisation of elections, centralised Number 10 machinery; counter-argument – the PM depends on party support and can be removed far more easily than a US president.",
        ]),
        ("In depth: ministerial responsibility", [
            "Collective responsibility: ministers publicly support all government decisions or resign (Robin Cook 2003 over Iraq); suspended for the 2016 referendum.",
            "Individual responsibility: ministers answer for their department and their personal conduct; resignations now usually for personal misconduct rather than departmental failure (Matt Hancock 2021).",
        ]),
    ], ("Evaluate the view that the PM is now effectively a president (30)", [
        "For: personalised elections and media focus, spatial leadership, use of special advisers and a centralised Number 10.",
        "Against: the PM depends on parliamentary majority and party – Thatcher, May, Johnson, Truss and Starmer were forced out by their own parties.",
        "Cabinet still matters in crises and coalition (2010–15).",
        "Conclusion: PM power is contingent, not presidential.",
    ]), [("Prerogative powers", "powers once held by the monarch, now exercised by ministers"), ("Spatial leadership", "the PM distancing themselves from their party and government")],
       ["Listing PMs without linking them to a specific factor that strengthens or limits power."]),
    D("relations", [
        ("In depth: the Supreme Court and the branches", [
            "Supreme Court: created by the Constitutional Reform Act 2005 (opened 2009); independence through security of tenure, salaries paid from the Consolidated Fund, the Judicial Appointments Commission, sub judice rule. Judicial neutrality: judges are expected to be impartial and avoid party politics.",
            "Key cases: Miller (2017), Miller/Cherry (2019), the Rwanda case (2023, removals to Rwanda unlawful because it was not a safe country), Shamima Begum (2021), For Women Scotland (2025, the definition of sex in the Equality Act).",
            "Parliament and executive: the balance depends on the majority; the executive normally dominates the legislature (elective dictatorship – Hailsham).",
            "UK and the EU: EU membership meant EU law took precedence (Factortame 1990); Brexit restored legal sovereignty but practical sovereignty is limited by trade and treaty commitments.",
            "Location of sovereignty: legal sovereignty with Parliament; political sovereignty with the electorate; increasingly shared with devolved bodies and the people via referendums.",
        ]),
    ], ("Evaluate the extent to which the Supreme Court has become too powerful (30)", [
        "Protects rights and the rule of law – Miller cases checked the executive.",
        "Limits: cannot strike down Acts of Parliament; Parliament can overturn rulings with new law (Safety of Rwanda Act 2024).",
        "Concerns about judicial activism and politicisation.",
        "Conclusion: the court is more assertive, but not too powerful because parliamentary sovereignty remains.",
    ]), [("Judicial review", "courts check whether public bodies have acted lawfully"), ("Elective dictatorship", "executive dominance of a sovereign Parliament")],
       ["Claiming the UK Supreme Court can strike down Acts of Parliament."]),
]
