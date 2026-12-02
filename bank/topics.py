"""Pearson Edexcel A level Politics (9PL0) topic tree, from the specification.

Papers (84 marks, 2 hours each):
  9PL0/01 UK Politics and Core Political Ideas: Section A - one 30-mark source question and one 30-mark essay (each EITHER/OR);
          Section B - one 24-mark essay on liberalism, conservatism or socialism (EITHER/OR)
  9PL0/02 UK Government and Optional Political Ideas: Section A as Paper 1; Section B - one 24-mark essay on ONE optional idea
          (anarchism, ecologism, feminism, multiculturalism or nationalism; EITHER/OR within it)
  9PL0/3A Comparative Politics: USA, or 9PL0/3B Comparative Politics: Global Politics - Section A one 12-mark 'examine' (EITHER/OR);
          Section B one 12-mark 'analyse'; Section C two 30-mark essays from three
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each paper.
"""

SECTIONS = [
    {"n": 1, "name": "UK Politics", "short": "UK Politics", "papers": (1,), "letter": "1", "group": "Paper 1"},
    {"n": 2, "name": "Core Political Ideas", "short": "Core ideas", "papers": (1,), "letter": "1", "group": "Paper 1"},
    {"n": 3, "name": "UK Government", "short": "UK Government", "papers": (2,), "letter": "2", "group": "Paper 2"},
    {"n": 4, "name": "Optional Political Ideas", "short": "Optional ideas", "papers": (2,), "letter": "2", "group": "Paper 2"},
    {"n": 5, "name": "Comparative Politics: USA", "short": "USA", "papers": (3,), "letter": "3A", "group": "Paper 3", "option": "3A"},
    {"n": 6, "name": "Comparative Politics: Global Politics", "short": "Global", "papers": (3,), "letter": "3B", "group": "Paper 3", "option": "3B"},
]
MODULES = SECTIONS
OPTIONS = {"3A": 5, "3B": 6}
OPTION_NAME = {"3A": "USA", "3B": "Global Politics"}
OPTION_GROUP = {}
HEADING = {}
IDEOLOGIES = ["anarchism", "ecologism", "feminism", "multiculturalism", "nationalism"]

