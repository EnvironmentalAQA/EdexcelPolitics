"""9PL0 practice questions: each is one EITHER/OR alternative; gen/mocks.py groups them into Pearson-style questions."""
from gen.model import Q, P

DESC = ["Comprehensive knowledge and understanding; perceptive analysis and highly effective evaluation leading to fully substantiated judgements; "
        "a coherent and sustained argument.",
        "Accurate knowledge and understanding; focused analysis and effective evaluation leading to substantiated judgements; a clear argument.",
        "Mostly accurate knowledge; some analysis and evaluation; judgements partly supported; argument with some structure.",
        "Limited knowledge; simple analysis; evaluation and judgements that are superficial or unsupported.",
        "Isolated knowledge; little or no analysis or evaluation."]


TOPS = {30: (30, 24, 18, 12, 6), 24: (24, 19, 14, 9, 4), 12: (12, 9, 6, 3)}  # top mark of each level, from the 9PL0 mark schemes


def levels(marks):
    tops = TOPS[marks]
    n = len(tops)
    out = []
    for i, hi in enumerate(tops):
        lo = tops[i + 1] + 1 if i < n - 1 else 1
        out.append(f"Level {n - i} ({lo}–{hi}): {DESC[i if n == 5 else [0, 1, 3, 4][i]]}")
    if marks > 12:
        out.append("An answer that does not consider both views in a balanced way cannot go beyond Level 2.")
    return out + ["Note: 0 marks – no rewardable material."]


def E(id, topic, kind, text, content, d=4, title=""):
    marks = int(kind[-2:])
    return Q(id, topic, [P(text, marks, levels(marks) + [f"AO{c[0]}: {c[1:].strip()}" for c in content], d=d, lines=12 if marks >= 24 else 10)], kind=kind, title=title)


SRC = "<i>Source</i><br>"

