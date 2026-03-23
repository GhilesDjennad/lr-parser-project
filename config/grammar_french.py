"""
Mini-grammaire du français (Partie 2).
"""

EMPTY = "\u03b5"

french_compound2 = {
    "axiom": "PHRASE",
    "nterm": [
        "PHRASE", "COMPLEMENT", "SUJET", "VERBE", "ARTICLE", "GN", "NOMP", "NOMC"
    ],
    "empty": EMPTY,

    "rules": [
        {"left": "PHRASE", "right": ["SUJET", "VERBE", "COMPLEMENT"]},

        {"left": "COMPLEMENT", "right": ["GN"]},
        {"left": "COMPLEMENT", "right": ["que", "PHRASE"]},

        {"left": "SUJET", "right": ["GN"]},

        {"left": "GN", "right": ["NOMP"]},
        {"left": "GN", "right": ["ARTICLE", "NOMC"]},

        {"left": "VERBE", "right": ["pense"]},
        {"left": "VERBE", "right": ["mange"]},
        {"left": "VERBE", "right": ["aime"]},
        {"left": "VERBE", "right": ["regarde"]},
        {"left": "VERBE", "right": ["voit"]},
        {"left": "VERBE", "right": ["connait"]},
        {"left": "VERBE", "right": ["cherche"]},
        {"left": "VERBE", "right": ["trouve"]},
        {"left": "VERBE", "right": ["prend"]},
        {"left": "VERBE", "right": ["ecoute"]},
        {"left": "VERBE", "right": ["attend"]},
        {"left": "VERBE", "right": ["appelle"]},
        {"left": "VERBE", "right": ["admire"]},
        {"left": "VERBE", "right": ["aide"]},
        {"left": "VERBE", "right": ["observe"]},

        {"left": "NOMP", "right": ["robert"]},
        {"left": "NOMP", "right": ["alice"]},
        {"left": "NOMP", "right": ["marie"]},
        {"left": "NOMP", "right": ["jean"]},
        {"left": "NOMP", "right": ["paul"]},
        {"left": "NOMP", "right": ["luc"]},
        {"left": "NOMP", "right": ["sarah"]},
        {"left": "NOMP", "right": ["emma"]},
        {"left": "NOMP", "right": ["nina"]},
        {"left": "NOMP", "right": ["yasmine"]},
        {"left": "NOMP", "right": ["hugo"]},
        {"left": "NOMP", "right": ["leo"]},
        {"left": "NOMP", "right": ["adam"]},
        {"left": "NOMP", "right": ["ines"]},
        {"left": "NOMP", "right": ["karim"]},

        {"left": "ARTICLE", "right": ["le"]},
        {"left": "ARTICLE", "right": ["la"]},
        {"left": "ARTICLE", "right": ["un"]},
        {"left": "ARTICLE", "right": ["une"]},
        {"left": "ARTICLE", "right": ["ce"]},
        {"left": "ARTICLE", "right": ["cette"]},
        {"left": "ARTICLE", "right": ["mon"]},
        {"left": "ARTICLE", "right": ["ma"]},
        {"left": "ARTICLE", "right": ["son"]},
        {"left": "ARTICLE", "right": ["sa"]},

        {"left": "NOMC", "right": ["chat"]},
        {"left": "NOMC", "right": ["chien"]},
        {"left": "NOMC", "right": ["livre"]},
        {"left": "NOMC", "right": ["pomme"]},
        {"left": "NOMC", "right": ["maison"]},
        {"left": "NOMC", "right": ["voiture"]},
        {"left": "NOMC", "right": ["professeur"]},
        {"left": "NOMC", "right": ["etudiant"]},
        {"left": "NOMC", "right": ["oiseau"]},
        {"left": "NOMC", "right": ["fromage"]},
        {"left": "NOMC", "right": ["musique"]},
        {"left": "NOMC", "right": ["film"]},
        {"left": "NOMC", "right": ["jardin"]},
        {"left": "NOMC", "right": ["porte"]},
        {"left": "NOMC", "right": ["table"]}
        ],

    # Phrase composée de test
    "word": ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
}

grammar_french = french_compound2