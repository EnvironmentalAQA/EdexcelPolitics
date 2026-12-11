"""Fuller revision notes for Component 3: US politics (3A) and global politics (3B), aimed at exam answers (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("us-constitution", [
        ("Key content", [
            "The US Constitution (1787) is <b>codified</b>, <b>entrenched</b> (amendment needs two-thirds of both houses and three-quarters of states) and <b>judiciable</b>. Only 27 amendments.",
            "Principles: <b>federalism</b>, <b>separation of powers</b> and <b>checks and balances</b>, <b>limited government</b>, <b>popular sovereignty</b>, republicanism.",
            "Federalism has developed: dual federalism → cooperative federalism (New Deal) → new federalism (Reagan) → recent federal expansion (No Child Left Behind, Affordable Care Act) and state resistance (marijuana, abortion after Dobbs 2022).",
            "Strengths: protects rights, stable, flexible through interpretation. Weaknesses: hard to amend (ERA failed), gridlock, outdated provisions (Second Amendment, Electoral College).",
        ]),
        (W, [
            "Use specific clauses and cases: 'Article I, Section 8 lists enumerated powers; the necessary and proper clause allows implied powers (McCulloch v Maryland 1819)'.",
            "Compare with the UK where relevant: codified vs uncodified, entrenched vs flexible.",
        ]),
    ], keys=[("Entrenched", "Protected from easy change by a special amendment procedure."), ("Federalism", "Power shared between national and state governments.")],
       mistakes=["Describing principles without evaluating how they work in practice."]),

    Note("us-congress", [
        ("Key content", [
            "House: 435 members, two-year terms, proportional to population; exclusive powers: initiate revenue bills, impeachment. Senate: 100 members, six-year terms; exclusive powers: confirm appointments, ratify treaties (two-thirds), try impeachments.",
            "Legislation: committees, the filibuster (60 votes for cloture), conference committees, presidential veto (two-thirds override).",
            "Oversight: committee hearings, investigations, appropriations, impeachment (Trump 2019, 2021).",
            "Representation: incumbency advantage, party polarisation, gridlock, divided government.",
        ]),
        (W, [
            "Use recent examples of bills, confirmations and investigations.",
            "Compare with the UK Parliament where the question invites it.",
        ]),
    ], keys=[("Filibuster", "Prolonged debate in the Senate to delay or block a bill."), ("Gridlock", "Inability to pass legislation due to partisan division.")],
       mistakes=["Assuming the House and Senate have equal powers in all areas."]),

    Note("us-presidency", [
        ("Key content", [
            "Formal powers: commander-in-chief, veto, appointments, treaties, pardons. Informal: executive orders, signing statements, the bully pulpit.",
            "EXOP and cabinet; limits from Congress, courts, federalism, public opinion.",
            "Imperial and imperilled presidency theories.",
        ]),
        (W, [
            "Weigh powers against limits with recent examples (Biden student debt relief struck down in 2023).",
        ]),
    ], keys=[("Executive order", "Directive from the President with the force of law.")],
       mistakes=["Overstating presidential power."]),

    Note("us-supreme-court", [
        ("Key content", [
            "Judicial review (Marbury v Madison 1803), appointments (Trump's three nominees), judicial activism vs restraint, originalism vs living constitution.",
            "Civil rights: Brown v Board 1954, Roe v Wade 1973 (overturned by Dobbs 2022), affirmative action (SFFA v Harvard 2023), Obergefell 2015.",
        ]),
        (W, [
            "Use case names and years to show the Court's political role.",
        ]),
    ], keys=[("Judicial activism", "Courts actively shape policy through interpretation.")],
       mistakes=["Describing cases without linking them to the question."]),

    Note("us-democracy", [
        ("Key content", [
            "Primaries and caucuses, the Electoral College (winner-takes-all in most states), campaign finance (Citizens United 2010, Super PACs).",
            "Parties and factions; interest groups and lobbying.",
        ]),
        (W, [
            "Evaluate the Electoral College with examples (2000, 2016).",
        ]),
    ], keys=[("Super PAC", "Political action committee that can raise unlimited funds independently.")],
       mistakes=["Ignoring recent elections."]),

    Note("comparative-theories", [
        ("Key content", [
            "Rational choice (individuals' self-interest), cultural (shared values and norms), structural (institutions and rules).",
            "Apply to comparing the UK and US systems.",
        ]),
        (W, [
            "Apply one theory explicitly to the comparison in the question.",
        ]),
    ], keys=[("Structural theory", "Institutions shape political behaviour.")],
       mistakes=["Naming theories without applying them."]),

    Note("global-theories", [
        ("Key content", [
            "Realism: states are the main actors, anarchy, power and security, balance of power. Liberalism: interdependence, international organisations, cooperation, democratic peace theory.",
        ]),
        (W, [
            "Compare realism and liberalism on a specific issue.",
        ]),
    ], keys=[("Security dilemma", "One state's security measures make others feel insecure.")],
       mistakes=["Describing theories without applying them."]),

    Note("sovereignty-globalisation", [
        ("Key content", [
            "Sovereignty, the nation-state, globalisation's economic, cultural and political dimensions; humanitarian intervention.",
        ]),
        (W, [
            "Evaluate how far globalisation has eroded sovereignty with named examples.",
        ]),
    ], keys=[("Westphalian sovereignty", "States have authority within their borders.")],
       mistakes=["Ignoring evidence of continuing state power."]),

    Note("global-governance-econ", [
        ("Key content", [
            "UN Security Council (veto), NATO, IMF, World Bank, WTO, G7/G20 – roles and effectiveness.",
        ]),
        (W, [
            "Evaluate effectiveness with specific successes and failures.",
        ]),
    ], keys=[("Veto", "Power of the P5 to block a Security Council resolution.")],
       mistakes=["Describing roles without evaluating effectiveness."]),

    Note("global-governance-hr-env", [
        ("Key content", [
            "ICJ, ICC, humanitarian intervention; UNFCCC, Kyoto, Paris.",
        ]),
        (W, [
            "Evaluate effectiveness and obstacles.",
        ]),
    ], keys=[("ICC", "International Criminal Court.")],
       mistakes=["Ignoring state non-compliance."]),

    Note("power-developments", [
        ("Key content", [
            "Hard, soft and smart power; polarity; systems of government; the rise of China.",
        ]),
        (W, [
            "Use specific examples of power in action.",
        ]),
    ], keys=[("Smart power", "Combination of hard and soft power.")],
       mistakes=["Treating polarity as fixed."]),

    Note("regionalism-eu", [
        ("Key content", [
            "Economic, security, political regionalism; the EU's development and significance; other regional bodies (ASEAN, AU).",
        ]),
        (W, [
            "Evaluate the EU's significance as a global actor.",
        ]),
    ], keys=[("Regionalism", "Cooperation between states in a region.")],
       mistakes=["Ignoring other regional organisations."]),
]
