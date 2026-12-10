"""Fuller revision notes for political ideas (core and optional), aimed at exam answers (merged by build.py).

The 9PL0 ideas questions (24 marks) reward comparing strands and named thinkers on the theme in the
question (human nature, the state, society, the economy), not storytelling about each strand.
"""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("liberalism", [
        ("Thinkers and strands", [
            "<b>John Locke</b>: natural rights (life, liberty, property), social contract, government by consent, limited government.",
            "<b>Mary Wollstonecraft</b>: women are rational, deserve education and equal rights.",
            "<b>John Stuart Mill</b>: harm principle, freedom of thought and expression, developmental individualism.",
            "<b>John Rawls</b>: veil of ignorance, justice as fairness, difference principle – inequalities justified only if they benefit the least advantaged.",
            "<b>Betty Friedan</b>: legal and political reform to give women equal opportunity.",
            "<b>Classical liberalism</b>: negative freedom, minimal state, free market. <b>Modern liberalism</b>: positive freedom, enabling state, welfare, Keynesian economics.",
        ]),
        (W, [
            "Compare strands on the theme: 'both strands value individualism, but modern liberals argue that the state must intervene to enable positive freedom (Rawls), whereas classical liberals see such intervention as a threat to liberty (Locke)'.",
            "Use at least two thinkers per side and say where they agree as well as disagree.",
        ]),
    ], keys=[("Harm principle", "The only justification for limiting freedom is to prevent harm to others."), ("Positive freedom", "Freedom to develop and fulfil potential.")],
       mistakes=["Describing each strand separately without comparing them.", "Confusing negative and positive freedom."]),

    Note("conservatism", [
        ("Thinkers and strands", [
            "<b>Thomas Hobbes</b>: humans are selfish and fearful; need a strong state for order.",
            "<b>Edmund Burke</b>: tradition, organic society, change to conserve, 'little platoons'.",
            "<b>Michael Oakeshott</b>: pragmatism, the politics of experience over abstract ideology.",
            "<b>Ayn Rand</b>: objectivism, individual freedom, minimal state.",
            "<b>Robert Nozick</b>: self-ownership, minimal state, opposes redistribution.",
            "Strands: traditional, one-nation (Disraeli, paternalism), New Right (neo-liberal and neo-conservative).",
        ]),
        (W, [
            "Focus on the theme (e.g. society): contrast Burke's organic society and Disraeli's paternalism with Rand's individualism.",
            "Identify the strand clearly for each thinker.",
        ]),
    ], keys=[("Organic society", "Society as a living whole, not a set of individuals."), ("Paternalism", "Those in authority act in the interests of others.")],
       mistakes=["Treating the question as a generic comparison of strands rather than the theme asked."]),

    Note("socialism", [
        ("Thinkers and strands", [
            "<b>Karl Marx and Friedrich Engels</b>: historical materialism, class conflict, revolution.",
            "<b>Beatrice Webb</b>: gradualism, Fabianism, the state as agent of reform.",
            "<b>Rosa Luxemburg</b>: revolution from below, critique of reformism.",
            "<b>Anthony Crosland</b>: revisionism, mixed economy, equality through welfare and education.",
            "<b>Anthony Giddens</b>: Third Way, equality of opportunity.",
            "Strands: revolutionary, social democracy, Third Way.",
        ]),
        (W, [
            "Compare strands on the theme and recognise similarities (common humanity, equality) as well as differences.",
            "Stick to the strands in the specification.",
        ]),
    ], keys=[("Collectivism", "People achieve more by working together."), ("Revisionism", "Socialism adapted to work within capitalism.")],
       mistakes=["Bringing in extra strands not in the specification at the expense of comparison."]),

    Note("anarchism", [
        ("Thinkers and strands", [
            "<b>Max Stirner</b> (egoism), <b>Pierre-Joseph Proudhon</b> (mutualism, 'property is theft'), <b>Mikhail Bakunin</b> (collectivism, revolution), <b>Peter Kropotkin</b> (mutual aid, anarcho-communism), <b>Emma Goldman</b> (critique of the state and religion).",
            "Collectivist vs individualist anarchism; common rejection of the state.",
        ]),
        (W, [
            "Compare strands on the state, society, the economy and human nature.",
        ]),
    ], keys=[("Mutual aid", "Cooperation is natural to humans (Kropotkin).")],
       mistakes=["Listing thinkers without comparing them."]),

    Note("ecologism", [
        ("Thinkers and strands", [
            "<b>Aldo Leopold</b> (land ethic), <b>Rachel Carson</b> (Silent Spring), <b>E.F. Schumacher</b> (Small is Beautiful), <b>Murray Bookchin</b> (social ecology), <b>Carolyn Merchant</b> (ecofeminism).",
            "Deep ecology vs shallow ecology; social ecology.",
        ]),
        (W, [
            "Compare strands' views rather than discussing environmental policy.",
        ]),
    ], keys=[("Deep ecology", "Nature has intrinsic value beyond human use.")],
       mistakes=["Discussing environmental policy rather than ideas."]),

    Note("feminism", [
        ("Thinkers and strands", [
            "<b>Charlotte Perkins Gilman</b>, <b>Simone de Beauvoir</b>, <b>Kate Millett</b>, <b>Sheila Rowbotham</b>, <b>bell hooks</b>.",
            "Liberal, socialist, radical, post-modern/post-colonial feminism.",
        ]),
        (W, [
            "Compare strands on patriarchy, sex and gender, and the personal is political.",
        ]),
    ], keys=[("Patriarchy", "Male dominance in society."), ("Intersectionality", "Overlapping forms of oppression.")],
       mistakes=["Treating feminism as a single view."]),

    Note("multiculturalism", [
        ("Thinkers and strands", [
            "<b>Isaiah Berlin</b>, <b>Charles Taylor</b>, <b>Will Kymlicka</b>, <b>Bhikhu Parekh</b>, <b>Tariq Modood</b>.",
            "Liberal, pluralist, cosmopolitan multiculturalism.",
        ]),
        (W, [
            "Compare strands on diversity, identity and minority rights.",
        ]),
    ], keys=[("Politics of recognition", "Groups deserve public recognition of their identity.")],
       mistakes=["Describing positions without comparative analysis."]),

    Note("nationalism", [
        ("Thinkers and strands", [
            "<b>Jean-Jacques Rousseau</b>, <b>Johann Gottfried Herder</b>, <b>Giuseppe Mazzini</b>, <b>Charles Maurras</b>, <b>Marcus Garvey</b>.",
            "Liberal, conservative, anti/post-colonial, expansionist nationalism.",
        ]),
        (W, [
            "Compare strands on the nation, self-determination and the state.",
        ]),
    ], keys=[("Self-determination", "Nations have the right to govern themselves.")],
       mistakes=["Stating whether each strand is radical without comparing them."]),
]