PAPERS = {
    1: {"code": "9PL0/01", "name": "Paper 1", "long": "UK Politics and Core Political Ideas", "marks": 84, "time": "2 hours", "minutes": 120,
        "sections": (1, 2), "layout": "Section A: a 30-mark source question and a 30-mark essay (each EITHER/OR); Section B: a 24-mark essay on a core political idea."},
    2: {"code": "9PL0/02", "name": "Paper 2", "long": "UK Government and Optional Political Ideas", "marks": 84, "time": "2 hours", "minutes": 120,
        "sections": (3, 4), "layout": "Section A: a 30-mark source question and a 30-mark essay (each EITHER/OR); Section B: a 24-mark essay on one optional idea."},
    3: {"code": "9PL0/3A–3B", "name": "Paper 3", "long": "Comparative Politics: USA or Global Politics", "marks": 84, "time": "2 hours", "minutes": 120,
        "sections": (5, 6), "layout": "Section A: a 12-mark 'examine' (EITHER/OR); Section B: a 12-mark 'analyse'; Section C: two 30-mark essays from three."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

_T = [
    ("1.1", "democracy", "Democracy and participation", 1,
     "Direct and representative democracy; the franchise and suffrage (including women's suffrage); pressure groups and their methods; other "
     "influences (think tanks, lobbyists, corporations); rights in context (civil liberties, the role of the courts and the Human Rights Act).",
     [(r"direct democracy|representative democracy|referend|participation|turnout|suffrag|franchise", 5), (r"pressure group|lobby|think tank|insider|outsider", 6),
      (r"rights|civil liberties|human rights act|echr", 5)]),
    ("1.2", "parties", "Political parties", 1,
     "Party functions and funding; the origins and ideas of the Conservative, Labour and Liberal Democrat parties and their current policies; minor "
     "parties; the UK party system (two-party, multiparty, dominant-party).",
     [(r"party|parties|conservative|labour|liberal democrat|snp|reform|green party|ukip|party system|funding", 5)]),
    ("1.3", "electoral-systems", "Electoral systems", 1,
     "First past the post, AMS, STV and the supplementary vote: features, advantages and disadvantages; referendums and their use; comparing the "
     "impact of different systems on government and party representation.",
     [(r"first past the post|fptp|ams|additional member|stv|single transferable|supplementary vote|proportional|electoral system|electoral reform", 7), (r"referendum", 4)]),
    ("1.4", "voting-media", "Voting behaviour and the media", 1,
     "Case studies of general elections (1979, 1997, a recent election); social factors (class, age, ethnicity, region), partisan dealignment, valence; "
     "the influence of the media, opinion polls and campaigns.",
     [(r"voting behaviour|class|dealignment|valence|age|ethnicity|general election", 5), (r"media|press|newspaper|social media|opinion poll|campaign", 6)]),
    ("C.1", "liberalism", "Liberalism", 2,
     "Core ideas (individualism, freedom, the state, rationalism, equality, liberal democracy); classical and modern liberalism; key thinkers: Locke, "
     "Wollstonecraft, Mill, Rawls, Friedan.",
     [(r"liberal|liberalism|locke|wollstonecraft|mill|rawls|friedan|individualism|classical liberal|modern liberal", 7)]),
    ("C.2", "conservatism", "Conservatism", 2,
     "Core ideas (pragmatism, tradition, human imperfection, organic society, paternalism, libertarianism); one-nation, the New Right; key thinkers: "
     "Hobbes, Burke, Oakeshott, Rand, Nozick.",
     [(r"conservat|hobbes|burke|oakeshott|rand|nozick|one-nation|new right|paternalism|pragmatism|tradition", 7)]),
    ("C.3", "socialism", "Socialism", 2,
     "Core ideas (collectivism, common humanity, equality, social class, workers' control); revolutionary socialism, social democracy, the Third Way; "
     "key thinkers: Marx and Engels, Webb, Luxemburg, Crosland, Giddens.",
     [(r"socialis|marx|engels|webb|luxemburg|crosland|giddens|social democracy|third way|collectivism|common humanity", 7)]),
    ("2.1", "constitution", "The constitution", 3,
     "The nature and sources of the UK constitution; how it has changed since 1997 (devolution, Human Rights Act, House of Lords reform, Supreme "
     "Court, fixed terms); debates on further reform and codification.",
     [(r"constitution|codif|devolution|sovereignty|parliamentary sovereignty|rule of law|constitutional reform", 6)]),
    ("2.2", "parliament", "Parliament", 3,
     "The structure and role of the House of Commons and the House of Lords; comparing their powers; legislative process; scrutiny (select "
     "committees, PMQs, opposition); backbench MPs.",
     [(r"parliament|house of commons|house of lords|backbench|select committee|pmq|scrutiny|opposition|legislat", 6)]),
    ("2.3", "pm-executive", "Prime Minister and the executive", 3,
     "The structure and powers of the executive; collective and individual ministerial responsibility; the Prime Minister and cabinet; prime "
     "ministerial power and its limits (case studies).",
     [(r"prime minister|cabinet|executive|ministerial responsibility|collective responsibility|premier", 6)]),
    ("2.4", "relations", "Relations between the branches", 3,
     "The Supreme Court and judicial independence; Parliament and the executive (elective dictatorship); the EU and Brexit; the location of "
     "sovereignty in the UK.",
     [(r"supreme court|judicial|judiciary|elective dictatorship|european union|brexit|sovereignty", 6)]),
    ("O.1", "anarchism", "Anarchism", 4,
     "Core ideas (rejection of the state, liberty, anti-clericalism, economic freedom, utopianism); collectivist and individualist anarchism; key "
     "thinkers: Stirner, Proudhon, Bakunin, Kropotkin, Goldman.",
     [(r"anarch|stirner|proudhon|bakunin|kropotkin|goldman", 8)]),
    ("O.2", "ecologism", "Ecologism", 4,
     "Core ideas (ecology, holism, environmental ethics, environmental consciousness, post-industrialism); deep and shallow ecology; key thinkers: "
     "Leopold, Carson, Naess, Schumacher, Bookchin.",
     [(r"ecolog|environmental|leopold|carson|naess|schumacher|bookchin|deep ecology|shallow ecology|green", 8)]),
    ("O.3", "feminism", "Feminism", 4,
     "Core ideas (sex and gender, patriarchy, the personal is political, equality and difference, intersectionality); liberal, socialist, radical "
     "and post-modern feminism; key thinkers: Gilman, de Beauvoir, Millett, Rowbotham, hooks.",
     [(r"feminis|patriarch|gilman|beauvoir|millett|rowbotham|hooks|intersectional", 8)]),
    ("O.4", "multiculturalism", "Multiculturalism", 4,
     "Core ideas (politics of recognition, culture and identity, minority rights, diversity); liberal, pluralist, conservative and cosmopolitan "
     "multiculturalism; key thinkers: Taylor, Kymlicka, Modood, Parekh, Cantle.",
     [(r"multicultural|recognition|minority rights|diversity|taylor|kymlicka|modood|parekh|cantle", 8)]),
    ("O.5", "nationalism", "Nationalism", 4,
     "Core ideas (nations, self-determination, nation-states, culturalism, racialism, internationalism); liberal, conservative, anti/post-colonial "
     "and expansionist nationalism; key thinkers: Rousseau, Herder, Mazzini, Maurras, Garvey.",
     [(r"nationalis|nation-state|self-determination|rousseau|herder|mazzini|maurras|garvey", 8)]),
    ("3A.1", "us-constitution", "The US Constitution and federalism", 5,
     "The nature and principles of the US Constitution (codified, entrenched, separation of powers, checks and balances, federalism); amendments; the "
     "debate over its strengths and weaknesses; federalism in practice.",
     [(r"constitution|amendment|federalis|checks and balances|separation of powers|bill of rights|entrench", 6)]),
    ("3A.2", "us-congress", "US Congress", 5,
     "Structure and powers of the House and Senate; representation, legislation (filibuster, committees), oversight of the executive; party and "
     "interest influence; comparing with the UK Parliament.",
     [(r"congress|senate|house of representatives|filibuster|committee|oversight|impeach|gridlock", 6)]),
    ("3A.3", "us-presidency", "US Presidency", 5,
     "Formal and informal powers of the President; the cabinet and EXOP; limits on presidential power; the imperial presidency; comparing with the "
     "UK Prime Minister.",
     [(r"president|executive order|exop|imperial presidency|veto|bully pulpit|signing statement", 6)]),
    ("3A.4", "us-supreme-court", "US Supreme Court and civil rights", 5,
     "Judicial review, appointments, judicial activism and restraint, the court's political role; protection of civil rights (race, affirmative "
     "action, immigration) and comparison with the UK Supreme Court.",
     [(r"supreme court|judicial review|activism|restraint|justice|civil rights|affirmative action|roe|dobbs", 6)]),
    ("3A.5", "us-democracy", "US democracy and participation", 5,
     "Electoral process (primaries, Electoral College, campaign finance), parties and their factions, interest groups and their influence; comparing "
     "with UK democracy.",
     [(r"electoral college|primar|campaign finance|super pac|interest group|democrat|republican|two-party|incumbency", 6)]),
    ("3A.6", "comparative-theories", "Comparative theories", 5,
     "Rational, cultural and structural approaches to comparing the US and UK political systems.",
     [(r"rational|cultural|structural|theor", 4), (r"compar|similarit|differen", 2)]),
    ("3B.1", "global-theories", "Theories of global politics", 6,
     "Realism and liberalism: human nature, power, order and security, international organisations; anarchical society and the society of states.",
     [(r"realis|liberalism|anarchical|security dilemma|power politics|complex interdependence|society of states", 7)]),
    ("3B.2", "sovereignty-globalisation", "Sovereignty and globalisation", 6,
     "The state and nation-state, sovereignty and its erosion by globalisation (economic, cultural, political); the impact on states and the debate.",
     [(r"sovereign|globalisation|nation-state|westphalian|state", 6)]),
    ("3B.3", "global-governance-econ", "Global governance: political and economic", 6,
     "The UN (Security Council, General Assembly), NATO; the IMF, World Bank, WTO and G7/G20 and their effectiveness in dealing with poverty, "
     "development and conflict.",
     [(r"united nations|security council|general assembly|nato|imf|world bank|wto|g7|g20|poverty|development", 6)]),
    ("3B.4", "global-governance-hr-env", "Global governance: human rights and environment", 6,
     "Human rights (ICJ, ICC, humanitarian intervention) and environmental governance (UNFCCC, Kyoto, Paris); the effectiveness of global responses.",
     [(r"human rights|icj|icc|international court|humanitarian|intervention|climate|environment|paris|kyoto|unfccc|cop", 6)]),
    ("3B.5", "power-developments", "Power and developments", 6,
     "Hard, soft and smart power; polarity (unipolar, bipolar, multipolar); systems of government (democracies, semi-democracies, autocracies, failed "
     "and rogue states); development and poverty.",
     [(r"hard power|soft power|smart power|polarity|unipolar|bipolar|multipolar|rogue state|failed state|great power|emerging power|superpower", 6)]),
    ("3B.6", "regionalism-eu", "Regionalism and the EU", 6,
     "Forms of regionalism (economic, security, political); the EU's development and significance as a global actor; other regional bodies (AU, "
     "ASEAN, USMCA).",
     [(r"regionalism|european union|eu\b|asean|african union|nafta|usmca|integration", 6)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": s.get("option"), "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
