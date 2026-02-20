"""
Construit la table SLR à partir de l'automate LR(0).

Différence essentielle avec LR(0) :
----------------------------------
- LR(0) : si un état contient A -> α •, on met reduce sur TOUS les terminaux + $
- SLR   : si un état contient A -> α •, on met reduce seulement sur FOLLOW(A)

Entrée attendue : un dictionnaire "automaton" produit par build_lr0_automaton
avec au minimum :
- automaton["states"] : liste d'états, chaque état = set(Item)
- automaton["transitions"] : dict {(i, X): j}
- automaton["rules"] : liste des règles (augmentées) dans l'ordre
- automaton["term"] : set des terminaux (sans ε)
- automaton["nterm"] : set des non-terminaux (incluant le start_prime)
- automaton["start_symbol"] : ex "E'"
"""

from first_follow.first import compute_first
from first_follow.follow import compute_follow


def rule_to_str(rule):
    return f"{rule['left']} -> {' '.join(rule['right'])}"


def index_rules(rules):
    """
    Construit un mapping : (left, tuple(right)) -> index de règle
    Ex: ("E", ("T",)) -> 2
    """
    mp = {}
    for i, r in enumerate(rules):
        mp[(r["left"], tuple(r["right"]))] = i
    return mp


def init_tables(n_states, term, nterm):
    """
    Initialise ACTION et GOTO avec des cases vides.
    ACTION : state -> terminal/$ -> '' ou 'sX'/'rK'/'acc'
    GOTO   : state -> nonterminal -> '' ou int
    """
    action = []
    goto = []

    term_with_dollar = sorted(set(term) | {"$"})
    nterm_sorted = sorted(nterm)

    for _ in range(n_states):
        action.append({t: "" for t in term_with_dollar})
        goto.append({A: "" for A in nterm_sorted})

    return action, goto


def set_action(action, i, a, value, conflicts):
    """
    Écrit ACTION[i][a] = value.
    Si déjà rempli avec autre chose => conflit.
    """
    current = action[i].get(a, "")
    if current == "" or current == value:
        action[i][a] = value
    else:
        conflicts.append(f"Conflit ACTION[{i}][{a}] : {current} vs {value}")


def set_goto(goto, i, A, j, conflicts):
    """
    Écrit GOTO[i][A] = j.
    Si déjà rempli avec autre chose => conflit.
    """
    current = goto[i].get(A, "")
    if current == "" or current == j:
        goto[i][A] = j
    else:
        conflicts.append(f"Conflit GOTO[{i}][{A}] : {current} vs {j}")


def build_slr_table(automaton, axiom, empty):
    """
    Construit ACTION et GOTO SLR + liste de conflits éventuels.

    Paramètres :
    ------------
    automaton : dict
        automate LR(0) déjà construit (states + transitions + règles augmentées)
    axiom : str
        axiome de la grammaire (ex: "E")
    empty : str
        symbole epsilon (ex: "\\u03b5")

    Retour :
    --------
    {
      "ACTION": action,   # list[dict]
      "GOTO": goto,       # list[dict]
      "conflicts": conflicts,
      "rules": rules,
      "first": first,
      "follow": follow
    }
    """

    states = automaton["states"]
    transitions = automaton["transitions"]
    rules = automaton["rules"]               # règles augmentées
    start_prime = automaton["start_symbol"]  # ex "E'"
    term = automaton["term"]
    nterm = automaton["nterm"]

    # -----------------------------------------
    # 0) FIRST / FOLLOW (sur la grammaire augmentée)
    # -----------------------------------------
    # Pour FOLLOW, on a besoin de FIRST
    # On calcule term/nterm sous forme de listes car tes fonctions utilisent souvent list
    first = compute_first(nterm=list(nterm), term=list(term), rules=rules, empty=empty)
    follow = compute_follow(nterm=list(nterm), rules=rules, first=first, axiom=axiom, empty=empty)

    # Pour retrouver rapidement le numéro d'une règle à partir d'un item terminé
    rule_index = index_rules(rules)

    # Init tables
    action, goto_tbl = init_tables(len(states), term, nterm)

    conflicts = []

    # --------------------------------------------------------
    # 1) Remplir SHIFT + GOTO à partir des transitions (comme LR0)
    # --------------------------------------------------------
    for (i, X), j in transitions.items():
        if X in term:
            set_action(action, i, X, f"s{j}", conflicts)
        elif X in nterm:
            set_goto(goto_tbl, i, X, j, conflicts)

    # --------------------------------------------------------
    # 2) Remplir REDUCE + ACCEPT (différence SLR ici)
    # --------------------------------------------------------
    for i, state in enumerate(states):
        for item in state:
            if item.is_complete():
                A = item.left
                alpha = tuple(item.right)

                # ACCEPT : S' -> S •
                if A == start_prime:
                    set_action(action, i, "$", "acc", conflicts)
                    continue

                # REDUCE : A -> alpha •
                k = rule_index.get((A, alpha), None)
                if k is None:
                    conflicts.append(f"Règle introuvable pour réduction: {A} -> {' '.join(alpha)}")
                    continue

                # SLR : réduction seulement sur FOLLOW(A)
                for a in follow.get(A, []):
                    set_action(action, i, a, f"r{k}", conflicts)

    return {
        "ACTION": action,
        "GOTO": goto_tbl,
        "conflicts": conflicts,
        "rules": rules,
        "first": first,
        "follow": follow
    }


def print_slr_table(table_result):
    """
    Affiche ACTION et GOTO de manière lisible.
    """
    action = table_result["ACTION"]
    goto_tbl = table_result["GOTO"]
    conflicts = table_result["conflicts"]
    rules = table_result["rules"]

    print("===== RÈGLES (index) =====")
    for i, r in enumerate(rules):
        print(f"{i}: {rule_to_str(r)}")

    print("\n===== ACTION (SLR) =====")
    terms = list(action[0].keys())
    print("state | " + " | ".join(f"{t:>6}" for t in terms))
    print("-" * (7 + 9 * len(terms)))

    for i in range(len(action)):
        row = " | ".join(f"{action[i][t]:>6}" for t in terms)
        print(f"{i:>5} | {row}")

    print("\n===== GOTO (SLR) =====")
    nts = list(goto_tbl[0].keys())
    print("state | " + " | ".join(f"{A:>6}" for A in nts))
    print("-" * (7 + 9 * len(nts)))

    for i in range(len(goto_tbl)):
        row = " | ".join(f"{str(goto_tbl[i][A]):>6}" for A in nts)
        print(f"{i:>5} | {row}")

    if conflicts:
        print("\n===== CONFLITS =====")
        for c in conflicts:
            print(" -", c)
    else:
        print("\nAucun conflit détecté")