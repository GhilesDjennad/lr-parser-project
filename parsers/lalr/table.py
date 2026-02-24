"""
Construction de la table LALR (ACTION / GOTO).

Important :
- Une fois qu'on a un automate LALR (états fusionnés), on fait la table
  exactement comme CLR :

SHIFT :
  si transition (i, a) -> j avec 'a' terminal
  ACTION[i][a] = s j

GOTO :
  si transition (i, A) -> j avec 'A' non-terminal
  GOTO[i][A] = j

REDUCE :
  si état i contient un item complet :
      A -> α • , la
  alors ACTION[i][la] = rK   (K = numéro de la règle A -> α)
  -> réduit uniquement sur le lookahead associé

ACCEPT :
  si état i contient :
      S' -> S • , $
  alors ACTION[i]['$'] = acc

Conflits :
- shift/reduce
- reduce/reduce
sont détectés si une case ACTION est déjà remplie différemment.
"""

def rule_to_str(rule):
    """Affichage simple d'une règle."""
    return f"{rule['left']} -> {' '.join(rule['right'])}"


def index_rules(rules):
    """
    Construit un mapping:
        (left, tuple(right)) -> index

    Utile pour retrouver le numéro de règle lors d'une réduction.
    """
    mp = {}
    for i, r in enumerate(rules):
        mp[(r["left"], tuple(r["right"]))] = i
    return mp


def init_tables(n_states, term, nterm):
    """
    Initialise ACTION et GOTO avec des cases vides.

    ACTION : list[dict]
      action[i][terminal_or_$] = "" ou "sX" ou "rK" ou "acc"

    GOTO : list[dict]
      goto[i][non_terminal] = "" ou int
    """
    term_with_dollar = sorted(set(term) | {"$"})
    nterm_sorted = sorted(nterm)

    action = []
    goto = []

    for _ in range(n_states):
        action.append({t: "" for t in term_with_dollar})
        goto.append({A: "" for A in nterm_sorted})

    return action, goto


def set_action(action, i, a, value, conflicts):
    """
    Écrit ACTION[i][a] = value.
    Si déjà rempli différemment => conflit.
    """
    current = action[i].get(a, "")
    if current == "" or current == value:
        action[i][a] = value
    else:
        conflicts.append(f"Conflit ACTION[{i}][{a}] : {current} vs {value}")


def set_goto(goto_tbl, i, A, j, conflicts):
    """
    Écrit GOTO[i][A] = j.
    Si déjà rempli différemment => conflit.
    """
    current = goto_tbl[i].get(A, "")
    if current == "" or current == j:
        goto_tbl[i][A] = j
    else:
        conflicts.append(f"Conflit GOTO[{i}][{A}] : {current} vs {j}")


def build_lalr_table(automaton):
    """
    Construit ACTION/GOTO LALR à partir de l'automate LALR.

    automaton contient :
    - states : list[set(LR1Item)]
    - transitions : dict {(i, X): j}
    - rules : règles augmentées
    - term : set terminaux
    - nterm : set non-terminaux (incluant start_prime)
    - start_symbol : start_prime (ex: "E'")

    Retour :
    {
      "ACTION": action,
      "GOTO": goto_tbl,
      "conflicts": conflicts,
      "rules": rules
    }
    """
    states = automaton["states"]
    transitions = automaton["transitions"]
    rules = automaton["rules"]
    term = automaton["term"]
    nterm = automaton["nterm"]
    start_prime = automaton["start_symbol"]

    rule_index = index_rules(rules)
    action, goto_tbl = init_tables(len(states), term, nterm)
    conflicts = []

    # --------------------------------------------------------
    # 1) SHIFT + GOTO via transitions
    # --------------------------------------------------------
    for (i, X), j in transitions.items():
        if X in term:
            # terminal => SHIFT
            set_action(action, i, X, f"s{j}", conflicts)
        elif X in nterm:
            # non-terminal => GOTO
            set_goto(goto_tbl, i, X, j, conflicts)

    # --------------------------------------------------------
    # 2) REDUCE + ACCEPT via items complets
    # --------------------------------------------------------
    for i, state in enumerate(states):
        for item in state:
            if item.is_complete():
                A = item.left
                alpha = tuple(item.right)
                la = item.lookahead

                # ACCEPT : S' -> S • , $
                if A == start_prime and la == "$":
                    set_action(action, i, "$", "acc", conflicts)
                    continue

                # REDUCE : A -> alpha • , la
                if A != start_prime:
                    k = rule_index.get((A, alpha), None)
                    if k is None:
                        conflicts.append(f"Règle introuvable: {A} -> {' '.join(alpha)}")
                        continue
                    set_action(action, i, la, f"r{k}", conflicts)

    return {
        "ACTION": action,
        "GOTO": goto_tbl,
        "conflicts": conflicts,
        "rules": rules
    }


def print_lalr_table(table_result):
    """
    Affiche la table LALR.
    """
    action = table_result["ACTION"]
    goto_tbl = table_result["GOTO"]
    conflicts = table_result["conflicts"]
    rules = table_result["rules"]

    print("===== RÈGLES (index) =====")
    for i, r in enumerate(rules):
        print(f"{i}: {rule_to_str(r)}")

    print("\n===== ACTION (LALR) =====")
    terms = list(action[0].keys())
    print("state | " + " | ".join(f"{t:>6}" for t in terms))
    print("-" * (7 + 9 * len(terms)))
    for i in range(len(action)):
        row = " | ".join(f"{action[i][t]:>6}" for t in terms)
        print(f"{i:>5} | {row}")

    print("\n===== GOTO (LALR) =====")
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