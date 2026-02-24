"""
Construit la table CLR (LR(1)) à partir de l'automate CLR.
"""

def rule_to_str(rule):
    return f"{rule['left']} -> {' '.join(rule['right'])}"

def index_rules(rules):
    """
    Mapping (left, tuple(right)) -> index de règle.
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
    Remplit ACTION[i][a]. Si déjà rempli différemment => conflit.
    """
    current = action[i].get(a, "")
    if current == "" or current == value:
        action[i][a] = value
    else:
        conflicts.append(f"Conflit ACTION[{i}][{a}] : {current} vs {value}")


def set_goto(goto, i, A, j, conflicts):
    """
    Remplit GOTO[i][A]. Si déjà rempli différemment => conflit.
    """
    current = goto[i].get(A, "")
    if current == "" or current == j:
        goto[i][A] = j
    else:
        conflicts.append(f"Conflit GOTO[{i}][{A}] : {current} vs {j}")


def build_clr_table(automaton):
    """
    Construit ACTION et GOTO CLR (LR(1)).

    automaton doit contenir :
    - states : list[set(LR1Item)]
    - transitions : dict {(i, X): j}
    - rules : règles augmentées
    - term : set terminaux
    - nterm : set non-terminaux
    - start_symbol : S' (axiome augmenté)

    Retour :
    {
      "ACTION": action,
      "GOTO": goto,
      "conflicts": conflicts,
      "rules": rules
    }
    """

    states = automaton["states"]
    transitions = automaton["transitions"]
    rules = automaton["rules"]
    start_prime = automaton["start_symbol"]
    term = automaton["term"]
    nterm = automaton["nterm"]

    rule_index = index_rules(rules)

    action, goto_tbl = init_tables(len(states), term, nterm)
    conflicts = []

    # --------------------------------------------------------
    # 1) SHIFT + GOTO depuis transitions
    # --------------------------------------------------------
    for (i, X), j in transitions.items():
        if X in term:
            set_action(action, i, X, f"s{j}", conflicts)
        elif X in nterm:
            set_goto(goto_tbl, i, X, j, conflicts)

    # --------------------------------------------------------
    # 2) REDUCE + ACCEPT depuis items complets
    # --------------------------------------------------------
    for i, state in enumerate(states):
        for item in state:
            if item.is_complete():
                A = item.left
                alpha = tuple(item.right)
                la = item.lookahead  # lookahead LR(1)

                # ACCEPT : S' -> S • , $
                if A == start_prime and la == "$":
                    set_action(action, i, "$", "acc", conflicts)
                    continue

                # REDUCE : A -> alpha • , la  (A != S')
                if A != start_prime:
                    k = rule_index.get((A, alpha), None)
                    if k is None:
                        conflicts.append(f"Règle introuvable pour réduction: {A} -> {' '.join(alpha)}")
                        continue

                    # CLR : reduce uniquement sur le lookahead (la)
                    set_action(action, i, la, f"r{k}", conflicts)

    return {
        "ACTION": action,
        "GOTO": goto_tbl,
        "conflicts": conflicts,
        "rules": rules
    }


def print_clr_table(table_result):
    """
    Affiche la table CLR.
    """
    action = table_result["ACTION"]
    goto_tbl = table_result["GOTO"]
    conflicts = table_result["conflicts"]
    rules = table_result["rules"]

    print("===== RÈGLES (index) =====")
    for i, r in enumerate(rules):
        print(f"{i}: {rule_to_str(r)}")

    print("\n===== ACTION (CLR) =====")
    terms = list(action[0].keys())
    print("state | " + " | ".join(f"{t:>6}" for t in terms))
    print("-" * (7 + 9 * len(terms)))

    for i in range(len(action)):
        row = " | ".join(f"{action[i][t]:>6}" for t in terms)
        print(f"{i:>5} | {row}")

    print("\n===== GOTO (CLR) =====")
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