"""
Construit la table LR(0) à partir de l'automate LR(0).

Entrée attendue : un dictionnaire "automaton" produit par build_lr0_automaton
avec au minimum :
- automaton["states"] : liste d'états, chaque état = set(Item)
- automaton["transitions"] : dict {(i, X): j}
- automaton["rules"] : liste des règles (augmentées) dans l'ordre
- automaton["term"] : set des terminaux (sans ε)
- automaton["nterm"] : set des non-terminaux (incluant le start_prime)
- automaton["start_symbol"] : ex "E'"
"""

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
        # Conflit : on signale mais on ne remplace pas l'action déjà présente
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
        # Conflit : on signale mais on ne remplace pas le goto déjà présent
        conflicts.append(f"Conflit GOTO[{i}][{A}] : {current} vs {j}")

def build_lr0_table(automaton):
    """
    Construit ACTION et GOTO LR(0) + liste de conflits éventuels.

    Retour :
    {
      "ACTION": action,   # list[dict]
      "GOTO": goto,       # list[dict]
      "conflicts": conflicts
    }
    """

    states = automaton["states"]
    transitions = automaton["transitions"]
    rules = automaton["rules"]              # règles augmentées
    start_prime = automaton["start_symbol"] # ex "E'"
    term = automaton["term"]
    nterm = automaton["nterm"]

    # Pour retrouver rapidement le numéro d'une règle à partir d'un item terminé
    rule_index = index_rules(rules)

    # Init tables
    action, goto_tbl = init_tables(len(states), term, nterm)

    conflicts = []

    # --------------------------------------------------------
    # 1) Remplir SHIFT + GOTO à partir des transitions
    # --------------------------------------------------------
    for (i, X), j in transitions.items():
        if X in term:
            # terminal => SHIFT
            set_action(action, i, X, f"s{j}", conflicts)
        elif X in nterm:
            # non-terminal => GOTO
            set_goto(goto_tbl, i, X, j, conflicts)

    # --------------------------------------------------------
    # 2) Remplir REDUCE + ACCEPT à partir des items complets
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
                # numéro de règle
                k = rule_index.get((A, alpha), None)
                if k is None:
                    # Ça ne devrait pas arriver si l'automate et rules sont cohérents
                    conflicts.append(f"Règle introuvable pour réduction: {A} -> {' '.join(alpha)}")
                    continue

                # LR(0) : réduction sur TOUS les terminaux + $
                for a in list(action[i].keys()):
                    set_action(action, i, a, f"r{k}", conflicts)

    return {
        "ACTION": action,
        "GOTO": goto_tbl,
        "conflicts": conflicts,
        "rules": rules
    }


def print_lr0_table(table_result):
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

    print("\n===== ACTION =====")
    terms = list(action[0].keys())
    print("state | " + " | ".join(f"{t:>6}" for t in terms))
    print("-" * (7 + 9 * len(terms)))

    for i in range(len(action)):
        row = " | ".join(f"{action[i][t]:>6}" for t in terms)
        print(f"{i:>5} | {row}")

    print("\n===== GOTO =====")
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