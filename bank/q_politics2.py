"""9PL0 practice questions, set 2: Papers 1 and 2 (UK Politics, core ideas, UK Government, optional ideas).
Same format as q_politics.py: each question is one EITHER/OR alternative; mark schemes are Pearson levels + AO content."""
from bank.q_politics import E, SRC

BAL = "<br>In your response you must compare the different opinions in the source and consider this view and the alternative to this view in a balanced way."
ESS = "<br>You must consider this view and the alternative to this view in a balanced way."
THK = "<br>You must use appropriate thinkers you have studied to support your answer and consider any differing views in a balanced way."


def S(id, topic, source, view, content, d=4, title=""):
    return E(id, topic, "source30", SRC + source + "<br><br>Using the source, evaluate the view that " + view + BAL, content + ["3 Substantiated judgement drawn from the source's arguments"], d=d, title=title)


def ES(id, topic, question, content, d=4, title=""):
    return E(id, topic, "essay30", question + ESS, content + ["3 Sustained, substantiated judgement"], d=d, title=title)


def ID(id, topic, question, content, d=4, title=""):
    return E(id, topic, "essay24", question + THK, content + ["3 Judgement weighing agreement against disagreement"], d=d, title=title)


QUESTIONS = [
    # ================================================================ 1.1 Democracy and participation
    S("UKP-S10", "democracy", "Turnout at the 2024 general election fell to about 60%, one of the lowest since 1918. Some argue that the UK faces a "
      "participation crisis: party membership is a fraction of what it was in the 1950s, young people vote far less than the old, and trust in politicians "
      "is at record lows. Others say that participation has changed rather than declined. Millions sign e-petitions, join campaigns online and support "
      "pressure groups, and turnout in the 2014 Scottish referendum showed that people vote when they believe the result matters.",
      "there is a participation crisis in the UK.", [
          "1 Forms of participation: voting, party membership, pressure groups, e-petitions, protest",
          "2 Falling turnout (2001 59%, 2024 c.60%), age gap in turnout, low party membership and trust",
          "2 New forms: e-petitions (100,000 signatures for a Commons debate), digital campaigns, high referendum turnout (84.6% in 2014)",
          "3 Whether changing forms of participation strengthen or weaken representative democracy"], d=3, title="Participation crisis"),
    S("UKP-S11", "democracy", "Pressure groups are often praised as a vital part of a healthy democracy. They give a voice to minorities, educate the public, "
      "and allow citizens to participate between elections - campaigns such as the Snowdrop campaign on handguns and Marcus Rashford's free school meals "
      "campaign changed government policy. Critics argue that the most powerful groups are those with money and insider access. Business groups, wealthy "
      "donors and professional lobbyists shape laws behind closed doors, while groups that use direct action can disrupt the lives of others.",
      "pressure groups enhance democracy in the UK.", [
          "1 Types of pressure group: insider/outsider, cause/sectional; methods and access points",
          "2 Pluralism: representation, participation, education, successes (Snowdrop, free school meals 2020)",
          "2 Elitism: inequality of resources, corporate lobbying, revolving door, think tanks; direct action (Just Stop Oil, Palestine Action proscription 2025)",
          "3 Whether influence reflects public support or wealth and access"], title="Pressure groups and democracy"),
    ES("UKP-E10", "democracy", "Evaluate the extent to which rights are well protected in the UK.", [
        "1 Sources of rights: common law, statute (Human Rights Act 1998, Equality Act 2010), conventions",
        "2 Protections: courts' declarations of incompatibility, judicial review, campaigns by groups such as Liberty",
        "2 Weaknesses: parliamentary sovereignty, Public Order Act 2023, Illegal Migration Act 2023, Rwanda Act 2024",
        "3 Comparison of collective and individual rights; balance between security and liberty"], title="Rights in the UK"),
    ES("UKP-E11", "democracy", "Evaluate the view that the UK should introduce compulsory voting.", [
        "1 Compulsory voting and how it operates elsewhere (Australia)",
        "2 For: higher and more equal turnout, greater legitimacy, parties appeal to all voters",
        "2 Against: infringes liberty, uninformed or random votes, does not address causes of disengagement",
        "3 Alternatives: votes at 16, automatic registration, online voting"], d=3, title="Compulsory voting"),
    ES("UKP-E12", "democracy", "Evaluate the extent to which the UK can be described as a genuine representative democracy.", [
        "1 Features of representative democracy: free and fair elections, accountability, pluralism",
        "2 Strengths: regular elections, peaceful transfer of power (2024), free media and pressure groups",
        "2 Weaknesses: unelected Lords, FPTP distortion, low turnout, unequal influence of wealth",
        "3 Comparison with direct democracy; extent of the democratic deficit"], title="Representative democracy"),
    ES("UKP-E13", "democracy", "Evaluate the view that the voting age should be lowered to 16 for all UK elections.", [
        "1 Current franchise: 18 for Westminster; 16 in Scottish and Welsh elections; the government's 2025 commitment to votes at 16",
        "2 For: tax and responsibilities, citizenship education, Scottish experience of engagement",
        "2 Against: maturity, low youth turnout, partisan motives",
        "3 Effect on participation and legitimacy"], d=3, title="Votes at 16"),
    # ================================================================ 1.2 Political parties
    S("UKP-S12", "parties", "Since the 1940s British politics has been dominated by the Conservative and Labour parties. Some argue that the UK is still "
      "essentially a two-party system: only Labour or the Conservatives have formed governments, and first past the post rewards the two biggest parties. "
      "Others argue that the 2024 election showed a fragmented, multiparty system. The two main parties won under 58% of the vote between them; Reform UK "
      "won over four million votes, the Liberal Democrats won 72 seats and the Greens won four; nationalist parties dominate politics in parts of the UK.",
      "the UK still has a two-party system.", [
          "1 Party systems: two-party, dominant-party, multiparty",
          "2 Seats and government: only Labour/Conservative governments; FPTP's effect",
          "2 Votes and fragmentation: combined two-party vote share below 60% in 2024; Reform UK, Greens, Lib Dems, SNP; multiparty devolved systems",
          "3 Distinguish votes, seats and government formation"], title="Two-party system"),
    S("UKP-S13", "parties", "Political parties need money to campaign, but how they are funded is controversial. Large donations from wealthy individuals, "
      "businesses and trade unions raise fears that donors buy influence, peerages or access to ministers. Some argue that state funding of parties would "
      "remove this problem and create a fairer contest. Opponents reply that taxpayers should not be forced to fund parties they oppose, that state funding "
      "would protect established parties, and that existing rules, such as the requirement to declare donations over a set threshold, already provide transparency.",
      "parties in the UK should be funded by the state.", [
          "1 Current funding: membership, donations, unions, Short money and Cranborne money; the Political Parties, Elections and Referendums Act 2000",
          "2 For state funding: equality, reduced corruption and 'cash for honours' concerns",
          "2 Against: taxpayer objection, entrenchment of big parties, loss of link with members",
          "3 Weighing transparency rules against reform"], title="Party funding"),
    ES("UKP-E14", "parties", "Evaluate the extent to which the Labour Party remains committed to its traditional socialist values.", [
        "1 Origins: trade unions, Clause IV (1918), Attlee's nationalisation and welfare state",
        "2 Continuity: workers' rights (Employment Rights Act 2025), public ownership of rail (Great British Railways), NHS",
        "2 Change: New Labour, Clause IV rewritten 1995, Starmer's fiscal rules and acceptance of markets; two-child limit debates",
        "3 Factions: Corbyn era versus Starmer leadership"], title="Labour and socialism"),
    ES("UKP-E15", "parties", "Evaluate the extent to which the Conservative Party is still a one-nation party.", [
        "1 One-nation tradition (Disraeli, Macmillan); New Right (Thatcher)",
        "2 One-nation elements: 'levelling up', NHS spending, Cameron's social liberalism",
        "2 New Right and national-populist elements: tax cuts (Truss 2022), immigration, scepticism of net zero, competition from Reform UK",
        "3 Divisions after the 2024 defeat"], title="Conservative one-nation"),
    ES("UKP-E16", "parties", "Evaluate the view that minor parties have little influence in UK politics.", [
        "1 Types of minor party: nationalist (SNP, Plaid Cymru), single-issue/populist (UKIP, Reform UK), Greens",
        "2 Limited influence: few seats under FPTP; rarely in government at Westminster",
        "2 Real influence: UKIP and the 2016 referendum; Reform UK's agenda-setting; SNP and Plaid in devolved government; Lib Dems in coalition 2010–15",
        "3 Influence on major parties' policies versus power in office"], title="Minor parties"),
    ES("UKP-E17", "parties", "Evaluate the view that the Liberal Democrats are now a centre-left party.", [
        "1 Origins in Liberals and SDP; liberal values",
        "2 Centre-left: public services, care, environment, EU membership, electoral reform",
        "2 Not centre-left: coalition with Conservatives 2010–15, tuition fees, economic liberalism (Orange Book)",
        "3 2024 campaign and appeal to former Conservative voters"], d=3, title="Liberal Democrats"),
    # ================================================================ 1.3 Electoral systems
    S("UKP-S14", "electoral-systems", "The additional member system, used for the Scottish Parliament and (until the 2026 election) for the Senedd, was designed to combine the "
      "constituency link with a fairer result. Supporters say it has produced more representative bodies, more women and smaller parties, and governments "
      "that must build consensus. Critics say it creates two classes of representative, gives party leaders control over list candidates, and still produced "
      "an SNP majority in 2011. Wales has now replaced it with a closed-list system.",
      "AMS has been a success in the UK.", [
          "1 Features of AMS: constituency and regional list votes, d'Hondt top-up",
          "2 Proportionality, smaller parties represented, coalition and minority government (Scotland 2007, 2011 majority)",
          "2 Two classes of members, party control of lists, near-majorities; Wales's move to closed lists (2026)",
          "3 Comparison with FPTP"], title="AMS"),
    S("UKP-S15", "electoral-systems", "The single transferable vote is used in Northern Ireland and for Scottish local elections. Its supporters argue "
      "that it is the fairest system: voters rank candidates, few votes are wasted, and voters can choose between candidates of the same party. In Northern "
      "Ireland it has helped to share power between communities. Its critics argue that it is complicated, that counts are slow, that large multi-member "
      "constituencies weaken the link between an MP and an area, and that it would almost always produce coalition government at Westminster.",
      "STV would be the best electoral system for Westminster.", [
          "1 How STV works: multi-member constituencies, quota (Droop), transfers",
          "2 Proportionality and voter choice; Northern Ireland and Scottish local government",
          "2 Complexity, weakened constituency link, coalition government",
          "3 Compare with FPTP and AMS"], title="STV"),
    ES("UKP-E18", "electoral-systems", "Evaluate the extent to which first past the post produces strong and stable government.", [
        "1 Features of FPTP; manufactured majorities",
        "2 Majorities: 1997, 2019, 2024 (Labour 411 seats on 33.7%)",
        "2 Hung parliaments: 2010 coalition, 2017 confidence-and-supply; instability despite majorities (2019–24, three prime ministers)",
        "3 Whether stability depends on the system or on party unity"], title="FPTP and stable government"),
    ES("UKP-E19", "electoral-systems", "Evaluate the view that different electoral systems in the UK have had a significant impact on party representation.", [
        "1 FPTP, AMS, STV and supplementary vote (mayors until 2023)",
        "2 Under FPTP minor parties under-represented (Reform UK 14% of votes, 5 seats in 2024)",
        "2 AMS and STV boost Greens and small parties; but SNP dominance in Scotland",
        "3 Other factors: geography of support, party strategy"], title="Systems and representation"),
    ES("UKP-E20", "electoral-systems", "Evaluate the extent to which referendums should be used more often in the UK.", [
        "1 Referendums held: 1975, 2011 AV, 2014, 2016; devolution votes",
        "2 For: legitimacy, settling constitutional questions, participation",
        "2 Against: complexity, misinformation, tyranny of the majority, undermines representative democracy",
        "3 Whether frequency or design is the problem"], d=3, title="Use of referendums"),
    ES("UKP-E21", "electoral-systems", "Evaluate the view that the case for electoral reform at Westminster is now overwhelming.", [
        "1 Disproportionality of 2024: lowest winning vote share for a majority",
        "2 Case for reform: wasted votes, safe seats, voter choice, public support for PR in polls",
        "2 Case against: 2011 AV referendum rejected 68–32%, strong government, constituency link",
        "3 Political will of the governing party"], d=4, title="Electoral reform"),
    # ================================================================ 1.4 Voting behaviour and the media
    S("UKP-S16", "voting-media", "Newspapers once claimed to decide elections - 'It's The Sun wot won it' in 1992. Today print circulation has collapsed "
      "and voters get much of their news from television and social media. Some argue that social media is now the most powerful influence on voting, with "
      "parties spending millions on targeted adverts and young voters getting news from TikTok. Others argue that the media mostly reinforces existing views, "
      "that broadcasters are required to be impartial, and that the economy and leadership matter far more.",
      "the media determines the outcome of general elections.", [
          "1 Print, broadcast and social media; impartiality rules (Ofcom)",
          "2 Influence: agenda-setting, 1992 and 1997 Sun endorsements, targeted social media advertising",
          "2 Limits: reinforcement theory, decline of print, 2017 when the press opposed Corbyn yet Labour gained",
          "3 Media versus valence, economy and leadership"], title="Media and elections"),
    S("UKP-S17", "voting-media", "Opinion polls are reported daily during election campaigns. Some argue that they distort democracy: they can create "
      "bandwagon effects, encourage tactical voting and influence the campaign agenda, and they have sometimes been badly wrong, as in 1992 and 2015. Some "
      "countries ban polls in the days before voting. Others argue that polls give voters useful information, help them vote tactically to keep out a party "
      "they dislike, and that banning them would be an attack on free speech.",
      "opinion polls should be banned in the run-up to elections.", [
          "1 Role of opinion polls in campaigns",
          "2 Bandwagon/boomerang effects, tactical voting, polling errors (1992, 2015, 2017)",
          "2 Free speech, information for voters, MRP accuracy; bans elsewhere (France)",
          "3 Judgement"], d=3, title="Opinion polls"),
    ES("UKP-E22", "voting-media", "Evaluate the view that age is now the most important factor in explaining voting behaviour.", [
        "1 Social factors: class, age, ethnicity, region, education",
        "2 Age gap: 2017 and 2019 elections; young voters to Labour, Greens; older voters Conservative/Reform UK",
        "2 Other factors: education, region (Scotland, 'red wall'), valence and leaders; 2024 age gap narrower",
        "3 Interaction of factors"], title="Age and voting"),
    ES("UKP-E23", "voting-media", "Evaluate the extent to which the 1997 general election was won because of Tony Blair's leadership.", [
        "1 Result: Labour landslide (418 seats)",
        "2 Leadership: Blair's appeal, New Labour rebranding, media support",
        "2 Other factors: Black Wednesday 1992, Conservative sleaze and divisions, tactical voting",
        "3 Comparison with 1979 or 2024"], title="1997 election"),
    ES("UKP-E24", "voting-media", "Evaluate the extent to which election campaigns make a difference to the result.", [
        "1 Campaign elements: manifestos, debates, ground war, digital campaigns",
        "2 Campaigns that mattered: 2017 (Conservative lead collapsed), 1992",
        "2 Campaigns that changed little: 1997, 2024 (Labour's poll lead held); long-term factors dominate",
        "3 Judgement"], d=4, title="Campaigns"),
    ES("UKP-E25", "voting-media", "Evaluate the view that valence is the most important factor in explaining voting behaviour.", [
        "1 Valence: perceived competence, leadership, trust",
        "2 Examples: 1997, 2010, 2024 (Conservative loss of reputation after 'partygate' and the 2022 mini-budget)",
        "2 Social factors and issue voting (Brexit in 2019); regional and national identity",
        "3 Judgement"], title="Valence"),
    # ================================================================ C.1 Liberalism
    ID("CI-L10", "liberalism", "To what extent do liberals agree about the role of the state?", [
        "1 Classical liberalism: minimal 'night-watchman' state (Locke's social contract and consent)",
        "1 Modern liberalism: enabling state to deliver positive freedom (Rawls's veil of ignorance, Friedan)",
        "2 Agreement: the state exists to protect individual liberty; limited and constitutional government",
        "2 Disagreement over welfare, intervention and redistribution"], title="Liberalism and the state"),
    ID("CI-L11", "liberalism", "To what extent do liberals agree about equality?", [
        "1 Foundational equality and formal equality (Locke, Wollstonecraft)",
        "1 Equality of opportunity: classical meritocracy versus Rawls's redistribution",
        "2 Friedan and equal opportunities for women",
        "2 Rejection of equality of outcome across liberalism"], title="Liberalism and equality"),
    ID("CI-L12", "liberalism", "To what extent is liberalism a coherent ideology?", [
        "1 Shared core: individualism, freedom, rationalism, limited government",
        "1 Classical and modern liberalism diverge on freedom (negative vs positive) and the state",
        "2 Mill's harm principle and developmental individualism bridge the two",
        "2 Neo-liberalism and its relation to classical ideas"], d=5, title="Coherence of liberalism"),
    ID("CI-L13", "liberalism", "To what extent do liberals agree about human nature?", [
        "1 Rational, self-interested individuals (Locke)",
        "1 Mill: capable of self-development; Wollstonecraft: women equally rational",
        "2 Modern liberals: social conditions shape potential (Rawls)",
        "2 Optimism shared but degree of egoism disputed"], title="Liberal human nature"),
    ID("CI-L14", "liberalism", "To what extent is liberal democracy the best expression of liberal ideas?", [
        "1 Liberal democracy: consent, constitutionalism, rights, pluralism",
        "1 Locke's consent and limited government; Mill's fear of the tyranny of the majority",
        "2 Classical liberals' wariness of mass democracy; modern liberal enthusiasm",
        "2 Friedan and Wollstonecraft on equal citizenship"], d=5, title="Liberal democracy"),
    ID("CI-L15", "liberalism", "To what extent do liberals agree about freedom?", [
        "1 Negative freedom: absence of external constraint (Locke, Mill's harm principle)",
        "1 Positive freedom: capacity for self-realisation (modern liberals, Rawls)",
        "2 Wollstonecraft and Friedan: freedom for women requires social change",
        "2 Agreement on the importance of freedom, disagreement on how to secure it"], title="Liberal freedom"),
    ID("CI-L16", "liberalism", "To what extent do classical and modern liberals agree about the economy?", [
        "1 Classical: free market, laissez-faire, property rights (Locke)",
        "1 Modern: managed capitalism, Keynesian intervention, welfare (Rawls)",
        "2 Both accept private property and capitalism",
        "2 Disagreement over intervention and redistribution"], title="Liberalism and the economy"),
    # ================================================================ C.2 Conservatism
    ID("CI-C10", "conservatism", "To what extent do conservatives agree about human nature?", [
        "1 Traditional conservatives: imperfect, fallible, security-seeking (Hobbes, Burke, Oakeshott)",
        "1 New Right libertarians: rational, self-reliant individuals (Rand, Nozick)",
        "2 New Right neo-conservatives share moral pessimism",
        "2 Implications for the state and order"], title="Conservative human nature"),
    ID("CI-C11", "conservatism", "To what extent is conservatism a pragmatic ideology?", [
        "1 Pragmatism: Oakeshott's rejection of rationalism; Burke's 'change in order to conserve'",
        "1 One-nation adaptation (Disraeli, Macmillan's 'middle way')",
        "2 New Right as ideological: Rand's objectivism, Nozick's libertarianism",
        "2 Principled core: tradition, order, property"], title="Pragmatism"),
    ID("CI-C12", "conservatism", "To what extent do conservatives agree about the role of the state?", [
        "1 Hobbes: strong state for order; Burke and paternalism",
        "1 Nozick and Rand: minimal state, opposition to redistribution",
        "2 One-nation interventionism versus New Right rolling back the state",
        "2 Agreement on authority and law and order"], title="Conservatism and the state"),
    ID("CI-C13", "conservatism", "To what extent do conservatives agree about society?", [
        "1 Organic society: Burke's 'little platoons', Oakeshott",
        "1 New Right libertarian atomism (Rand; 'no such thing as society')",
        "2 Neo-conservatives: traditional values, family, nation",
        "2 Agreement on hierarchy and order"], title="Conservatism and society"),
    ID("CI-C14", "conservatism", "To what extent is the New Right compatible with traditional conservatism?", [
        "1 Neo-liberal strand: free market, individualism (Rand, Nozick)",
        "1 Neo-conservative strand: authority, order, morality",
        "2 Tension with paternalism and organic society; compatible with Hobbes's order",
        "2 Judgement on fusion"], d=5, title="New Right"),
    ID("CI-C15", "conservatism", "To what extent do conservatives value tradition?", [
        "1 Burke: tradition as accumulated wisdom; Oakeshott: practical knowledge",
        "1 One-nation reform to preserve institutions",
        "2 Rand and Nozick: individual rights over tradition",
        "2 Thatcherism's radical break with consensus"], title="Tradition"),
    ID("CI-C16", "conservatism", "To what extent do conservatives agree about the economy?", [
        "1 Paternalist and one-nation: mixed economy (Macmillan)",
        "1 New Right: free markets, privatisation (Nozick, Rand)",
        "2 Shared commitment to private property",
        "2 Burke's caution towards radical economic change"], title="Conservatism and the economy"),
    # ================================================================ C.3 Socialism
    ID("CI-S10", "socialism", "To what extent do socialists agree about the role of the state?", [
        "1 Revolutionary socialism: dictatorship of the proletariat, withering away (Marx and Engels, Luxemburg)",
        "1 Social democracy: the state manages capitalism (Crosland); Webb's gradualism and the state",
        "2 Third Way: enabling, competition state (Giddens)",
        "2 Agreement on collective action"], title="Socialism and the state"),
    ID("CI-S11", "socialism", "To what extent do socialists agree about equality?", [
        "1 Absolute equality of outcome (Marx, Engels)",
        "1 Relative equality and redistribution (Crosland, Webb)",
        "2 Third Way: equality of opportunity (Giddens)",
        "2 Agreement that inequality is socially caused"], title="Socialism and equality"),
    ID("CI-S12", "socialism", "To what extent is the Third Way a form of socialism?", [
        "1 Giddens: beyond left and right, social investment state",
        "1 Accepts market and globalisation; rejects class politics",
        "2 Retains common humanity and opportunity",
        "2 Compare Crosland and Marx"], d=5, title="Third Way"),
    ID("CI-S13", "socialism", "To what extent do socialists agree about social class?", [
        "1 Marx and Engels: class conflict, proletarian revolution",
        "1 Luxemburg: spontaneous working-class action",
        "2 Social democrats: reducing class differences (Crosland's revisionism)",
        "2 Third Way: class largely irrelevant (Giddens)"], title="Social class"),
    ID("CI-S14", "socialism", "To what extent do socialists agree about how socialism should be achieved?", [
        "1 Revolution (Marx, Engels, Luxemburg)",
        "1 Evolutionary/parliamentary route (Webb's 'inevitability of gradualness')",
        "2 Crosland's revisionism; Giddens accepting markets",
        "2 Judgement"], title="Means of achieving socialism"),
    ID("CI-S15", "socialism", "To what extent do socialists agree about workers' control?", [
        "1 Marx and Engels: common ownership of the means of production",
        "1 Luxemburg: workers' councils and democracy from below",
        "2 Webb: state ownership (Clause IV); Crosland: ownership less important than equality",
        "2 Giddens rejects workers' control"], title="Workers' control"),
    ID("CI-S16", "socialism", "To what extent do socialists agree about capitalism?", [
        "1 Revolutionary socialists: abolish capitalism",
        "1 Social democrats: reform and humanise it (Crosland)",
        "2 Third Way embraces market economy (Giddens)",
        "2 Common critique of capitalist inequality"], title="Socialism and capitalism"),
    # ================================================================ 2.1 The constitution
    S("UKG-S10", "constitution", "The UK constitution is uncodified: it is drawn from statute law, common law, conventions, authoritative works and treaties. "
      "Supporters say this makes it flexible, allowing it to evolve without the need for complex amendment procedures, and that parliamentary sovereignty "
      "ensures that elected representatives, not judges, have the final say. Critics argue that an uncodified constitution concentrates power in the hands "
      "of a government with a Commons majority, leaves rights vulnerable, and creates uncertainty - as the prorogation crisis of 2019 showed.",
      "the UK constitution should be codified.", [
          "1 Sources of the UK constitution; codified versus uncodified",
          "2 Flexibility, evolution, parliamentary sovereignty, democratic accountability",
          "2 Elective dictatorship, rights protection, uncertainty (Miller II 2019)",
          "3 Practical obstacles to codification"], title="Codification"),
    S("UKG-S11", "constitution", "Since 1997 the UK constitution has seen major reform: devolution, the Human Rights Act, the removal of most hereditary "
      "peers, the creation of the Supreme Court and the Fixed-term Parliaments Act. Supporters argue that these reforms have decentralised power and protected "
      "rights. Critics argue that the reforms were piecemeal and unfinished - England has no devolved parliament, the Lords remains unelected, and the "
      "Fixed-term Parliaments Act was repealed in 2022 - leaving power still concentrated at Westminster.",
      "constitutional reform since 1997 has been successful.", [
          "1 Reforms since 1997 (Labour 1997–2010, coalition, after 2015)",
          "2 Successes: devolution, HRA, Supreme Court independence, decentralisation",
          "2 Failures and incompleteness: English question, Lords, FTPA repeal, AV rejected",
          "3 Judgement on the overall effect"], title="Reform since 1997"),
    ES("UKG-E10", "constitution", "Evaluate the extent to which parliamentary sovereignty is still the most important principle of the UK constitution.", [
        "1 Dicey's principles: sovereignty, rule of law",
        "2 Sovereignty remains: Parliament can repeal any law (EU withdrawal), HRA declarations do not strike down law",
        "2 Challenges: devolution, referendums, Supreme Court rulings (Miller I and II)",
        "3 Legal versus political sovereignty"], title="Parliamentary sovereignty"),
    ES("UKG-E11", "constitution", "Evaluate the extent to which further devolution to England is needed.", [
        "1 English devolution: combined authorities, metro mayors, English Devolution White Paper 2024",
        "2 West Lothian question, EVEL abolished 2021, regional inequality",
        "2 Mayors already effective; lack of demand (North East 2004 referendum)",
        "3 Judgement"], title="English devolution"),
    ES("UKG-E12", "constitution", "Evaluate the view that the UK constitution is no longer fit for purpose.", [
        "1 Nature and principles of the constitution",
        "2 Weaknesses: executive dominance, conventions broken (2019 prorogation, Johnson era), unelected Lords",
        "2 Strengths: flexibility, adaptation (devolution, Supreme Court), stability",
        "3 Judgement"], title="Fit for purpose"),
    ES("UKG-E13", "constitution", "Evaluate the extent to which the rule of law is upheld in the UK.", [
        "1 Rule of law (Dicey): equality before the law, no punishment without trial",
        "2 Upheld: independent judiciary, judicial review, Supreme Court rulings against government",
        "2 Threats: Safety of Rwanda Act 2024, Internal Market Bill 2020 admission of breaking international law, legal aid cuts",
        "3 Judgement"], title="Rule of law"),
    # ================================================================ 2.2 Parliament
    S("UKG-S12", "parliament", "Select committees are often described as the most effective way that Parliament scrutinises government. Their chairs are "
      "elected, they question ministers and officials, and their reports attract media attention - committees exposed the Windrush scandal and examined the "
      "government's handling of Covid-19. Critics argue that committees have no power to force the government to act, that ministers ignore many of their "
      "recommendations, and that a government with a large majority can pass laws regardless of criticism.",
      "Parliament is effective at scrutinising the executive.", [
          "1 Scrutiny methods: select committees, PMQs, questions, debates, opposition days, Lords",
          "2 Effective: Wright reforms (2010), committee reports, urgent questions",
          "2 Limits: majority government, party loyalty, PMQs theatre, recommendations ignored",
          "3 Judgement"], title="Scrutiny"),
    S("UKG-S13", "parliament", "Supporters of the House of Lords argue that it is an effective revising chamber. Its members include experts from medicine, law, "
      "science and business; no party has a majority; and it regularly defeats the government, forcing ministers to think again. Critics argue that an "
      "unelected chamber has no place in a democracy, that it is too large, that appointments reward party donors, and that the Commons can override it "
      "using the Parliament Acts. The House of Lords (Hereditary Peers) Act 2026 removed the last hereditary peers, but every remaining member is still unelected.",
      "the House of Lords should be replaced by an elected chamber.", [
          "1 Composition and powers; Parliament Acts 1911/1949; Salisbury Convention",
          "2 Expertise, independence (crossbenchers), defeats of the government",
          "2 Democratic legitimacy, size, patronage; reform proposals",
          "3 Risk of rivalry with Commons if elected"], title="Lords reform"),
    ES("UKG-E14", "parliament", "Evaluate the extent to which backbench MPs have significant influence.", [
        "1 Roles: representation, legislation, scrutiny, select committees",
        "2 Influence: rebellions (May's Brexit deal 2019), private members' bills (assisted dying passed the Commons in 2025 but ran out of time in the Lords in 2026), welfare rebellion 2025",
        "2 Limits: whips, payroll vote, large majorities",
        "3 Judgement"], title="Backbench MPs"),
    ES("UKG-E15", "parliament", "Evaluate the view that the House of Commons is more powerful than the House of Lords.", [
        "1 Powers of each House",
        "2 Commons: elected, Parliament Acts, confidence, money bills",
        "2 Lords: delay, amendments accepted, defeats, expertise",
        "3 Judgement"], d=3, title="Commons and Lords"),
    ES("UKG-E16", "parliament", "Evaluate the extent to which Parliament is effective in its legislative role.", [
        "1 Legislative process: readings, committee stage, report, ping-pong",
        "2 Effective: amendments, Lords revisions, private members' bills",
        "2 Ineffective: executive dominance of the timetable, public bill committees with government majorities",
        "3 Judgement"], title="Legislation"),
    ES("UKG-E17", "parliament", "Evaluate the extent to which Parliament represents the people of the UK.", [
        "1 Types of representation: constituency, party, descriptive",
        "2 More diverse Commons (2024: most women and ethnic minority MPs ever)",
        "2 FPTP distortion, unelected Lords, social background of MPs",
        "3 Judgement"], title="Representation"),
    # ================================================================ 2.3 Prime Minister and executive
    S("UKG-S14", "pm-executive", "Collective ministerial responsibility requires ministers to support government decisions in public or resign. Supporters say it "
      "ensures unity and strong government. Yet the convention has been suspended on several occasions, as for the 2016 EU referendum, and ministers have "
      "briefed against colleagues in the media. When many ministers resigned in July 2022, they brought down a prime minister. Some argue the convention now "
      "exists in name only.",
      "collective ministerial responsibility is no longer an important convention.", [
          "1 The convention: unanimity, confidentiality, confidence",
          "2 Still important: resignations over policy (Cook 2003), unity of cabinet",
          "2 Undermined: suspensions (1975, 2016), leaks, mass resignations July 2022",
          "3 Judgement"], title="Collective responsibility"),
    S("UKG-S15", "pm-executive", "The power of a prime minister depends heavily on circumstances. Some prime ministers, with large majorities and favourable "
      "events, dominate their governments - Thatcher after 1983 and Blair after 1997. Others are trapped by divided parties and hostile events - May after "
      "2017 and Truss, who lasted 49 days. Some argue that the formal powers of the office, such as patronage and control of the agenda, guarantee "
      "dominance. Others say that a prime minister is only as strong as their party allows.",
      "prime ministerial power depends mainly on circumstances.", [
          "1 Formal powers: royal prerogative, patronage, agenda",
          "2 Circumstances: majority, events, party unity, media",
          "2 Personal leadership and use of formal powers (cabinet reshuffles); Starmer resigned in 2026 despite his 2024 landslide",
          "3 Judgement"], title="PM power and circumstances"),
    ES("UKG-E18", "pm-executive", "Evaluate the extent to which the cabinet is still an important part of UK government.", [
        "1 Roles of cabinet: decision-making, coordination, legitimising",
        "2 Important: brought down Thatcher (1990) and Johnson (2022); coalition cabinet 2010–15",
        "2 Sidelined: sofa government (Blair), special advisers, cabinet committees, PM's office",
        "3 Judgement"], title="Cabinet"),
    ES("UKG-E19", "pm-executive", "Evaluate the view that Thatcher was a more dominant prime minister than Blair.", [
        "1 Sources of PM power",
        "2 Thatcher: conviction, cabinet dismissals, policy dominance, three election wins; fall 1990",
        "2 Blair: landslide majorities, media management, sofa government; constraint by Brown, Iraq",
        "3 Judgement"], title="Thatcher and Blair"),
    ES("UKG-E20", "pm-executive", "Evaluate the extent to which the Prime Minister controls the executive.", [
        "1 Executive: PM, cabinet, ministers, civil service",
        "2 Control: appointments, Cabinet Office, special advisers",
        "2 Limits: senior ministers' power bases, civil service, coalition, events",
        "3 Judgement"], title="PM and executive"),
    ES("UKG-E21", "pm-executive", "Evaluate the extent to which the UK Prime Minister has become more presidential.", [
        "1 Presidentialism thesis (Foley): spatial leadership",
        "2 Evidence: media focus, leaders' debates, No.10 machine",
        "2 Against: PM depends on the party and Commons (Johnson, Truss forced out), cabinet constraints",
        "3 Judgement"], title="Presidentialism"),
    # ================================================================ 2.4 Relations between the branches
    S("UKG-S16", "relations", "The UK Supreme Court was created in 2009 to separate the highest court from Parliament. Supporters argue that it is fully "
      "independent and willing to rule against the government, as in the Miller cases of 2017 and 2019 and the Rwanda judgment of 2023. Critics argue that "
      "it is drawing judges into political controversy, and that because of parliamentary sovereignty it cannot strike down Acts of Parliament - the "
      "government simply passed the Safety of Rwanda Act to overturn its ruling.",
      "the Supreme Court is an effective check on government.", [
          "1 Role and independence of the Supreme Court",
          "2 Rulings against government: Miller I and II, AAA v Home Secretary 2023, UNISON 2017",
          "2 Limits: sovereignty, legislation reversing rulings (Safety of Rwanda Act 2024), judicial restraint",
          "3 Judgement"], title="Supreme Court check"),
    S("UKG-S17", "relations", "Lord Hailsham warned in 1976 of an 'elective dictatorship': a government with a Commons majority can pass almost any law it "
      "wishes. Some argue that this is still true - governments with large majorities, such as Labour after 2024, dominate the legislative timetable and the "
      "whips ensure loyalty. Others point to recent backbench rebellions, defeats in the Lords and select committee scrutiny, and argue that Parliament can "
      "and does constrain the executive.",
      "the UK has an elective dictatorship.", [
          "1 Fusion of powers; Hailsham's elective dictatorship",
          "2 Executive dominance: majorities, whips, timetable, secondary legislation",
          "2 Constraints: rebellions (2025 welfare U-turn), Lords defeats, committees, courts",
          "3 Judgement depends on size of majority"], title="Elective dictatorship"),
    ES("UKG-E22", "relations", "Evaluate the extent to which sovereignty in the UK now lies with the people.", [
        "1 Legal, political and popular sovereignty",
        "2 Popular: referendums (2016), elections, Brexit 'take back control'",
        "2 Parliament legally sovereign; executive dominance; devolved bodies",
        "3 Judgement"], title="Location of sovereignty"),
    ES("UKG-E23", "relations", "Evaluate the view that Brexit has restored parliamentary sovereignty.", [
        "1 EU membership and the European Communities Act 1972 (Factortame)",
        "2 Restored: EU law no longer supreme; Retained EU Law Act 2023",
        "2 Not restored: executive powers (Henry VIII clauses), Windsor Framework, ECHR still applies",
        "3 Judgement"], title="Brexit and sovereignty"),
    ES("UKG-E24", "relations", "Evaluate the extent to which the judiciary is independent of the other branches of government.", [
        "1 Judicial independence and neutrality",
        "2 Independence: security of tenure, salaries, JAC appointments, Constitutional Reform Act 2005",
        "2 Concerns: political attacks ('Enemies of the people' 2016), social background, government reversing rulings",
        "3 Judgement"], title="Judicial independence"),
    ES("UKG-E25", "relations", "Evaluate the extent to which the Supreme Court has become too political.", [
        "1 Role and powers of the Supreme Court",
        "2 Political: Miller cases, Rwanda, For Women Scotland 2025, judicial review of government",
        "2 Judicial: rulings on law not policy, restraint, cannot strike down Acts",
        "3 Judgement"], d=5, title="Political court?"),
    # ================================================================ O.1 Anarchism
    ID("OI-A10", "anarchism", "To what extent do anarchists agree about the state?", [
        "1 All reject the state as coercive and unnecessary",
        "1 Collectivists: state protects property and class rule (Bakunin, Kropotkin)",
        "2 Individualists: state violates the sovereign individual (Stirner)",
        "2 Goldman: state and religion as sources of oppression"], title="Anarchism and the state"),
    ID("OI-A11", "anarchism", "To what extent do anarchists agree about human nature?", [
        "1 Collectivist optimism: mutual aid, sociability (Kropotkin)",
        "1 Individualist egoism (Stirner)",
        "2 Proudhon's mutualism as a balance",
        "2 Goldman: human nature corrupted by institutions"], title="Anarchist human nature"),
    ID("OI-A12", "anarchism", "To what extent do anarchists agree about how anarchy should be achieved?", [
        "1 Revolutionary violence and insurrection (Bakunin, propaganda by the deed)",
        "1 Peaceful means: mutualist banks (Proudhon), education",
        "2 Goldman: direct action and general strikes; anarcho-syndicalism",
        "2 Stirner's 'union of egoists' and insurrection"], title="Means"),
    ID("OI-A13", "anarchism", "To what extent is anarchism closer to liberalism than to socialism?", [
        "1 Individualist anarchism extends liberal individualism (Stirner, anarcho-capitalism)",
        "1 Collectivist anarchism shares socialism's common ownership (Kropotkin, Bakunin)",
        "2 Rejection of the state separates anarchism from both",
        "2 Judgement"], d=5, title="Anarchism, liberalism and socialism"),
    ID("OI-A14", "anarchism", "To what extent do anarchists agree about liberty?", [
        "1 Liberty as absence of the state for all anarchists",
        "1 Individualist absolute liberty (Stirner)",
        "2 Collectivist social liberty within community (Bakunin, Kropotkin)",
        "2 Goldman: liberty from social and religious convention"], title="Liberty"),
    ID("OI-A15", "anarchism", "To what extent are anarchists united in their opposition to religion?", [
        "1 Anti-clericalism: Bakunin's 'God and the State'",
        "1 Goldman: religion as oppression",
        "2 Religious anarchism (Tolstoy) as a minority tradition",
        "2 Individualist and collectivist views of authority"], title="Anti-clericalism"),
    # ================================================================ O.2 Ecologism
    ID("OI-E10", "ecologism", "To what extent do ecologists agree about environmental ethics?", [
        "1 Deep ecology: intrinsic value of nature, biocentric equality (Naess, Leopold's land ethic)",
        "1 Shallow ecology: duties to future generations (Carson)",
        "2 Social ecology (Bookchin): ethics bound to social justice",
        "2 Agreement on obligations beyond the present"], title="Environmental ethics"),
    ID("OI-E11", "ecologism", "To what extent do ecologists agree about the state?", [
        "1 Shallow ecologists: state regulation and international agreements",
        "1 Eco-anarchism (Bookchin): decentralised communities",
        "2 Eco-authoritarian arguments; Schumacher's decentralism",
        "2 Judgement"], title="Ecologism and the state"),
    ID("OI-E12", "ecologism", "To what extent is ecologism a radical ideology?", [
        "1 Deep ecology: paradigm shift, ecocentrism (Naess)",
        "1 Shallow ecology: reformist, compatible with capitalism",
        "2 Post-industrialism (Schumacher) and social ecology (Bookchin)",
        "2 Judgement"], d=5, title="Radicalism of ecologism"),
    ID("OI-E13", "ecologism", "To what extent do ecologists agree about environmental consciousness?", [
        "1 Deep ecology's self-realisation (Naess)",
        "1 Leopold's land ethic and Carson's public awakening",
        "2 Shallow ecology's enlightened anthropocentrism",
        "2 Judgement"], title="Environmental consciousness"),
    ID("OI-E14", "ecologism", "To what extent is ecologism compatible with capitalism?", [
        "1 Shallow ecology: green capitalism, sustainable development",
        "1 Eco-socialism: capitalism as cause of crisis",
        "2 Schumacher: Buddhist economics; Bookchin's social ecology",
        "2 Judgement"], title="Ecologism and capitalism"),
    ID("OI-E15", "ecologism", "To what extent do ecologists agree about holism?", [
        "1 Holism: nature as interconnected whole (Leopold, Naess)",
        "1 Carson: chemical pollution shows interdependence",
        "2 Shallow ecologists apply holism selectively",
        "2 Judgement"], title="Holism"),
    # ================================================================ O.3 Feminism
    ID("OI-F10", "feminism", "To what extent do feminists agree about equality and difference?", [
        "1 Equality feminism: liberal (Gilman, Friedan) and socialist",
        "1 Difference feminism: celebrate female qualities (some radical feminists)",
        "2 de Beauvoir: woman as 'Other'; post-modern rejection of fixed categories",
        "2 Judgement"], title="Equality and difference"),
    ID("OI-F11", "feminism", "To what extent do feminists agree about patriarchy?", [
        "1 Radical: patriarchy as systemic, all-pervasive (Millett)",
        "1 Socialist: linked to capitalism (Rowbotham)",
        "2 Liberal: few use the term; legal discrimination",
        "2 hooks: patriarchy intersects with race and class"], title="Patriarchy"),
    ID("OI-F12", "feminism", "To what extent do feminists agree about sex and gender?", [
        "1 de Beauvoir: 'one is not born, but becomes, a woman'",
        "1 Gilman: socially constructed economic dependence",
        "2 Difference feminists: biological differences matter",
        "2 Post-modern and intersectional views (hooks)"], title="Sex and gender"),
    ID("OI-F13", "feminism", "To what extent is liberal feminism the most effective form of feminism?", [
        "1 Liberal: legal and political rights (Friedan, Gilman)",
        "1 Successes: suffrage, Equal Pay Act, Sex Discrimination Act",
        "2 Radical and socialist critiques: limited to public sphere",
        "2 hooks: liberal feminism white and middle-class"], d=5, title="Liberal feminism"),
    ID("OI-F14", "feminism", "To what extent do feminists agree about intersectionality?", [
        "1 hooks: race, class and gender overlap",
        "1 Post-modern feminism's acceptance",
        "2 Radical feminists prioritise sex-class (Millett)",
        "2 Socialist emphasis on class (Rowbotham)"], title="Intersectionality"),
    ID("OI-F15", "feminism", "To what extent do feminists agree about the family?", [
        "1 Radical: family as site of patriarchy (Millett)",
        "1 Socialist: unpaid domestic labour (Rowbotham); Gilman's critique of the home",
        "2 Liberal: reform within family; Friedan's 'problem with no name'",
        "2 Judgement"], title="Family"),
    # ================================================================ O.4 Multiculturalism
    ID("OI-M10", "multiculturalism", "To what extent do multiculturalists agree about the politics of recognition?", [
        "1 Taylor: misrecognition harms identity",
        "1 Parekh and Modood: positive recognition of groups",
        "2 Liberal multiculturalism: recognition within liberal limits (Kymlicka)",
        "2 Cosmopolitan view: identities are fluid"], title="Politics of recognition"),
    ID("OI-M11", "multiculturalism", "To what extent do multiculturalists agree about diversity?", [
        "1 Diversity as strength (Parekh)",
        "1 Liberal: diversity within a shared liberal framework (Kymlicka)",
        "2 Cosmopolitan: hybrid identities; Cantle's interculturalism",
        "2 Conservative critique"], title="Diversity"),
    ID("OI-M12", "multiculturalism", "To what extent is multiculturalism compatible with national identity?", [
        "1 Modood: civic national identity can include minorities",
        "1 Parekh: Britain as a 'community of communities'",
        "2 Conservative critique: shared culture required",
        "2 Cantle's community cohesion"], d=5, title="National identity"),
    ID("OI-M13", "multiculturalism", "To what extent do multiculturalists agree about the role of the state?", [
        "1 Liberal: minority rights within liberal limits, because no state is culturally neutral (Kymlicka)",
        "1 Pluralist: active state support (Parekh)",
        "2 Cantle: state promotes cohesion",
        "2 Cosmopolitan: global citizenship"], title="Multiculturalism and the state"),
    ID("OI-M14", "multiculturalism", "To what extent do multiculturalists agree about culture and identity?", [
        "1 Taylor and Modood: culture central to identity",
        "1 Kymlicka: societal culture and autonomy",
        "2 Cosmopolitan multiculturalism: pick-and-mix identity",
        "2 Judgement"], title="Culture and identity"),
    ID("OI-M15", "multiculturalism", "To what extent is pluralist multiculturalism more radical than liberal multiculturalism?", [
        "1 Liberal: tolerance within liberal values (Kymlicka)",
        "1 Pluralist: deep diversity, liberalism one culture among others (Parekh)",
        "2 Modood's moderate secularism",
        "2 Judgement"], d=5, title="Pluralist and liberal"),
    # ================================================================ O.5 Nationalism
    ID("OI-N10", "nationalism", "To what extent do nationalists agree about the nation?", [
        "1 Civic nation (Rousseau, Mazzini)",
        "1 Cultural/ethnic nation (Herder, Maurras)",
        "2 Garvey: nation based on race and shared oppression",
        "2 Judgement"], title="The nation"),
    ID("OI-N11", "nationalism", "To what extent do nationalists agree about the nation-state?", [
        "1 Liberal: nation-state as ideal (Mazzini)",
        "1 Conservative: nation-state preserves tradition",
        "2 Expansionist: nation-state as vehicle for conquest (Maurras)",
        "2 Anti-colonial nation-states (Garvey)"], title="Nation-state"),
    ID("OI-N12", "nationalism", "To what extent is nationalism compatible with internationalism?", [
        "1 Liberal nationalism: harmony of nations (Mazzini)",
        "1 Expansionist and chauvinist nationalism rejects internationalism (Maurras)",
        "2 Garvey's pan-Africanism",
        "2 Judgement"], d=5, title="Internationalism"),
    ID("OI-N13", "nationalism", "To what extent do nationalists agree about culturalism?", [
        "1 Herder: Volksgeist, language and culture",
        "1 Conservative nationalism's cultural emphasis",
        "2 Liberal civic nationalism less culturalist",
        "2 Garvey's cultural pride"], title="Culturalism"),
    ID("OI-N14", "nationalism", "To what extent is racialism a part of nationalism?", [
        "1 Expansionist nationalism: chauvinism and racialism (Maurras)",
        "1 Garvey: Black nationalism and race",
        "2 Liberal and civic nationalism reject racialism",
        "2 Judgement"], title="Racialism"),
    ID("OI-N15", "nationalism", "To what extent do nationalists agree about self-determination?", [
        "1 Liberal: all nations (Mazzini, Rousseau)",
        "1 Anti-colonial: freedom from empire (Garvey)",
        "2 Expansionist: only superior nations (Maurras)",
        "2 Conservative nationalists and existing states"], title="Self-determination 2"),
]
