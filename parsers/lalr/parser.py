"""
Parser LALR.

IMPORTANT :
- Le parsing (pile + shift/reduce) est identique à LR(0) / SLR / CLR.
- La seule différence se trouve dans la table fournie (table LALR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : build_lalr_table(...) renvoie ACTION/GOTO/rules
"""

def parse_lalr(word, table_result, start_state=0, empty="\u03b5", debug=True):
    action_table = table_result["ACTION"]
    goto_table = table_result["GOTO"]
    rules = table_result["rules"]

    # On ajoute $ pour marquer la fin de l'entrée
    inp = list(word) + ["$"]
    i = 0

    # Pile d'états (LR stocke uniquement les états)
    stack = [start_state]

    steps = []

    def log(msg):
        if debug:
            print(msg)
        steps.append(msg)

    log("===== PARSING LALR =====")
    log(f"Input = {inp}")

    while True:
        s = stack[-1]  # état courant (top de pile)
        a = inp[i]     # symbole courant

        # Sécurité : symbole pas dans la table
        if a not in action_table[s]:
            log(f"[ERREUR] Symbole '{a}' non présent dans ACTION[{s}]")
            return {"accepted": False, "steps": steps}

        act = action_table[s][a]  # ex "s5", "r2", "acc", ""

        log(f"\nPile états = {stack} | reste = {inp[i:]} | ACTION[{s}][{a}] = {act}")

        # -----------------------
        # ERREUR : case vide
        # -----------------------
        if act == "":
            log(f"[ERREUR] Aucune action définie pour (state={s}, symbol={a})")
            return {"accepted": False, "steps": steps}

        # -----------------------
        # ACCEPT
        # -----------------------
        if act == "acc":
            log("[OK] ACCEPT")
            return {"accepted": True, "steps": steps}

        # -----------------------
        # SHIFT : sX
        # -----------------------
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")
            stack.append(j)
            i += 1
            continue

        # -----------------------
        # REDUCE : rK
        # -----------------------
        if act.startswith("r"):
            k = int(act[1:])
            rule = rules[k]
            A = rule["left"]
            rhs = rule["right"]

            log(f"REDUCE r{k}: {A} -> {' '.join(rhs)}")

            # nb d'états à dépiler = longueur de la partie droite
            if len(rhs) == 1 and rhs[0] == empty:
                pop_len = 0
            else:
                pop_len = len(rhs)

            for _ in range(pop_len):
                if not stack:
                    log("[ERREUR] Pile vide pendant reduce")
                    return {"accepted": False, "steps": steps}
                stack.pop()

            # état après dépilement
            s2 = stack[-1]

            # appliquer GOTO sur le non-terminal A
            if A not in goto_table[s2] or goto_table[s2][A] == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {"accepted": False, "steps": steps}

            t = goto_table[s2][A]
            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            stack.append(t)
            continue

        # Action inconnue
        log(f"[ERREUR] Action inconnue : {act}")
        return {"accepted": False, "steps": steps}