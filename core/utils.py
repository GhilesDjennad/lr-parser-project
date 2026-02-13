# ===============================
# AFFICHAGE D'UNE GRAMMAIRE
# ===============================

def print_grammar(grammar):
    """
    Affiche la grammaire de manière lisible
    """

    axiom = grammar["axiom"]
    nterm = grammar["nterm"]
    rules = grammar["rules"]
    empty = grammar["empty"]

    print("===== GRAMMAIRE =====")
    print(f"Axiome : {axiom}")
    print(f"Non-terminaux : {nterm}")
    print()

    # Regrouper les règles par non-terminal
    grouped = {}

    # Parcourir les règles
    for r in rules:
        left = r["left"]
        right = r["right"]

        # Initialiser la liste des règles pour ce non-terminal
        if left not in grouped:
            grouped[left] = []

        # transformer ['a','B'] -> "a B"
        if right == [empty]:
            # Si la partie droite est ε, afficher juste ε
            grouped[left].append(empty)
        else:
            # Sinon, joindre les symboles de la partie droite avec des espaces
            grouped[left].append(" ".join(right))

    # Affichage avec flèches
    for left, rights in grouped.items():
        print(f"{left} → " + " | ".join(rights))

    print("=====================")
