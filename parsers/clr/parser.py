"""
Parser CLR basé sur une table ACTION/GOTO (CLR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_clr_table(auto) contenant ACTION, GOTO, rules
- start_state : généralement 0
- empty : symbole epsilon

Principe :
- pile d'états
- symbole courant = input[i]
- ACTION[state][symbol] détermine :
  - sX : shift
  - rK : reduce
  - acc: accept
  - "" : erreur
"""

def parse_clr(word, table_result, start_state=0, empty="\u03b5", debug=True):
    action_table = table_result["ACTION"]
    goto_table = table_result["GOTO"]
    rules = table_result["rules"]

    inp = list(word) + ["$"]
    i = 0

    # Pile d'états
    stack = [start_state]

    steps = []

    def log(msg):
        if debug:
            print(msg)
        steps.append(msg)

    log("===== PARSING CLR (LR(1)) =====")
    log(f"Input = {inp}")

    while True:
        s = stack[-1]
        a = inp[i]

        if a not in action_table[s]:
            log(f"[ERREUR] Symbole '{a}' non présent dans ACTION[{s}]")
            return {"accepted": False, "steps": steps}

        act = action_table[s][a]

        log(f"\nPile états = {stack} | reste = {inp[i:]} | ACTION[{s}][{a}] = {act}")

        # -----------------------
        # ERREUR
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
        # SHIFT
        # -----------------------
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")
            stack.append(j)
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

            # Pop length
            if len(rhs) == 1 and rhs[0] == empty:
                pop_len = 0
            else:
                pop_len = len(rhs)

            for _ in range(pop_len):
                if not stack:
                    log("[ERREUR] Pile vide pendant reduce")
                    return {"accepted": False, "steps": steps}
                stack.pop()

            s2 = stack[-1]

            if A not in goto_table[s2] or goto_table[s2][A] == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {"accepted": False, "steps": steps}

            t = goto_table[s2][A]
            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            stack.append(t)
            continue

        log(f"[ERREUR] Action inconnue : {act}")
        return {"accepted": False, "steps": steps}