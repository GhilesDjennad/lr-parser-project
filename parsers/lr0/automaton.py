"""
Ce module permet de construire l'automate LR(0) à partir
d'une grammaire donnée.

Un automate LR(0) est composé de :
- états = ensembles d'items (closure)
- transitions = résultats de GOTO entre états

Il sert de base pour construire la table LR(0)
"""
from collections import deque
from parsers.common.item_base import Item
from parsers.lr0.closure import closure
from parsers.lr0.goto import goto

# Extraire les terminaux depuis les règles de production.
def compute_terminals(rules, nterm, empty):
    term = set()
    nterm_set = set(nterm)

    # Parcourir toutes les règles
    for rule in rules:
        for symbol in rule["right"]:

            # Si ce n'est pas un non-terminal et pas ε
            if symbol != empty and symbol not in nterm_set:
                term.add(symbol)

    return term

# ============================================================
# GRAMMAIRE AUGMENTÉE
# ============================================================
def augment_grammar(axiom, nterm, rules):
    """
    Ajoute une règle de départ :
        S' → S
    Cela permet de détecter l'acceptation du mot.
    """

    start_prime = axiom + "'"

    # Ajouter la nouvelle règle au début
    augmented_rules = [{"left": start_prime, "right": [axiom]}] + list(rules)

    # Ajouter le nouveau symbole aux non-terminaux
    augmented_nterm = set(nterm)
    augmented_nterm.add(start_prime)

    return start_prime, augmented_nterm, augmented_rules

# ============================================================
# RECHERCHE D'ÉTAT EXISTANT
# ============================================================
def find_state_index(states, new_state):
    """
    Vérifie si un état existe déjà.

    Retourne :
    - index de l'état si trouvé
    - -1 sinon

    Deux états sont égaux si leurs ensembles d'items sont égaux.
    """

    for i, state in enumerate(states):
        if state == new_state:
            return i

    return -1

# ============================================================
# CONSTRUCTION DE L’AUTOMATE LR(0)
# ============================================================
def build_lr0_automaton(axiom, nterm, rules, empty):
    """
    Construit l'automate LR(0).

    Étapes :
    --------
    1. Augmenter la grammaire
    2. Construire l'état initial (closure)
    3. Explorer les transitions avec GOTO
    4. Ajouter les nouveaux états
    5. Répéter jusqu'à stabilisation

    Retour :
    --------
    Un dictionnaire contenant :
    - les états
    - les transitions
    - les règles augmentées
    """

    # ========================================================
    # 1. GRAMMAIRE AUGMENTÉE
    # ========================================================
    start_prime, aug_nterm, aug_rules = augment_grammar(axiom, nterm, rules)

    # ========================================================
    # 2. TERMINAUX + SYMBOLS
    # ========================================================
    term = compute_terminals(aug_rules, aug_nterm, empty)

    # Tous les symboles = terminaux + non-terminaux
    symbols = set(term) | set(aug_nterm)

    # ========================================================
    # 3. ÉTAT INITIAL I0
    # ========================================================
    # I0 = closure({ S' → • S })
    I0 = closure({Item(start_prime, [axiom], 0)}, aug_rules, aug_nterm)

    # Liste des états
    states = [I0]

    # Dictionnaire des transitions
    transitions = {}

    # File pour exploration (BFS)
    queue = deque([0])  # commence avec I0

    # ========================================================
    # 4. EXPLORATION DES ÉTATS
    # ========================================================
    while queue:
        i = queue.popleft()
        current_state = states[i]

        # Tester tous les symboles possibles
        for symbol in symbols:

            # Calculer GOTO
            new_state = goto(current_state, symbol, aug_rules, aug_nterm)

            # Si aucun item → ignorer
            if not new_state:
                continue

            # Vérifier si l'état existe déjà
            j = find_state_index(states, new_state)

            # Si nouvel état → l'ajouter
            if j == -1:
                states.append(new_state)
                j = len(states) - 1
                queue.append(j)

            # Ajouter la transition
            transitions[(i, symbol)] = j

    # ========================================================
    # 5. RETOUR
    # ========================================================
    return {
        "start": 0,
        "states": states,
        "transitions": transitions,
        "rules": aug_rules,
        "start_symbol": start_prime,
        "nterm": aug_nterm,
        "term": term,
        "symbols": symbols,
    }

# ============================================================
# AFFICHAGE DE L’AUTOMATE
# ============================================================
def print_automaton(automaton):
    """
    Affiche les états et transitions de manière lisible.
    """

    states = automaton["states"]
    transitions = automaton["transitions"]

    print("===== ETATS =====")

    # Affichage des états
    for i, state in enumerate(states):
        print(f"\n--- I{i} ---")

        # Tri pour affichage propre
        for item in sorted(state, key=lambda it: (it.left, it.dot, tuple(it.right))):
            print(item)

    print("\n===== TRANSITIONS =====")

    # Affichage des transitions
    for (i, symbol), j in sorted(transitions.items()):
        print(f"I{i} -- {symbol} --> I{j}")