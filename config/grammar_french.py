"""
Mini-grammaire du français (Partie 2).

Objectif :
- GN : groupe nominal = NOM_PROPRE OU DET + NOM
- GV : groupe verbal  = VERBE OU VERBE + GN
- PHRASE :
    - simple    : PHRASE -> GN GV
    - composée  : PHRASE -> GN GV SUB
- SUB : subordonnée introduite par "que" :
    SUB -> que PHRASE

On fournit :
- une grammaire "french_simple" (phrases simples uniquement)
- une grammaire "french_compound" (phrases simples + composées)

Chaque grammaire suit la structure imposée :
axiom, nterm, empty, rules, word
"""

# Symbole epsilon (mot vide)
EMPTY = "\u03b5"

# ============================================================
# 1) Grammaire : phrases simples uniquement
# ============================================================
french_simple = {
    # Axiome
    "axiom": "PHRASE",

    # Non-terminaux (symboles syntaxiques)
    "nterm": [
        "PHRASE", "GN", "GV",
        "NOM_PROPRE", "DET", "NOM", "VERBE"
    ],

    # Symbole epsilon
    "empty": EMPTY,

    # Règles de production
    "rules": [
        # -------------------------
        # Structure de phrase simple
        # -------------------------
        {"left": "PHRASE", "right": ["GN", "GV"]},

        # -------------------------
        # Groupe nominal (GN)
        # GN = nom propre OU déterminant + nom commun
        # -------------------------
        {"left": "GN", "right": ["NOM_PROPRE"]},
        {"left": "GN", "right": ["DET", "NOM"]},

        # -------------------------
        # Groupe verbal (GV)
        # GV = verbe seul OU verbe + GN (complément)
        # -------------------------
        {"left": "GV", "right": ["VERBE"]},
        {"left": "GV", "right": ["VERBE", "GN"]},

        # -------------------------
        # Lexique (terminaux)
        # -------------------------
        # noms propres
        {"left": "NOM_PROPRE", "right": ["robert"]},
        {"left": "NOM_PROPRE", "right": ["alice"]},

        # déterminants
        {"left": "DET", "right": ["le"]},
        {"left": "DET", "right": ["la"]},

        # noms communs
        {"left": "NOM", "right": ["chat"]},
        {"left": "NOM", "right": ["table"]},

        # verbes
        {"left": "VERBE", "right": ["mange"]},
        {"left": "VERBE", "right": ["voit"]},
        {"left": "VERBE", "right": ["pense"]},
    ],

    # Phrase de test par défaut (modifiable dans tes tests)
    "word": ["robert", "mange", "la", "table"]
}


# ============================================================
# 2) Grammaire : phrases simples + composées
# ============================================================
french_compound = {
    "axiom": "PHRASE",
    "nterm": [
        "PHRASE", "GN", "GV", "SUB",
        "NOM_PROPRE", "DET", "NOM", "VERBE"
    ],
    "empty": EMPTY,

    "rules": [
        # -------------------------
        # Phrase : simple ou composée
        # -------------------------
        {"left": "PHRASE", "right": ["GN", "GV"]},
        {"left": "PHRASE", "right": ["GN", "GV", "SUB"]},

        # -------------------------
        # Subordonnée : "que" PHRASE
        # -------------------------
        {"left": "SUB", "right": ["que", "PHRASE"]},

        # -------------------------
        # GN
        # -------------------------
        {"left": "GN", "right": ["NOM_PROPRE"]},
        {"left": "GN", "right": ["DET", "NOM"]},

        # -------------------------
        # GV
        # -------------------------
        {"left": "GV", "right": ["VERBE"]},
        {"left": "GV", "right": ["VERBE", "GN"]},

        # -------------------------
        # Lexique
        # -------------------------
        {"left": "NOM_PROPRE", "right": ["robert"]},
        {"left": "NOM_PROPRE", "right": ["alice"]},

        {"left": "DET", "right": ["le"]},
        {"left": "DET", "right": ["la"]},

        {"left": "NOM", "right": ["chat"]},
        {"left": "NOM", "right": ["table"]},

        {"left": "VERBE", "right": ["mange"]},
        {"left": "VERBE", "right": ["voit"]},
        {"left": "VERBE", "right": ["pense"]},
    ],

    # Phrase composée de test
    "word": ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
}


# ============================================================
# 3) Liste de phrases test (facultatif)
# ============================================================
french_tests_ok = [
    ["robert", "mange"],
    ["robert", "mange", "la", "table"],
    ["le", "chat", "mange"],
    ["le", "chat", "voit", "la", "table"],
    ["robert", "pense", "que", "le", "chat", "mange", "la", "table"],
]

french_tests_ko = [
    ["mange", "robert"],              # ordre incorrect
    ["le", "mange", "chat"],          # DET VERBE NOM => invalide
    ["robert", "que", "mange"],       # "que" mal placé
    ["robert", "pense", "que"],       # subordonnée incomplète
]


# ============================================================
# 4) Alias pratique
# ============================================================
# Tu peux importer `grammar_french` directement si tu veux
grammar_french = french_compound