# Ce module contient des exemples de grammaires utilisées pour les tests

# 1) Doit marcher en LR(0)
grammar_lr0_ok = {
    "axiom": "S",
    "nterm": ["S"],
    "empty": "\u03b5",
    "rules": [
        {"left": "S", "right": ["a", "S"]},
        {"left": "S", "right": ["b"]}
    ],
    "word": ["a", "a", "b"]
}

# 2) Ne doit pas marcher en LR(0), mais doit marcher en SLR
grammar_slr_ok_not_lr0 = {
    "axiom": "E",
    "nterm": ["E", "T", "F"],
    "empty": "\u03b5",
    "rules": [
        {"left": "E", "right": ["E", "+", "T"]},
        {"left": "E", "right": ["T"]},
        {"left": "T", "right": ["T", "*", "F"]},
        {"left": "T", "right": ["F"]},
        {"left": "F", "right": ["(", "E", ")"]},
        {"left": "F", "right": ["id"]}
    ],
    "word": ["id", "+", "id", "*", "id"]
}

# 3) Ne doit pas marcher en SLR, mais doit marcher en LALR
grammar_lalr_ok_not_slr = {
    "axiom": "S",
    "nterm": ["S", "L", "R"],
    "empty": "\u03b5",
    "rules": [
        {"left": "S", "right": ["L", "=", "R"]},
        {"left": "S", "right": ["R"]},
        {"left": "L", "right": ["*", "R"]},
        {"left": "L", "right": ["id"]},
        {"left": "R", "right": ["L"]}
    ],
    "word": ["id", "=", "id"]
}

# 4) Ne doit pas marcher en LALR, mais doit marcher en CLR
grammar_clr_ok_not_lalr = {
    "axiom": "S",
    "nterm": ["S", "A", "B"],
    "empty": "\u03b5",
    "rules": [
        {"left": "S", "right": ["a", "A", "d"]},
        {"left": "S", "right": ["b", "A", "e"]},
        {"left": "S", "right": ["a", "B", "e"]},
        {"left": "S", "right": ["b", "B", "d"]},
        {"left": "A", "right": ["c"]},
        {"left": "B", "right": ["c"]}
    ],
    "word": ["a", "c", "d"]
}