QUESTIONS = [
    # ================================================================ Paper 1 Section A: UK Politics
    E("UKP-S1", "electoral-systems", "source30", SRC + "Supporters of first past the post argue that it produces strong, stable, single-party governments that voters can "
      "hold to account, and that each MP has a clear link to a constituency. Critics reply that it wastes millions of votes, produces governments elected on "
      "about a third of the vote, and shuts out smaller parties - in 2024 one party won almost two-thirds of the seats on around 34% of the vote. They argue "
      "that proportional systems already used in Scotland, Wales and Northern Ireland show that coalition government can work.<br><br>"
      "Using the source, evaluate the view that first past the post should be replaced for UK general elections.<br>In your response you must compare the "
      "different opinions in the source and consider this view and the alternative to this view in a balanced way.", [
          "1 FPTP features: single-member constituencies, plurality wins; alternatives AMS and STV", "2 Strong government and accountability vs disproportionality (2024 result)",
          "2 Wasted votes, safe seats and electoral deserts; minor parties under-represented", "3 Evidence from devolved bodies: coalitions and stability",
          "3 Substantiated judgement drawn from the source's arguments"], title="Electoral systems source"),
    E("UKP-S2", "democracy", "source30", SRC + "Referendums give citizens a direct say on the most important constitutional questions, such as Scottish independence (2014) "
      "and EU membership (2016). Supporters say they increase legitimacy and participation. Opponents argue that complex issues are reduced to a yes/no choice, "
      "that campaigns can be dominated by misleading claims and well-funded groups, and that referendums undermine parliamentary sovereignty and can divide "
      "the country for years.<br><br>Using the source, evaluate the view that referendums strengthen democracy in the UK.<br>In your response you must compare the "
      "different opinions in the source and consider this view and the alternative to this view in a balanced way.", [
          "1 Direct and representative democracy; use of referendums in the UK", "2 Legitimacy and participation (turnout 84.6% in 2014)",
          "2 Simplification, misinformation and campaign spending", "3 Sovereignty of Parliament and divisive outcomes (Brexit)", "3 Judgement"], title="Referendums source"),
    E("UKP-S3", "voting-media", "source30", SRC + "For much of the twentieth century, social class was the best predictor of how people voted. Today many argue that "
      "class dealignment has transformed voting behaviour: age and education now divide voters more sharply, and party leaders, competence (valence) and the "
      "media campaign matter more. Others insist that class still shapes voting, but in new ways - with many working-class voters moving to parties that "
      "promise to control immigration.<br><br>Using the source, evaluate the view that social class no longer determines voting behaviour.<br>In your response you "
      "must compare the different opinions in the source and consider this view and the alternative to this view in a balanced way.", [
          "1 Class alignment and dealignment; partisan dealignment", "2 Age and education divides (2017, 2019, 2024 elections)",
          "2 Valence, leaders and media influence", "3 Class realignment rather than dealignment", "3 Judgement"], title="Voting behaviour source"),
    E("UKP-E1", "democracy", "essay30", "Evaluate the extent to which pressure groups enhance democracy in the UK.<br>You must consider this view and the alternative "
      "to this view in a balanced way.", [
          "1 Types of pressure group (insider/outsider, sectional/cause) and methods", "2 Participation, representation of minorities, expertise and scrutiny",
          "2 Elitism: wealthy groups and corporate lobbying; unequal access", "3 Examples (BMA, Greenpeace, Just Stop Oil) and successes/failures", "3 Judgement"], title="Pressure groups"),
    E("UKP-E2", "parties", "essay30", "Evaluate the view that the UK now has a multi-party system.<br>You must consider this view and the alternative to this view in a "
      "balanced way.", [
          "1 Party system types: two-party, multi-party, dominant-party", "2 Rising vote share of minor parties (SNP, Lib Dems, Reform, Greens)",
          "2 FPTP keeps Westminster largely two-party in seats and government", "3 Devolved assemblies are multi-party", "3 Judgement"], title="Party system"),
    E("UKP-E3", "voting-media", "essay30", "Evaluate the extent to which the media determine the outcome of general elections.<br>You must consider this view and the "
      "alternative to this view in a balanced way.", [
          "1 Press, broadcasting, social media and opinion polls", "2 'It was the Sun wot won it' (1992); framing of leaders",
          "2 Other factors: economy, valence, party unity, campaigns", "3 Social media echo chambers; decline of print", "3 Judgement"], title="Media and elections"),
    E("UKP-E4", "electoral-systems", "essay30", "Evaluate the view that the additional member system is the best electoral system used in the UK.<br>You must consider "
      "this view and the alternative to this view in a balanced way.", [
          "1 AMS (Scotland, Wales until 2026); STV (Northern Ireland); SV (former mayors); FPTP", "2 AMS combines constituency link with proportionality",
          "2 Two classes of representative; parties control lists", "3 STV more proportional and voter choice", "3 Judgement"], title="AMS"),
    # ================================================================ Paper 1 Section B: core ideas
    E("CI-L1", "liberalism", "essay24", "To what extent do liberals agree about the role of the state?<br>You must use appropriate thinkers you have studied to support "
      "your answer and consider any differing views in a balanced way.", [
          "1 Classical liberals: minimal state, negative freedom (Locke, Mill's harm principle)", "1 Modern liberals: enabling state, positive freedom (Rawls, Friedan)",
          "2 Agreement on liberal democracy, rights and constitutional limits", "3 Judgement on the extent of disagreement"], title="Liberalism and the state"),
    E("CI-L2", "liberalism", "essay24", "To what extent is liberalism committed to equality?<br>You must use appropriate thinkers you have studied to support your answer "
      "and consider any differing views in a balanced way.", [
          "1 Foundational and formal equality (Locke, Wollstonecraft)", "1 Equality of opportunity and social justice (Rawls' veil of ignorance)",
          "2 Rejection of equality of outcome; meritocracy", "3 Judgement"], title="Liberalism and equality"),
    E("CI-C1", "conservatism", "essay24", "To what extent is the New Right consistent with traditional conservatism?<br>You must use appropriate thinkers you have studied "
      "to support your answer and consider any differing views in a balanced way.", [
          "1 Traditional conservatism: tradition, organic society, pragmatism, paternalism (Burke, Oakeshott)", "1 New Right: neo-liberal free markets and neo-conservative authority (Rand, Nozick)",
          "2 Tensions: libertarian individualism vs organic society", "3 Judgement"], title="New Right"),
    E("CI-C2", "conservatism", "essay24", "To what extent do conservatives agree about human nature?<br>You must use appropriate thinkers you have studied to support your "
      "answer and consider any differing views in a balanced way.", [
          "1 Human imperfection: psychological, moral, intellectual (Hobbes, Burke, Oakeshott)", "1 New Right: rational, self-interested individuals (Rand, Nozick)",
          "2 Implications for the state and order", "3 Judgement"], title="Human nature"),
    E("CI-S1", "socialism", "essay24", "To what extent do socialists agree about the economy?<br>You must use appropriate thinkers you have studied to support your answer "
      "and consider any differing views in a balanced way.", [
          "1 Revolutionary socialism: common ownership (Marx and Engels, Luxemburg)", "1 Social democracy: mixed economy, Keynesianism (Crosland)",
          "2 Third Way: accepts the market (Giddens); Webb's gradualism", "3 Judgement"], title="Socialism and the economy"),
    E("CI-S2", "socialism", "essay24", "To what extent is socialism defined by its view of social class?<br>You must use appropriate thinkers you have studied to support "
      "your answer and consider any differing views in a balanced way.", [
          "1 Class conflict and revolution (Marx and Engels, Luxemburg)", "1 Social democrats see class as reducible (Crosland); Third Way downplays class (Giddens)",
          "2 Other core ideas: common humanity, collectivism, equality", "3 Judgement"], title="Social class"),
    # ================================================================ Paper 2 Section A: UK Government
    E("UKG-S1", "constitution", "source30", SRC + "Some argue that the UK constitution is a strength because it is flexible: it has adapted through devolution, the Human "
      "Rights Act and the creation of the Supreme Court without the need for a lengthy amendment process. Others argue that it is dangerously unclear: a "
      "government with a large majority can change fundamental rules by ordinary Act of Parliament, conventions are easily ignored, and citizens' rights are "
      "less secure than in countries with codified constitutions.<br><br>Using the source, evaluate the view that the UK needs a codified constitution.<br>In your "
      "response you must compare the different opinions in the source and consider this view and the alternative to this view in a balanced way.", [
          "1 Sources and features of the UK constitution; reforms since 1997", "2 Flexibility and evolution vs uncertainty", "2 Elective dictatorship and rights protection",
          "3 Examples: prorogation 2019, Rwanda legislation", "3 Judgement"], title="Codification source"),
    E("UKG-S2", "parliament", "source30", SRC + "Select committees have become far more effective since their chairs were elected by MPs in 2010. Their reports "
      "attract wide media coverage and ministers are questioned in detail. Yet the government still controls the Commons timetable through its majority, "
      "most backbench rebellions fail, and Prime Minister's Questions is often more theatre than scrutiny.<br><br>Using the source, evaluate the view that "
      "Parliament is effective in holding the government to account.<br>In your response you must compare the different opinions in the source and consider "
      "this view and the alternative to this view in a balanced way.", [
          "1 Scrutiny methods: select committees, PMQs, debates, opposition days, Lords", "2 Wright reforms and committee successes",
          "2 Executive dominance through majority and whips", "3 Examples of rebellions and Lords defeats", "3 Judgement"], title="Scrutiny source"),
    E("UKG-S3", "relations", "source30", SRC + "The Supreme Court has shown it is willing to rule against the government, as in the 2019 prorogation case. Supporters "
      "say this proves the judiciary is independent and protects the rule of law. Critics argue that judges are being drawn into political questions, that "
      "they are unelected, and that Parliament can simply legislate to reverse their decisions.<br><br>Using the source, evaluate the view that the Supreme "
      "Court has become too political.<br>In your response you must compare the different opinions in the source and consider this view and the "
      "alternative to this view in a balanced way.", [
          "1 Role and independence of the Supreme Court; judicial review", "2 Miller I and II; Rwanda ruling", "2 Parliamentary sovereignty limits the court",
          "3 Appointments process and neutrality", "3 Judgement"], title="Supreme Court source"),
    E("UKG-E1", "pm-executive", "essay30", "Evaluate the view that the Prime Minister has become more presidential.<br>You must consider this view and the alternative to "
      "this view in a balanced way.", [
          "1 Sources of prime-ministerial power: patronage, majority, media", "2 Spatial leadership, media focus and policy dominance (Blair, Johnson)",
          "2 Limits: cabinet, party, Parliament, events (Truss, May)", "3 Comparison with US president", "3 Judgement"], title="Presidential PM"),
    E("UKG-E2", "parliament", "essay30", "Evaluate the extent to which the House of Lords is an effective chamber.<br>You must consider this view and the alternative to "
      "this view in a balanced way.", [
          "1 Composition and powers; Parliament Acts; Salisbury Convention", "2 Expertise, revising legislation, defeats of the government",
          "2 Unelected, lacks legitimacy, size", "3 Reform debates", "3 Judgement"], title="House of Lords"),
    E("UKG-E3", "constitution", "essay30", "Evaluate the view that devolution has been a success.<br>You must consider this view and the alternative to this view in a "
      "balanced way.", [
          "1 Devolved powers in Scotland, Wales, Northern Ireland and English regions", "2 Distinct policies, closer government, reduced separatism?",
          "2 Asymmetry, the West Lothian question, Northern Ireland suspensions, independence demands", "3 Judgement"], title="Devolution"),
    E("UKG-E4", "pm-executive", "essay30", "Evaluate the extent to which individual ministerial responsibility still operates in the UK.<br>You must consider this view "
      "and the alternative to this view in a balanced way.", [
          "1 Convention: ministers accountable for their department and personal conduct", "2 Resignations (e.g. Amber Rudd 2018, Matt Hancock 2021)",
          "2 Ministers who survived scandals; PM protects allies", "3 Role of Ministerial Code and media", "3 Judgement"], title="Ministerial responsibility"),
    # ================================================================ Paper 2 Section B: optional ideas (two each)
    E("OI-A1", "anarchism", "essay24", "To what extent do anarchists agree about the economy?<br>You must use appropriate thinkers you have studied to support your answer "
      "and consider any differing views in a balanced way.", ["1 Collectivist anarchism: mutualism (Proudhon), collectivism (Bakunin), communism (Kropotkin)",
                                                             "1 Individualist anarchism: egoism (Stirner), anarcho-capitalism", "2 Shared rejection of the state", "3 Judgement"], title="Anarchism and the economy"),
    E("OI-A2", "anarchism", "essay24", "To what extent is anarchism a utopian ideology?<br>You must use appropriate thinkers you have studied to support your answer "
      "and consider any differing views in a balanced way.", ["1 Utopianism: optimistic view of human nature (Kropotkin's mutual aid)", "1 Goldman and Bakunin on revolution",
                                                             "2 Stirner's egoism less utopian", "3 Judgement"], title="Utopianism"),
    E("OI-E1", "ecologism", "essay24", "To what extent do ecologists agree about the relationship between humans and nature?<br>You must use appropriate thinkers you "
      "have studied to support your answer and consider any differing views in a balanced way.", ["1 Deep ecology: ecocentrism (Naess, Leopold)",
                                                                                                    "1 Shallow ecology: anthropocentric, sustainability (Carson, Schumacher)",
                                                                                                    "2 Social ecology (Bookchin)", "3 Judgement"], title="Humans and nature"),
    E("OI-E2", "ecologism", "essay24", "To what extent is ecologism opposed to economic growth?<br>You must use appropriate thinkers you have studied to support your "
      "answer and consider any differing views in a balanced way.", ["1 Post-industrialism and 'small is beautiful' (Schumacher)", "1 Deep ecologists reject growth",
                                                                     "2 Shallow ecologists accept sustainable growth", "3 Judgement"], title="Growth"),
    E("OI-F1", "feminism", "essay24", "To what extent do feminists agree on the causes of gender inequality?<br>You must use appropriate thinkers you have studied to "
      "support your answer and consider any differing views in a balanced way.", ["1 Liberal: unequal rights and opportunities (Gilman, Friedan)",
                                                                                  "1 Socialist: capitalism (Rowbotham); radical: patriarchy (Millett)", "2 Post-modern: intersectionality (hooks)", "3 Judgement"], title="Causes of inequality"),
    E("OI-F2", "feminism", "essay24", "To what extent do feminists agree that 'the personal is political'?<br>You must use appropriate thinkers you have studied to support "
      "your answer and consider any differing views in a balanced way.", ["1 Radical feminists: patriarchy in private life (Millett, de Beauvoir)",
                                                                         "1 Liberal feminists focus on the public sphere", "2 Socialist and post-modern views", "3 Judgement"], title="The personal is political"),
    E("OI-M1", "multiculturalism", "essay24", "To what extent do multiculturalists agree about minority rights?<br>You must use appropriate thinkers you have studied to "
      "support your answer and consider any differing views in a balanced way.", ["1 Liberal multiculturalism: limited, within liberal values (Kymlicka)",
                                                                                 "1 Pluralist multiculturalism: deep diversity (Parekh)", "2 Cosmopolitan view and conservative critique", "3 Judgement"], title="Minority rights"),
    E("OI-M2", "multiculturalism", "essay24", "To what extent is multiculturalism compatible with liberalism?<br>You must use appropriate thinkers you have studied to "
      "support your answer and consider any differing views in a balanced way.", ["1 Liberal multiculturalism and tolerance (Kymlicka)", "1 Politics of recognition (Taylor)",
                                                                                 "2 Pluralist challenge to liberal universalism (Parekh); Modood", "3 Judgement"], title="Multiculturalism and liberalism"),
    E("OI-N1", "nationalism", "essay24", "To what extent are all nationalists committed to self-determination?<br>You must use appropriate thinkers you have studied to "
      "support your answer and consider any differing views in a balanced way.", ["1 Liberal nationalism: self-determination for all (Mazzini, Rousseau)",
                                                                                  "1 Anti-colonial nationalism (Garvey)", "2 Expansionist and conservative nationalism (Maurras)", "3 Judgement"], title="Self-determination"),
    E("OI-N2", "nationalism", "essay24", "To what extent is nationalism a progressive ideology?<br>You must use appropriate thinkers you have studied to support your answer "
      "and consider any differing views in a balanced way.", ["1 Liberal and anti-colonial nationalism as progressive", "1 Conservative and expansionist nationalism (Maurras)",
                                                             "2 Herder's cultural nationalism", "3 Judgement"], title="Progressive nationalism"),
    # ================================================================ Paper 3A: USA
    E("US-X1", "us-constitution", "examine12", "Examine the differences between the US Constitution and the UK constitution.", [
        "1 Codified and entrenched (US) vs uncodified and flexible (UK)", "2 Separation of powers vs fusion; federalism vs devolution", "2 Amendment process vs Act of Parliament"], d=3, title="Constitutions"),
    E("US-X2", "us-democracy", "examine12", "Examine the differences between the roles of interest groups in the US and the UK.", [
        "1 Interest groups and lobbying in both", "2 Greater access points in the US (Congress, courts, states); PACs and super PACs", "2 UK more centralised; insider status"], d=3, title="Interest groups"),
    E("US-X3", "us-supreme-court", "examine12", "Examine the similarities between the US Supreme Court and the UK Supreme Court.", [
        "1 Both final courts of appeal; judicial independence", "2 Both uphold the rule of law and rights", "2 Differences in power to strike down legislation"], d=3, title="Supreme Courts"),
    E("US-A1", "us-congress", "analyse12", "Analyse the differences between the legislative powers of Congress and the UK Parliament.", [
        "1 Congress: co-equal, separation of powers; filibuster; committees", "2 UK Parliament dominated by the executive with a majority",
        "2 Explain using structural and cultural theories"], d=4, title="Legislatures"),
    E("US-A2", "comparative-theories", "analyse12", "Analyse the extent to which rational, cultural and structural theories explain differences in how the executive "
      "is held to account in the US and the UK.", ["1 Accountability mechanisms in both", "2 Structural: constitution and separation of powers",
                                                   "2 Rational and cultural: incentives and political culture"], d=4, title="Comparative theories"),
    E("US-E1", "us-presidency", "essay30", "Evaluate the extent to which the US President is constrained by Congress.<br>You must consider this view and the alternative to "
      "this view in a balanced way.", ["1 Formal powers and checks", "2 Congressional checks: veto override, Senate confirmation, budget, impeachment",
                                       "2 Presidential workarounds: executive orders, emergency powers", "3 Divided government and gridlock", "3 Judgement"], title="President and Congress"),
    E("US-E2", "us-supreme-court", "essay30", "Evaluate the view that the US Supreme Court is a political rather than a judicial body.<br>You must consider this view and "
      "the alternative to this view in a balanced way.", ["1 Judicial review; appointments process", "2 Partisan confirmations and ideological rulings (Dobbs 2022)",
                                                          "2 Bound by law and precedent; independent tenure", "3 Judgement"], title="Political court"),
    E("US-E3", "us-constitution", "essay30", "Evaluate the extent to which federalism remains a strong principle in the USA.<br>You must consider this view and the "
      "alternative to this view in a balanced way.", ["1 Federalism in the Constitution (Tenth Amendment)", "2 Growth of federal power (New Deal, Obamacare)",
                                                      "2 States' rights in practice (abortion after Dobbs, marijuana)", "3 Judgement"], title="Federalism"),
    E("US-E4", "us-democracy", "essay30", "Evaluate the view that the Electoral College should be abolished.<br>You must consider this view and the alternative to this "
      "view in a balanced way.", ["1 How the Electoral College works", "2 Winner without the popular vote (2000, 2016); swing-state focus",
                                  "2 Protects small states and federalism", "3 Judgement"], title="Electoral College"),
    # ================================================================ Paper 3B: Global
    E("GP-X1", "global-theories", "examine12", "Examine the differences between realist and liberal views of human nature.", [
        "1 Realism: selfish, power-seeking (Hobbesian)", "2 Liberalism: rational, capable of co-operation", "2 Implications for state behaviour"], d=3, title="Human nature"),
    E("GP-X2", "global-governance-econ", "examine12", "Examine the similarities between the roles of the IMF and the World Bank.", [
        "1 Bretton Woods institutions", "2 Both lend with conditions; promote development and stability", "2 Both criticised for Western dominance"], d=3, title="IMF and World Bank"),
    E("GP-X3", "power-developments", "examine12", "Examine the differences between hard power and soft power.", [
        "1 Hard power: military and economic coercion", "2 Soft power: attraction and culture (Nye)", "2 Examples: sanctions vs cultural influence"], d=3, title="Power"),
    E("GP-A1", "regionalism-eu", "analyse12", "Analyse the differences between the EU and other regional organisations.", [
        "1 EU supranationalism vs intergovernmental bodies (ASEAN, AU)", "2 Single market and currency; common institutions", "2 Explain with realist and liberal theories"], d=4, title="Regionalism"),
    E("GP-A2", "sovereignty-globalisation", "analyse12", "Analyse the ways in which globalisation has affected state sovereignty.", [
        "1 Economic, cultural and political globalisation", "2 Erosion through markets, IGOs and TNCs", "2 States remain key actors; theoretical explanations"], d=4, title="Sovereignty"),
    E("GP-E1", "global-governance-hr-env", "essay30", "Evaluate the extent to which global environmental governance has been effective.<br>You must consider this view and "
      "the alternative to this view in a balanced way.", ["1 UNFCCC, Kyoto, Paris, COP process", "2 Agreements reached and targets set",
                                                          "2 Non-binding commitments, free-riders, emissions still rising", "3 Realist and liberal explanations", "3 Judgement"], title="Environmental governance"),
    E("GP-E2", "global-governance-econ", "essay30", "Evaluate the view that the UN Security Council is no longer fit for purpose.<br>You must consider this view and the "
      "alternative to this view in a balanced way.", ["1 Structure: P5 and veto", "2 Deadlock over Syria and Ukraine",
                                                      "2 Successes: peacekeeping, sanctions", "3 Reform proposals", "3 Judgement"], title="Security Council"),
    E("GP-E3", "power-developments", "essay30", "Evaluate the extent to which the world is now multipolar.<br>You must consider this view and the alternative to this view "
      "in a balanced way.", ["1 Polarity concepts", "2 Rise of China and other powers; regional powers",
                             "2 US military and economic dominance remains", "3 Bipolar US-China rivalry?", "3 Judgement"], title="Polarity"),
    E("GP-E4", "global-theories", "essay30", "Evaluate the view that realism better explains global politics than liberalism.<br>You must consider this view and the "
      "alternative to this view in a balanced way.", ["1 Core ideas of realism and liberalism", "2 Realism: power politics, security dilemma (Ukraine war)",
                                                      "2 Liberalism: interdependence, institutions, democratic peace", "3 Judgement"], title="Realism and liberalism"),
]
