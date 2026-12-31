"""9PL0 practice questions, set 3: Paper 3A (USA) and 3B (Global Politics).  Same format as q_politics.py."""
from bank.q_politics import E

ESS = "<br>You must consider this view and the alternative to this view in a balanced way."
THEORY = "<br>In your answer you must consider the relevance of at least one comparative theory."


def X(id, topic, question, content, d=3, title=""):
    return E(id, topic, "examine12", question, content, d=d, title=title)


def A(id, topic, question, content, d=4, title="", theory=True):
    return E(id, topic, "analyse12", question + (THEORY if theory else ""), content, d=d, title=title)


def ES(id, topic, question, content, d=4, title=""):
    return E(id, topic, "essay30", question + ESS, content + ["3 Sustained, substantiated judgement"], d=d, title=title)


QUESTIONS = [
    # ================================================================ 3A.1 US Constitution and federalism
    X("US-X10", "us-constitution", "Examine the ways in which the amendment processes of the US and UK constitutions differ.", [
        "1 US: Article V - two-thirds of both houses and three-quarters of states; 27 amendments",
        "2 UK: Act of Parliament by simple majority; conventions evolve",
        "2 Consequences: entrenchment and rigidity versus flexibility"], title="Amendment"),
    X("US-X11", "us-constitution", "Examine the differences between federalism in the US and devolution in the UK.", [
        "1 Federalism: sovereignty shared, protected by the Tenth Amendment",
        "2 Devolution: power delegated by a sovereign Parliament; asymmetric (Scotland, Wales, NI)",
        "2 Protection of state powers by courts versus Sewel convention"], title="Federalism and devolution"),
    A("US-A10", "us-constitution", "Analyse the differences in how the US and UK constitutions protect rights.", [
        "1 US Bill of Rights entrenched, enforced by judicial review",
        "2 UK: Human Rights Act, declarations of incompatibility, parliamentary sovereignty",
        "2 Structural theory: codified constitution; cultural theory: rights culture in the US"], title="Constitutions and rights"),
    ES("US-E10", "us-constitution", "Evaluate the extent to which the US Constitution is still fit for purpose.", [
        "1 Principles: separation of powers, checks and balances, federalism, entrenchment",
        "2 Strengths: protects rights, limits government, durability, flexibility via interpretation",
        "2 Weaknesses: gridlock, Electoral College, Second Amendment debates, difficulty of amendment",
        "3 Judgement"], title="Constitution fit for purpose"),
    ES("US-E11", "us-constitution", "Evaluate the view that checks and balances work effectively in the US political system.", [
        "1 Checks between branches",
        "2 Effective: vetoes and overrides, Senate confirmations, Supreme Court rulings against presidents (student loans 2023, emergency tariffs 2026), impeachment",
        "2 Ineffective: gridlock or unified government (Republican trifecta 2025–26), executive orders, partisan polarisation",
        "3 Judgement"], title="Checks and balances"),
    ES("US-E12", "us-constitution", "Evaluate the extent to which the federal government dominates the states.", [
        "1 Federalism and its development (dual, cooperative, new federalism)",
        "2 Federal dominance: Commerce Clause, grants-in-aid, Obamacare, emergency spending",
        "2 State power: Dobbs (2022) returned abortion to states, marijuana, immigration enforcement disputes, election administration",
        "3 Judgement"], title="Federal dominance"),
    # ================================================================ 3A.2 Congress
    X("US-X12", "us-congress", "Examine the differences between the powers of the US Senate and the House of Lords.", [
        "1 Senate: co-equal legislative power, confirmations, treaties, trial of impeachments",
        "2 House of Lords: revising, can only delay (Parliament Acts)",
        "2 Elected versus appointed membership; legitimacy"], title="Senate and Lords"),
    X("US-X13", "us-congress", "Examine the ways in which committees in Congress and in the UK Parliament differ.", [
        "1 Congressional standing committees: legislation and oversight, subpoena powers",
        "2 UK: public bill committees (temporary) and select committees (scrutiny)",
        "2 Seniority and party control; resources and staff"], title="Committees"),
    A("US-A11", "us-congress", "Analyse the differences in the extent to which the legislatures of the US and UK are able to scrutinise the executive.", [
        "1 Congress: committees, power of the purse, confirmations, impeachment",
        "2 Parliament: PMQs, select committees, but executive majority",
        "2 Structural theory: separation versus fusion of powers; rational: re-election incentives"], title="Scrutiny compared"),
    ES("US-E13", "us-congress", "Evaluate the extent to which Congress is effective in fulfilling its representative role.", [
        "1 Representation: constituency, party, descriptive",
        "2 Effective: frequent elections (House every two years), constituency service, pork-barrel",
        "2 Ineffective: gerrymandering, incumbency, wealth of members, lack of diversity",
        "3 Judgement"], title="Congress representation"),
    ES("US-E14", "us-congress", "Evaluate the view that partisanship has made Congress ineffective.", [
        "1 Rise of polarisation",
        "2 Gridlock: government shutdowns (2018–19, 2025), filibuster, failed immigration reform",
        "2 Bipartisan successes: Infrastructure Act 2021, CHIPS Act 2022; unified government passes laws (2025 budget reconciliation)",
        "3 Judgement"], title="Partisanship"),
    ES("US-E15", "us-congress", "Evaluate the extent to which the Senate is more powerful than the House of Representatives.", [
        "1 Constitutional powers of each chamber",
        "2 Senate: confirmation, treaties, filibuster, prestige, longer terms",
        "2 House: revenue bills, impeachment, larger size",
        "3 Judgement"], d=3, title="Senate and House"),
    # ================================================================ 3A.3 Presidency
    X("US-X14", "us-presidency", "Examine the differences between the roles of the US cabinet and the UK cabinet.", [
        "1 US cabinet: advisory, no collective responsibility, not members of Congress",
        "2 UK cabinet: collective decision-making and responsibility, MPs and peers",
        "2 Presidential versus prime ministerial dominance"], title="Cabinets"),
    X("US-X15", "us-presidency", "Examine the ways in which the US President and the UK Prime Minister can be removed from office.", [
        "1 US: impeachment by the House, trial by the Senate (two-thirds); fixed term; 25th Amendment",
        "2 UK: loss of confidence vote, party leadership challenge (Thatcher, Johnson), election",
        "2 Ease and frequency of removal"], title="Removal"),
    A("US-A12", "us-presidency", "Analyse the differences between the powers of the US President and the UK Prime Minister.", [
        "1 Constitutional powers versus royal prerogative",
        "2 Head of state and government; veto; executive orders versus Commons majority and patronage",
        "2 Structural, cultural and rational explanations"], title="President and PM"),
    ES("US-E16", "us-presidency", "Evaluate the extent to which the US has an imperial presidency.", [
        "1 Schlesinger's imperial presidency",
        "2 Evidence: executive orders (Trump 2025), emergency powers, war powers, Trump v United States (2024) immunity",
        "2 Limits: courts blocking orders, Congress's purse, midterms, federalism",
        "3 Judgement"], d=5, title="Imperial presidency"),
    ES("US-E17", "us-presidency", "Evaluate the view that the President's informal powers are more important than the formal powers.", [
        "1 Formal: veto, commander-in-chief, appointments; informal: bully pulpit, mandate, party leadership",
        "2 Informal: persuasion, media (Truth Social), electoral mandate",
        "2 Formal: executive orders, veto use, nominations to the Court",
        "3 Judgement"], title="Formal and informal powers"),
    ES("US-E18", "us-presidency", "Evaluate the extent to which the President is more powerful in foreign policy than in domestic policy.", [
        "1 Two presidencies thesis (Wildavsky)",
        "2 Foreign: commander-in-chief, executive agreements, tariffs under emergency powers (until the Supreme Court struck them down in 2026)",
        "2 Limits: War Powers Resolution, Senate treaty ratification, funding; domestic powers via executive orders",
        "3 Judgement"], title="Two presidencies"),
    # ================================================================ 3A.4 Supreme Court and civil rights
    X("US-X16", "us-supreme-court", "Examine the differences between the appointment of justices to the US and UK Supreme Courts.", [
        "1 US: nominated by the President, confirmed by the Senate; life tenure",
        "2 UK: independent selection commission; retirement age",
        "2 Politicisation versus independence"], title="Appointments"),
    X("US-X17", "us-supreme-court", "Examine the ways in which the US Supreme Court and UK Supreme Court protect civil liberties.", [
        "1 US: judicial review, Bill of Rights, landmark rulings",
        "2 UK: HRA declarations of incompatibility, judicial review of executive action",
        "2 Strength of protection differs because of sovereignty"], title="Civil liberties"),
    A("US-A13", "us-supreme-court", "Analyse the differences between the US and UK Supreme Courts in their ability to check the other branches.", [
        "1 US: strike down laws (judicial review since Marbury 1803)",
        "2 UK: cannot overturn Acts; can rule executive action unlawful (Miller II)",
        "2 Structural theory: codified versus uncodified constitution"], title="Courts as checks"),
    ES("US-E19", "us-supreme-court", "Evaluate the extent to which the US Supreme Court protects civil rights effectively.", [
        "1 Civil rights jurisprudence",
        "2 Protection: Brown (1954), Obergefell (2015), Bostock (2020)",
        "2 Limits/rollbacks: Shelby County (2013), SFFA v Harvard (2023), Dobbs (2022)",
        "3 Judgement"], title="Civil rights"),
    ES("US-E20", "us-supreme-court", "Evaluate the view that judicial activism is more common than judicial restraint in the US Supreme Court.", [
        "1 Activism and restraint defined",
        "2 Activism: Dobbs overturning Roe, Loper Bright (2024) overturning Chevron, Citizens United",
        "2 Restraint: deference in some cases; activism depends on perspective",
        "3 Judgement"], d=5, title="Activism and restraint"),
    ES("US-E21", "us-supreme-court", "Evaluate the extent to which affirmative action has been effective in addressing racial inequality in the USA.", [
        "1 Affirmative action policies and history",
        "2 Effective: increased minority access to universities and employment",
        "2 Ineffective/ended: Grutter to SFFA (2023); persistent wealth and incarceration gaps",
        "3 Judgement"], title="Affirmative action"),
    # ================================================================ 3A.5 Democracy and participation
    X("US-X18", "us-democracy", "Examine the differences between the role of political parties in the US and UK.", [
        "1 US: decentralised, weak discipline, primaries",
        "2 UK: centralised, strong whips, membership selection",
        "2 Federal structure and separation of powers"], title="Parties"),
    X("US-X19", "us-democracy", "Examine the ways in which campaign finance in the US and UK differs.", [
        "1 US: Citizens United, super PACs, no spending limits",
        "2 UK: spending limits, ban on paid political TV adverts",
        "2 Scale of spending and influence"], title="Campaign finance"),
    A("US-A14", "us-democracy", "Analyse the differences between the US and UK electoral systems.", [
        "1 US: Electoral College, primaries, fixed terms; UK: FPTP, flexible elections",
        "2 Impact on parties and representation",
        "2 Structural and cultural explanations"], title="Electoral systems compared"),
    ES("US-E22", "us-democracy", "Evaluate the extent to which primaries are effective in choosing presidential candidates.", [
        "1 Primaries and caucuses",
        "2 Effective: participation, open choice, outsiders (Obama 2008, Trump 2016)",
        "2 Ineffective: low turnout, ideological voters, front-loading, Iowa/New Hampshire bias",
        "3 Judgement"], title="Primaries"),
    ES("US-E23", "us-democracy", "Evaluate the view that interest groups have too much influence in US politics.", [
        "1 Interest groups and access points",
        "2 Influence: NRA, AIPAC, lobbying, super PACs, revolving door",
        "2 Pluralism: competing groups, failures (gun control), voters decide",
        "3 Judgement"], title="Interest groups"),
    ES("US-E24", "us-democracy", "Evaluate the extent to which the Democratic and Republican parties are ideologically divided.", [
        "1 Party ideologies and factions",
        "2 Polarisation: votes in Congress, issues (abortion, guns, immigration)",
        "2 Internal factions: progressives vs moderates; MAGA vs traditional Republicans",
        "3 Judgement"], title="Party divisions"),
    # ================================================================ 3A.6 Comparative theories
    A("US-A15", "comparative-theories", "Analyse the differences between the ways in which the US and UK protect civil rights.", [
        "1 US: codified rights, Supreme Court, federal laws",
        "2 UK: HRA, Equality Act, Parliament",
        "2 Structural, cultural and rational theories explain the differences"], theory=False, title="Rights compared"),
    A("US-A16", "comparative-theories", "Analyse the extent to which structural theory explains differences in the power of the US and UK executives.", [
        "1 Structural theory: institutions shape behaviour",
        "2 Separation versus fusion of powers; fixed terms",
        "2 Cultural and rational theories as alternatives"], theory=False, title="Structural theory"),
    A("US-A17", "comparative-theories", "Analyse the ways in which cultural theory can be used to explain differences between US and UK parties.", [
        "1 Cultural theory: shared values and history",
        "2 US individualism, religion; UK class politics",
        "2 Structural explanations: federalism, primaries"], theory=False, title="Cultural theory"),
    A("US-A18", "comparative-theories", "Analyse the extent to which rational theory explains the behaviour of legislators in the US and UK.", [
        "1 Rational choice: self-interest, re-election",
        "2 US: constituency focus, pork-barrel; UK: career ambition, whips",
        "2 Structural and cultural factors"], theory=False, title="Rational theory"),
    X("US-X20", "comparative-theories", "Examine the differences between the roles of the head of state in the US and UK.", [
        "1 US President combines head of state and government",
        "2 UK monarch: ceremonial, constitutional monarchy",
        "2 Political accountability and symbolism"], title="Head of state"),
    # ================================================================ 3B.1 Theories of global politics
    X("GP-X10", "global-theories", "Examine the differences between realist and liberal views of international organisations.", [
        "1 Realism: IGOs reflect great power interests",
        "2 Liberalism: IGOs promote cooperation and peace",
        "2 Examples: UN Security Council veto, WTO"], title="Theories and IGOs"),
    X("GP-X11", "global-theories", "Examine the ways in which realists and liberals differ over the causes of conflict.", [
        "1 Realism: anarchy, security dilemma, balance of power",
        "2 Liberalism: lack of democracy and trade; democratic peace theory",
        "2 Examples: Russia-Ukraine"], title="Causes of conflict"),
    A("GP-A10", "global-theories", "Analyse the ways in which realism and liberalism explain international order.", [
        "1 Realism: balance of power, hegemonic stability",
        "2 Liberalism: rules-based order, institutions, interdependence",
        "2 Contemporary evidence"], theory=False, title="Order"),
    ES("GP-E10", "global-theories", "Evaluate the extent to which the security dilemma explains global conflict.", [
        "1 Security dilemma (realism)",
        "2 Examples: NATO expansion and Russia, US-China naval build-up",
        "2 Other explanations: ideology, identity, liberal cooperation",
        "3 Judgement"], title="Security dilemma"),
    ES("GP-E11", "global-theories", "Evaluate the view that the world remains an anarchical society.", [
        "1 Anarchy and the society of states (Bull)",
        "2 Anarchical: no world government, wars (Ukraine, Gaza), UN failures",
        "2 Society: norms, institutions, international law",
        "3 Judgement"], d=5, title="Anarchical society"),
    ES("GP-E12", "global-theories", "Evaluate the extent to which liberalism explains the behaviour of states today.", [
        "1 Liberal theory",
        "2 Cooperation: EU, trade agreements, Paris Agreement",
        "2 Realist evidence: tariffs, rearmament, great power competition",
        "3 Judgement"], title="Liberalism today"),
    # ================================================================ 3B.2 Sovereignty and globalisation
    X("GP-X12", "sovereignty-globalisation", "Examine the ways in which economic and cultural globalisation differ.", [
        "1 Economic: trade, TNCs, financial flows",
        "2 Cultural: media, homogenisation, glocalisation",
        "2 Different impacts on states"], title="Types of globalisation"),
    X("GP-X13", "sovereignty-globalisation", "Examine the differences between the hyperglobalist and sceptical views of globalisation.", [
        "1 Hyperglobalists: borderless world",
        "2 Sceptics: states still dominant, regionalisation",
        "2 Evidence for each"], title="Globalisation debate"),
    A("GP-A11", "sovereignty-globalisation", "Analyse the ways in which globalisation has affected human rights and humanitarian intervention.", [
        "1 Globalisation of norms",
        "2 Responsibility to protect; ICC",
        "2 Sovereignty defended by states"], theory=False, title="Globalisation and rights"),
    ES("GP-E13", "sovereignty-globalisation", "Evaluate the extent to which globalisation has reduced inequality.", [
        "1 Globalisation and development",
        "2 Reduced: poverty fall in China and India, emerging economies",
        "2 Increased: within-country inequality, debt",
        "3 Judgement"], title="Globalisation and inequality"),
    ES("GP-E14", "sovereignty-globalisation", "Evaluate the view that globalisation has undermined state sovereignty.", [
        "1 Westphalian sovereignty",
        "2 Undermined: markets, TNCs, IGOs, climate change",
        "2 States reassert control: tariffs, borders, Brexit, China's regulation",
        "3 Judgement"], title="Globalisation and sovereignty"),
    ES("GP-E15", "sovereignty-globalisation", "Evaluate the extent to which globalisation is in retreat.", [
        "1 Deglobalisation and 'slowbalisation'",
        "2 Evidence: trade wars, US tariffs 2025, reshoring, sanctions on Russia",
        "2 Continuing: digital flows, global supply chains, migration",
        "3 Judgement"], title="Deglobalisation"),
    # ================================================================ 3B.3 Global governance: political and economic
    X("GP-X14", "global-governance-econ", "Examine the differences between the roles of the UN Security Council and the UN General Assembly.", [
        "1 Security Council: binding resolutions, P5 veto",
        "2 General Assembly: all members, non-binding",
        "2 Examples of each"], title="UN organs"),
    X("GP-X15", "global-governance-econ", "Examine the ways in which the WTO and G20 differ in their roles in global economic governance.", [
        "1 WTO: rules-based trade, dispute settlement",
        "2 G20: informal forum, crisis coordination (2008)",
        "2 Effectiveness and membership"], title="WTO and G20"),
    A("GP-A12", "global-governance-econ", "Analyse the ways in which the IMF and World Bank address global poverty.", [
        "1 IMF: stability, loans, conditionality",
        "2 World Bank: development projects, poverty reduction",
        "2 Criticisms and theories"], theory=False, title="Poverty"),
    ES("GP-E16", "global-governance-econ", "Evaluate the extent to which NATO remains effective.", [
        "1 NATO's purpose and Article 5",
        "2 Effective: expansion (Finland 2023, Sweden 2024), support to Ukraine, 5% spending pledge 2025",
        "2 Weaknesses: US commitment, burden sharing, internal divisions (Turkey, Hungary)",
        "3 Judgement"], title="NATO"),
    ES("GP-E17", "global-governance-econ", "Evaluate the view that the WTO has failed to promote free trade.", [
        "1 WTO role",
        "2 Failures: Doha Round, Appellate Body paralysis since 2019, tariffs",
        "2 Successes: rules, membership, dispute settlement",
        "3 Judgement"], title="WTO"),
    ES("GP-E18", "global-governance-econ", "Evaluate the extent to which the United Nations has been effective in maintaining peace.", [
        "1 UN peacekeeping and collective security",
        "2 Successes: peacekeeping (Sierra Leone), negotiations",
        "2 Failures: Rwanda 1994, Syria, Ukraine, Gaza; P5 veto",
        "3 Judgement"], title="UN and peace"),
    # ================================================================ 3B.4 Global governance: human rights and environment
    X("GP-X16", "global-governance-hr-env", "Examine the differences between the International Court of Justice and the International Criminal Court.", [
        "1 ICJ: disputes between states (UN organ)",
        "2 ICC: prosecutes individuals (Rome Statute), not all states members",
        "2 Effectiveness: arrest warrants (Putin 2023, Netanyahu 2024)"], title="ICJ and ICC"),
    X("GP-X17", "global-governance-hr-env", "Examine the ways in which the Kyoto Protocol and the Paris Agreement differ.", [
        "1 Kyoto: binding targets for developed states",
        "2 Paris: nationally determined contributions for all",
        "2 Participation and enforcement"], title="Kyoto and Paris"),
    A("GP-A13", "global-governance-hr-env", "Analyse the ways in which realists and liberals view humanitarian intervention.", [
        "1 Liberal: responsibility to protect, human rights",
        "2 Realist: state interest, sovereignty",
        "2 Examples: Libya 2011, Syria"], theory=False, title="Humanitarian intervention"),
    ES("GP-E19", "global-governance-hr-env", "Evaluate the extent to which humanitarian intervention has been successful.", [
        "1 Humanitarian intervention and R2P",
        "2 Successes: Kosovo 1999, Sierra Leone 2000",
        "2 Failures: Libya 2011 aftermath, Iraq 2003, inconsistency",
        "3 Judgement"], title="Intervention"),
    ES("GP-E20", "global-governance-hr-env", "Evaluate the view that state sovereignty is the main obstacle to effective climate governance.", [
        "1 Environmental governance",
        "2 Sovereignty: non-binding commitments, US withdrawal from Paris (2017, 2025)",
        "2 Other obstacles: development needs, economic interests, free-riding",
        "3 Judgement"], title="Climate and sovereignty"),
    ES("GP-E21", "global-governance-hr-env", "Evaluate the extent to which international courts protect human rights.", [
        "1 ICJ, ICC, ECHR",
        "2 Successes: prosecutions (Yugoslavia tribunal), warrants",
        "2 Limits: non-members, enforcement, selectivity",
        "3 Judgement"], title="Courts and human rights"),
    # ================================================================ 3B.5 Power and developments
    X("GP-X18", "power-developments", "Examine the ways in which great powers and emerging powers differ.", [
        "1 Great powers: global reach (US, China, Russia)",
        "2 Emerging powers: BRICS, regional influence (India, Brazil)",
        "2 Military, economic and diplomatic indicators"], title="Great and emerging powers"),
    X("GP-X19", "power-developments", "Examine the differences between democratic and autocratic states in global politics.", [
        "1 Democracies: elections, rights",
        "2 Autocracies: concentrated power (China, Russia)",
        "2 Behaviour in global politics"], title="Democracy and autocracy"),
    A("GP-A14", "power-developments", "Analyse the ways in which soft power is used by states.", [
        "1 Soft power (Nye)",
        "2 Culture, education, aid, diplomacy (Belt and Road)",
        "2 Limits and smart power"], theory=False, title="Soft power"),
    ES("GP-E22", "power-developments", "Evaluate the extent to which the USA is still a global hegemon.", [
        "1 Hegemony",
        "2 US: military spending, dollar, alliances",
        "2 Rise of China, retreat from multilateralism, regional challenges",
        "3 Judgement"], title="US hegemony"),
    ES("GP-E23", "power-developments", "Evaluate the view that hard power is more important than soft power.", [
        "1 Hard and soft power",
        "2 Hard: Ukraine war, sanctions, nuclear deterrence",
        "2 Soft: culture, alliances, legitimacy",
        "3 Judgement"], title="Hard and soft power"),
    ES("GP-E24", "power-developments", "Evaluate the extent to which China is a global superpower.", [
        "1 Superpower criteria",
        "2 Economic size, Belt and Road, military growth",
        "2 Limits: soft power, alliances, demographics",
        "3 Judgement"], title="China"),
    # ================================================================ 3B.6 Regionalism and the EU
    X("GP-X20", "regionalism-eu", "Examine the ways in which economic and security regionalism differ.", [
        "1 Economic: trade blocs (USMCA, ASEAN)",
        "2 Security: NATO, AU",
        "2 Purposes and effects"], title="Forms of regionalism"),
    X("GP-X21", "regionalism-eu", "Examine the differences between supranationalism and intergovernmentalism.", [
        "1 Supranationalism: EU Commission, Court of Justice",
        "2 Intergovernmentalism: unanimity, ASEAN",
        "2 Impact on sovereignty"], title="Supranationalism"),
    A("GP-A15", "regionalism-eu", "Analyse the ways in which the EU acts as a global actor.", [
        "1 Economic: single market, trade deals",
        "2 Political: sanctions, enlargement, climate leadership",
        "2 Limits: defence, unanimity"], theory=False, title="EU global actor"),
    ES("GP-E25", "regionalism-eu", "Evaluate the extent to which the EU is a significant global actor.", [
        "1 EU powers",
        "2 Trade, regulation (Brussels effect), climate leadership, sanctions on Russia",
        "2 Limits: military, divisions, Brexit",
        "3 Judgement"], title="EU significance"),
    ES("GP-E26", "regionalism-eu", "Evaluate the view that regionalism threatens state sovereignty.", [
        "1 Regionalism and sovereignty",
        "2 EU: pooled sovereignty, law",
        "2 Intergovernmental regionalism protects states",
        "3 Judgement"], title="Regionalism and sovereignty"),
    ES("GP-E27", "regionalism-eu", "Evaluate the extent to which regional organisations other than the EU are effective.", [
        "1 ASEAN, AU, USMCA",
        "2 Successes: trade, peacekeeping",
        "2 Weaknesses: limited powers, divisions",
        "3 Judgement"], title="Other regional bodies"),
]
