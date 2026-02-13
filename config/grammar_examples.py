# ===============================
# EXEMPLE 1 (simple)
# ===============================

grammar1 = {
    "axiom": "S",
    "nterm": ["S", "A"],
    "empty": "\u03b5",
    "rules": [
        {"left": "S", "right": ["A"]},
        {"left": "A", "right": ["a"]},
        {"left": "A", "right": ["\u03b5"]}
    ],
    "word": ["a"]
}


# ===============================
# EXEMPLE 2 (plus complexe)
# ===============================

grammar2 = {
    "axiom": "E",
    "nterm": ["E", "T", "F"],
    "empty": "\u03b5",
    "rules": [
        {"left": "E", "right": ["E", "+", "T"]},
        {"left": "E", "right": ["T"]},
        {"left": "T", "right": ["T", "*", "F"]},
        {"left": "T", "right": ["F"]},
        {"left": "F", "right": ["(", "E", ")"]},
        {"left": "F", "right": ["a"]}
    ],
    "word": ["a", "+", "a"]
}
