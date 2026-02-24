"""
Construit l'automate Canonical LR(1) (CLR).

État = ensemble d'items LR(1) (LR1Item) :
    A -> α • β , a

Transitions = GOTO LR(1) entre états.

Entrées :
- axiom : symbole de départ (ex: "E")
- nterm : liste/ensemble des non-terminaux (sans le start_prime)
- rules : liste de règles (sans la règle augmentée)
- term  : liste/ensemble des terminaux
- empty : symbole epsilon (ex: "ε")

Sortie :
dict contenant states, transitions, rules augmentées, etc.
"""

from collections import deque

from parsers.clr.items import LR1Item
from parsers.clr.closure import closure_lr1
from parsers.clr.goto import goto_lr1
from first_follow.first import compute_first


# ------------------------------------------------------------
# Helpers
# ------------------------------------------------------------

def compute_terminals(rules, nterm, empty):
    """
    Extrait les terminaux depuis les règles.
    """
    term = set()
    nterm_set = set(nterm)
    for r in rules:
        for sym in r["right"]:
            if sym != empty and sym not in nterm_set:
                term.add(sym)
    return term


def augment_grammar(axiom, nterm, rules):
    """
    Ajoute la règle augmentée :
        S' -> S
    """
    start_prime = axiom + "'"
    aug_rules = [{"left": start_prime, "right": [axiom]}] + list(rules)
    aug_nterm = set(nterm)
    aug_nterm.add(start_prime)
    return start_prime, aug_nterm, aug_rules


def find_state_index(states, new_state):
    """
    Retourne l'index de new_state dans states si présent, sinon -1.
    """
    for i, st in enumerate(states):
        if st == new_state:
            return i
    return -1


# ------------------------------------------------------------
# Construction CLR
# ------------------------------------------------------------

def build_clr_automaton(axiom, nterm, rules, empty):
    """
    Construit l'automate CLR (LR(1)).

    Retour :
    {
      "start": 0,
      "states": [set(LR1Item), ...],
      "transitions": {(i, X): j, ...},
      "rules": aug_rules,
      "start_symbol": start_prime,
      "nterm": aug_nterm,
      "term": term,
      "symbols": symbols,
      "first": first
    }
    """

    # 1) Grammaire augmentée
    start_prime, aug_nterm, aug_rules = augment_grammar(axiom, nterm, rules)

    # 2) Terminaux (sur règles augmentées) + tous symboles
    term = compute_terminals(aug_rules, aug_nterm, empty)
    term.add('$')  # Ajouter le symbole de fin
    symbols = set(term) | set(aug_nterm)

    # 3) FIRST (nécessaire pour closure LR(1))
    first = compute_first(
        nterm=list(aug_nterm),
        term=list(term),
        rules=aug_rules,
        empty=empty
    )

    # 4) État initial I0 = closure({ S' -> • S , $ })
    I0 = closure_lr1(
        items={LR1Item(start_prime, [axiom], 0, "$")},
        rules=aug_rules,
        nterm=aug_nterm,
        first=first,
        empty=empty
    )

    states = [I0]
    transitions = {}

    # BFS (exploration)
    q = deque([0])

    while q:
        i = q.popleft()
        I = states[i]

        for X in symbols:
            J = goto_lr1(I, X, aug_rules, aug_nterm, first, empty)

            if not J:
                continue

            j = find_state_index(states, J)
            if j == -1:
                states.append(J)
                j = len(states) - 1
                q.append(j)

            transitions[(i, X)] = j

    return {
        "start": 0,
        "states": states,
        "transitions": transitions,
        "rules": aug_rules,
        "start_symbol": start_prime,
        "nterm": aug_nterm,
        "term": term,
        "symbols": symbols,
        "first": first,
    }


def print_clr_automaton(automaton):
    """
    Affiche les états et transitions.
    """
    states = automaton["states"]
    transitions = automaton["transitions"]

    print("===== ETATS (CLR) =====")
    for idx, st in enumerate(states):
        print(f"\n--- I{idx} ---")
        for item in sorted(st, key=lambda it: (it.left, it.dot, tuple(it.right), it.lookahead)):
            print(item)

    print("\n===== TRANSITIONS (CLR) =====")
    for (i, X), j in sorted(transitions.items(), key=lambda e: (e[0][0], str(e[0][1]), e[1])):
        print(f"I{i} --{X}--> I{j}")