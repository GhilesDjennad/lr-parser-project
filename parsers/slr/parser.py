"""
Parser SLR basé sur une table ACTION/GOTO (SLR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_slr_table(auto, axiom, empty)
  contenant ACTION, GOTO, rules
- start_state : généralement 0

Principe :
- Une pile d'états (ex: [0, 3, 7, ...])
- Un pointeur i sur le mot d'entrée
- À chaque étape :
  - lire l'état en haut de pile s
  - lire le symbole courant a = word[i]
  - action = ACTION[s][a]
    - "sX" : shift -> empiler X, avancer i
    - "rK" : reduce par règle K -> pop |rhs| états, goto, push
    - "acc": accept
    - ""   : erreur

Différence avec LR(0) :
- aucune dans le parser lui-même,
- la différence est dans la table (reduce seulement sur FOLLOW).
"""

def parse_slr(word, table_result, start_state=0, empty="\u03b5", debug=True):
    action_table = table_result["ACTION"]  # list[dict]
    goto_table = table_result["GOTO"]      # list[dict]
    rules = table_result["rules"]          # list of productions (augmentées)

    # Copier le mot et ajouter le marqueur de fin
    inp = list(word) + ["$"]
    i = 0

    # Pile d'états (LR : on stocke les états)
    stack = [start_state]

    steps = []

    def log(msg):
        if debug:
            print(msg)
        steps.append(msg)

    log("===== PARSING SLR =====")
    log(f"Input = {inp}")

    while True:
        s = stack[-1]      # état courant
        a = inp[i]         # symbole courant

        if a not in action_table[s]:
            log(f"[ERREUR] Symbole '{a}' non présent dans ACTION[{s}]")
            return {"accepted": False, "steps": steps}

        act = action_table[s][a]  # ex: "s5", "r2", "acc", ""

        log(f"\nPile états = {stack} | reste = {inp[i:]} | ACTION[{s}][{a}] = {act}")

        # ----------------------------------------------------
        # ERREUR : case vide
        # ----------------------------------------------------
        if act == "":
            log(f"[ERREUR] Aucune action définie pour (state={s}, symbol={a})")
            return {"accepted": False, "steps": steps}

        # ----------------------------------------------------
        # ACCEPT
        # ----------------------------------------------------
        if act == "acc":
            log("[OK] ACCEPT")
            return {"accepted": True, "steps": steps}

        # ----------------------------------------------------
        # SHIFT
        # ----------------------------------------------------
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")
            stack.append(j)
            i += 1
            continue

        # ----------------------------------------------------
        # REDUCE
        # ----------------------------------------------------
        if act.startswith("r"):
            k = int(act[1:])
            rule = rules[k]
            A = rule["left"]
            rhs = rule["right"]

            log(f"REDUCE r{k}: {A} -> {' '.join(rhs)}")

            # Longueur à dépiler = |rhs|, sauf si rhs = [ε]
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