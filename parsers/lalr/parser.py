# ============================================================
# parsers/lalr/parser.py  (AJOUT)
# ============================================================

from core.parse_tree import Node


def parse_lalr_with_tree(word, table_result, start_state=0, empty="\u03b5", debug=True):
    """
    Parser LALR + construction d'un arbre syntaxique.

    Même algorithme LR que d'habitude, MAIS :
    - on maintient une pile de noeuds (node_stack) en parallèle
    - SHIFT : push feuille token
    - REDUCE : pop k noeuds, créer parent A, push parent
    - ACCEPT : node_stack[-1] = racine

    Retour :
    {
      "accepted": bool,
      "tree": Node | None,
      "steps": list[str]
    }
    """

    action_table = table_result["ACTION"]
    goto_table = table_result["GOTO"]
    rules = table_result["rules"]

    inp = list(word) + ["$"]  # fin d'entrée
    i = 0

    # pile d'états
    state_stack = [start_state]

    # pile de noeuds (mêmes "pops" que les réductions)
    node_stack = []

    steps = []

    def log(msg: str):
        steps.append(msg)
        if debug:
            print(msg)

    log("===== PARSING LALR (avec arbre) =====")
    log(f"Input = {inp}")

    while True:
        s = state_stack[-1]     # état courant
        a = inp[i]              # token courant

        act = action_table[s].get(a, "")

        log(f"\nEtats={state_stack} | reste={inp[i:]} | ACTION[{s}][{a}] = {act}")

        # -----------------------
        # ERREUR
        # -----------------------
        if act == "":
            log(f"[ERREUR] Aucune action pour (state={s}, symbol={a})")
            return {"accepted": False, "tree": None, "steps": steps}

        # -----------------------
        # ACCEPT
        # -----------------------
        if act == "acc":
            root = node_stack[-1] if node_stack else None
            log("[OK] ACCEPT")
            return {"accepted": True, "tree": root, "steps": steps}

        # -----------------------
        # SHIFT
        # -----------------------
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")

            # push nouvel état
            state_stack.append(j)

            # push feuille token
            node_stack.append(Node(label=a))

            # consommer token
            i += 1
            continue

        # -----------------------
        # REDUCE
        # -----------------------
        if act.startswith("r"):
            k = int(act[1:])
            rule = rules[k]
            A = rule["left"]
            rhs = rule["right"]

            log(f"REDUCE r{k}: {A} -> {' '.join(rhs)}")

            # combien dépiler ?
            # epsilon => 0
            if len(rhs) == 1 and rhs[0] == empty:
                pop_len = 0
            else:
                pop_len = len(rhs)

            # dépiler pop_len états
            for _ in range(pop_len):
                state_stack.pop()

            # dépiler pop_len noeuds (enfants)
            children = []
            for _ in range(pop_len):
                children.append(node_stack.pop())
            children.reverse()  # remettre dans l'ordre gauche->droite

            # créer noeud parent
            if pop_len == 0:
                parent = Node(label=A, children=[Node(label=empty)])
            else:
                parent = Node(label=A, children=children)

            # GOTO
            s2 = state_stack[-1]
            t = goto_table[s2].get(A, "")

            if t == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {"accepted": False, "tree": None, "steps": steps}

            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            state_stack.append(t)

            # empiler le parent dans node_stack
            node_stack.append(parent)

            continue

        # -----------------------
        # Action inconnue
        # -----------------------
        log(f"[ERREUR] Action inconnue : {act}")
        return {"accepted": False, "tree": None, "steps": steps}
    
# Alias pour compatibilité avec les tests
parse_lalr = parse_lalr_with_tree