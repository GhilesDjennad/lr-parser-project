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
from parsers.common.helpers import augment_grammar, compute_terminals, find_state_index
from parsers.lr0.closure import closure
from parsers.lr0.goto import goto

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
    start_prime, aug_nterm, aug_rules = augment_grammar(axiom, nterm, rules, empty)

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