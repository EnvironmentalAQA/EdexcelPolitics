"""9PL0 practice questions, top-up (added 2026-12-10): one more question for every topic.  Same format as q_politics.py."""
from bank.q_politics2 import S, ES, ID
from bank.q_politics3 import X, A

QUESTIONS = [
    # ================================================================ Paper 1: UK Politics
    ES("UKP-E26", "democracy", "Evaluate the extent to which pressure groups enhance democracy in the UK.", [
        "1 Insider and outsider groups; methods: lobbying, direct action, legal challenges, media campaigns",
        "2 Enhance: participation between elections, representation of minorities, expertise, education (e.g. Liberty, Surfers Against Sewage)",
        "2 Undermine: elitism and unequal resources (business lobbies), unaccountable leaders, revolving door, disruptive direct action",
        "3 Judgement"], title="Pressure groups and democracy"),
    S("UKP-S18", "parties", "Recent elections suggest the UK is moving away from two-party politics. In 2024 Labour won a landslide of seats on about 34% of the vote, "
      "while Reform UK, the Liberal Democrats and the Greens together won about a third of the votes. Smaller parties now run devolved governments and many councils. "
      "Yet Labour and the Conservatives still won the great majority of seats, and only they have led UK governments since 1945. First-past-the-post continues "
      "to reward the two largest parties and punish those whose support is evenly spread.",
      "the UK now has a multi-party system.", [
          "1 Definitions: two-party, dominant-party and multi-party systems",
          "2 Multi-party evidence: falling combined two-party vote share, SNP in Scotland, Reform, Lib Dem seat gains in 2024",
          "2 Two-party evidence: seat share, governments formed, FPTP effects, official opposition"], title="Party system"),
    ID("CI-L17", "liberalism", "To what extent do liberals agree about the role of the economy?", [
        "1 Classical liberals (Smith): free markets, laissez-faire; modern liberals (Keynes, Rawls, Friedan): managed capitalism",
        "2 Agreement: support for capitalism and private property; individual freedom",
        "2 Disagreement: state intervention, welfare, redistribution (Rawls's veil of ignorance)"], title="Liberalism and the economy"),
    ID("CI-C17", "conservatism", "To what extent do conservatives agree about the nature of society?", [
        "1 Traditional (Burke) and one-nation: organic society, hierarchy; New Right: atomistic individuals",
        "2 Agreement: importance of order, family, private property",
        "2 Disagreement: Thatcher 'no such thing as society' versus paternalism; Oakeshott pragmatism"], title="Conservatism and society"),
    ID("CI-S17", "socialism", "To what extent do socialists agree on the means of achieving socialism?", [
        "1 Revolutionary (Marx, Luxemburg) versus evolutionary / parliamentary (Webb, Crosland, Giddens)",
        "2 Agreement: goal of greater equality and common ownership or social justice",
        "2 Disagreement: revolution versus gradualism; Third Way accepts markets"], title="Means of achieving socialism"),
    ES("UKP-E27", "electoral-systems", "Evaluate the view that first-past-the-post should be replaced for UK general elections.", [
        "1 FPTP features: single-member constituencies, plurality; alternatives AMS, STV, SV",
        "2 For change: disproportionality (2024: Labour 63% of seats on 34% of votes), wasted votes, safe seats, minor party under-representation",
        "2 Against: strong single-party government, constituency link, simplicity, 2011 AV referendum rejected change",
        "3 Judgement"], title="Replacing FPTP"),
    ES("UKP-E28", "voting-media", "Evaluate the extent to which social class remains the most important factor in voting behaviour.", [
        "1 Class alignment and dealignment; other factors: age, education, region, valence, leaders",
        "2 Class still matters in some areas; class-based appeals; working-class shift to Conservatives (2019) and Reform",
        "2 Age and education now stronger predictors (2017, 2019, 2024); issue and valence voting",
        "3 Judgement"], title="Class and voting"),
    # ================================================================ Paper 2: UK Government and optional ideas
    ES("UKG-E26", "constitution", "Evaluate the view that devolution has strengthened the UK constitution.", [
        "1 Devolution to Scotland, Wales, Northern Ireland; Sewel convention; English devolution (mayors)",
        "2 Strengthened: decisions closer to people, policy innovation, reduced pressure for independence (initially)",
        "2 Weakened: asymmetry, West Lothian question, Supreme Court 2017 Miller ruling on Sewel, 2022 independence referendum ruling",
        "3 Judgement"], title="Devolution and the constitution"),
    ES("UKG-E27", "parliament", "Evaluate the extent to which select committees are effective in holding government to account.", [
        "1 Departmental select committees, Wright reforms 2010 (elected chairs), Liaison Committee",
        "2 Effective: high-profile inquiries, cross-party reports, ministers questioned, public pressure",
        "2 Limits: cannot force changes, government majority, recommendations often ignored",
        "3 Judgement"], title="Select committees"),
    ES("UKG-E28", "pm-executive", "Evaluate the view that the prime minister's power depends mainly on the size of the parliamentary majority.", [
        "1 Sources of PM power: prerogative powers, patronage, party leadership, media",
        "2 Majority matters: Blair 1997, Johnson 2019 versus May 2017–19",
        "2 Other factors: events, party unity, public popularity, personality (Truss 2022 had a large majority but fell)",
        "3 Judgement"], title="PM power and majorities"),
    ES("UKG-E29", "relations", "Evaluate the extent to which the Supreme Court is an effective check on government.", [
        "1 Created 2009; judicial review; Human Rights Act declarations; cannot strike down Acts",
        "2 Effective: Miller I (2017) and Miller II (2019) prorogation ruling; Rwanda ruling 2023",
        "2 Limits: parliamentary sovereignty, government can legislate around rulings, judicial restraint",
        "3 Judgement"], title="Supreme Court as a check"),
    ID("OI-A16", "anarchism", "To what extent do anarchists agree about the economy?", [
        "1 Collectivist (Bakunin, Kropotkin) versus individualist (Stirner, anarcho-capitalists e.g. Rothbard)",
        "2 Agreement: rejection of state control; voluntary cooperation",
        "2 Disagreement: common ownership versus free-market property"], title="Anarchism and the economy"),
    ID("OI-E16", "ecologism", "To what extent do ecologists agree about the relationship between humans and nature?", [
        "1 Shallow ecology (anthropocentric, Carson) versus deep ecology (ecocentric, Naess, Lovelock's Gaia)",
        "2 Agreement: humans part of nature; need to protect environment",
        "2 Disagreement: intrinsic value of nature; sustainable growth versus zero growth"], title="Humans and nature"),
    ID("OI-F16", "feminism", "To what extent do feminists agree on the role of the state in achieving equality?", [
        "1 Liberal (Friedan, Wollstonecraft) - legal reform; socialist (Rowbotham) - transform the economy; radical (Millett, Firestone) - patriarchy beyond the state",
        "2 Agreement: equality as a goal",
        "2 Disagreement: reformist versus revolutionary; postmodern / intersectional (hooks)"], title="Feminism and the state"),
    ID("OI-M16", "multiculturalism", "To what extent do multiculturalists agree about national identity?", [
        "1 Liberal (Kymlicka), pluralist (Parekh; Modood on an inclusive national identity), cosmopolitan (Waldron)",
        "2 Agreement: diversity is positive, recognition of minorities",
        "2 Disagreement: shared civic identity versus deep diversity; cosmopolitan mixing"], title="Multiculturalism and identity"),
    ID("OI-N16", "nationalism", "To what extent is nationalism a progressive ideology?", [
        "1 Liberal (Mazzini), anti-colonial (Garvey), cultural (Herder), conservative and expansionist (Maurras) nationalism",
        "2 Progressive: self-determination, liberation from empire, democracy",
        "2 Regressive: chauvinism, racialism, expansion (Maurras)"], title="Progressive nationalism"),
    # ================================================================ Paper 3A: USA
    X("US-X21", "us-constitution", "Examine the ways in which the US and UK constitutions differ in their sources.", [
        "1 US: single codified document and amendments; judicial interpretation",
        "2 UK: statute, common law, conventions, authoritative works, treaties",
        "2 Consequences for entrenchment and judicial power"], title="Constitutional sources"),
    A("US-A19", "us-congress", "Analyse the differences between the powers of the US Senate and the UK House of Lords.", [
        "1 Senate elected, co-equal; Lords appointed (last hereditary peers removed in 2026), subordinate (Parliament Acts)",
        "2 Senate exclusive powers: confirmation, ratification of treaties, impeachment trials",
        "2 Structural theory: separation of powers versus fusion; cultural theory: legitimacy of election"], title="Senate and Lords"),
    ES("US-E25", "us-presidency", "Evaluate the view that the US president is more powerful in foreign policy than domestic policy.", [
        "1 Commander-in-chief, treaties, executive agreements; domestic: legislation, budget, executive orders",
        "2 Foreign: 'two presidencies' theory (Wildavsky); military action without declarations of war",
        "2 Limits: War Powers Resolution, Senate ratification, Congress funding; domestic power through executive orders",
        "3 Judgement"], title="Two presidencies"),
    ES("US-E26", "us-supreme-court", "Evaluate the extent to which the US Supreme Court is a political institution.", [
        "1 Judicial review (Marbury v Madison), appointment process, judicial philosophies",
        "2 Political: partisan nominations, Dobbs (2022), affirmative action ruling (2023), ideological voting blocs",
        "2 Judicial: legal reasoning, life tenure, independence, unexpected rulings",
        "3 Judgement"], title="A political court"),
    ES("US-E27", "us-democracy", "Evaluate the view that the Electoral College should be abolished.", [
        "1 How it works: 538 electors, winner-takes-all in most states",
        "2 Abolish: popular vote losers win (2000, 2016), swing-state focus, faithless electors",
        "2 Keep: federalism, protects small states, clear results, constitutional difficulty",
        "3 Judgement"], title="Electoral College"),
    A("US-A20", "comparative-theories", "Analyse the differences in the way pressure groups operate in the US and the UK.", [
        "1 Access points: US separation of powers and federalism versus UK centralised executive",
        "2 Money: PACs and Super PACs; amicus briefs in courts",
        "2 Structural, cultural and rational theories explaining differences"], title="Pressure groups compared", theory=False),
    # ================================================================ Paper 3B: Global Politics
    X("GP-X22", "global-theories", "Examine the views of realism and liberalism on the possibility of global cooperation.", [
        "1 Realism: anarchy, self-help, security dilemma, relative gains",
        "2 Liberalism: complex interdependence, institutions, absolute gains",
        "2 Examples: UN, WTO; failures of cooperation"], title="Cooperation"),
    ES("GP-E28", "sovereignty-globalisation", "Evaluate the extent to which globalisation has undermined state sovereignty.", [
        "1 Economic, cultural and political globalisation; Westphalian sovereignty",
        "2 Undermined: TNC power, global markets, IGOs and international law",
        "2 Not undermined: states still control borders, China's managed globalisation, Brexit and protectionism",
        "3 Judgement"], title="Globalisation and sovereignty"),
    ES("GP-E29", "global-governance-econ", "Evaluate the view that the IMF and World Bank have done more harm than good.", [
        "1 Bretton Woods institutions; structural adjustment; Washington Consensus",
        "2 Harm: conditionality, austerity, voting dominated by the West",
        "2 Good: crisis lending, development finance, reforms since 2000s (poverty reduction strategies)",
        "3 Judgement"], title="IMF and World Bank"),
    X("GP-X23", "global-governance-hr-env", "Examine the strengths and weaknesses of the Paris Agreement compared with the Kyoto Protocol.", [
        "1 Kyoto: binding targets for developed states only",
        "2 Paris: nationally determined contributions for all states, five-year reviews",
        "2 Weaknesses: Paris targets not legally binding, withdrawals; Kyoto excluded major emitters"], title="Kyoto and Paris"),
    ES("GP-E30", "power-developments", "Evaluate the extent to which the world is now multipolar.", [
        "1 Unipolar, bipolar and multipolar orders",
        "2 Multipolar: rise of China, India, BRICS expansion, Russia's military role",
        "2 Unipolar / bipolar: US military and financial dominance, US–China rivalry",
        "3 Judgement"], title="Multipolarity"),
    X("GP-X24", "regionalism-eu", "Examine the differences between the EU and other regional organisations such as the AU and ASEAN.", [
        "1 EU: supranational institutions, single market, common currency",
        "2 AU / ASEAN: intergovernmental, consensus-based (ASEAN way)",
        "2 Differing depth of integration and effect on sovereignty"], title="Comparing regionalism"),
]
