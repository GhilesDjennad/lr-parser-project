# ============================================================
# parsers/clr/parser.py  (AJOUT)
# ============================================================

from core.parse_tree import Node


def parse_clr_with_tree(word, table_result, start_state=0, empty="\u03b5", debug=True):
    """
    Parser CLR + construction d'un arbre syntaxique.

    - SHIFT => feuille token
    - REDUCE => noeud A avec enfants
    - ACCEPT => racine = node_stack[-1]
    """

    action_table = table_result["ACTION"]
    goto_table = table_result["GOTO"]
    rules = table_result["rules"]

    inp = list(word) + ["$"]
    i = 0

    state_stack = [start_state]
    node_stack = []

    steps = []

    def log(msg: str):
        steps.append(msg)
        if debug:
            print(msg)

    log("===== PARSING CLR (avec arbre) =====")
    log(f"Input = {inp}")

    while True:
        s = state_stack[-1]
        a = inp[i]

        act = action_table[s].get(a, "")

        log(f"\nEtats={state_stack} | reste={inp[i:]} | ACTION[{s}][{a}] = {act}")

        if act == "":
            log(f"[ERREUR] Aucune action pour (state={s}, symbol={a})")
            return {"accepted": False, "tree": None, "steps": steps}

        if act == "acc":
            root = node_stack[-1] if node_stack else None
            log("[OK] ACCEPT")
            return {"accepted": True, "tree": root, "steps": steps}

        # SHIFT
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")
            state_stack.append(j)
            node_stack.append(Node(label=a))
            i += 1
            continue

        # REDUCE
        if act.startswith("r"):
            k = int(act[1:])
            rule = rules[k]
            A = rule["left"]
            rhs = rule["right"]

            log(f"REDUCE r{k}: {A} -> {' '.join(rhs)}")

            if len(rhs) == 1 and rhs[0] == empty:
                pop_len = 0
            else:
                pop_len = len(rhs)

            for _ in range(pop_len):
                state_stack.pop()

            children = []
            for _ in range(pop_len):
                children.append(node_stack.pop())
            children.reverse()

            if pop_len == 0:
                parent = Node(label=A, children=[Node(label=empty)])
            else:
                parent = Node(label=A, children=children)

            s2 = state_stack[-1]
            t = goto_table[s2].get(A, "")
            if t == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {"accepted": False, "tree": None, "steps": steps}

            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            state_stack.append(t)
            node_stack.append(parent)
            continue

        log(f"[ERREUR] Action inconnue : {act}")
        return {"accepted": False, "tree": None, "steps": steps}
    
# Alias pour compatibilité avec les tests
parse_clr = parse_clr_with_tree