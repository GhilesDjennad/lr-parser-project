"""
Parser LR(0) basé sur une table ACTION/GOTO.

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_lr0_table(auto) contenant ACTION, GOTO, rules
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
"""

def parse_lr0(word, table_result, start_state=0, debug=True):
    action_table = table_result["ACTION"]  # list[dict]
    goto_table = table_result["GOTO"]      # list[dict]
    rules = table_result["rules"]          # list of productions (augmentées)

    # Copier le mot et ajouter le marqueur de fin
    inp = list(word) + ["$"]
    i = 0

    # Pile d'états (LR : on stocke les états, pas les symboles)
    stack = [start_state]

    # Trace des actions (utile pour debug et pour le rendu final)
    steps = []

    def log(msg):
        if debug:
            print(msg)
        steps.append(msg)

    log("===== PARSING LR(0) =====")
    log(f"Input = {inp}")

    while True:
        s = stack[-1]      # état courant
        a = inp[i]         # symbole courant

        # Sécurités : symbole pas dans la table => erreur
        if a not in action_table[s]:
            log(f"[ERREUR] Symbole '{a}' non présent dans ACTION[{s}]")
            return {"accepted": False, "steps": steps}

        act = action_table[s][a]  # ex: "s5", "r2", "acc", ""

        log(f"\nPile états = {stack} | reste = {inp[i:]} | ACTION[{s}][{a}] = {act}")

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

            # Taille à dépiler = nombre de symboles à droite (sauf si ε)
            # Ici, dans ton projet, ε est représenté par "\u03b5".
            # En LR(0) classique, on n'a généralement pas ε dans cette grammaire,
            # mais on gère quand même le cas.
            if len(rhs) == 1 and rhs[0] == "\u03b5":
                pop_len = 0
            else:
                pop_len = len(rhs)

            # pop pop_len états
            for _ in range(pop_len):
                if len(stack) == 0:
                    log("[ERREUR] Pile vide pendant reduce")
                    return {"accepted": False, "steps": steps}
                stack.pop()

            # état après pop
            s2 = stack[-1]

            # aller via GOTO
            if A not in goto_table[s2] or goto_table[s2][A] == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {"accepted": False, "steps": steps}

            t = goto_table[s2][A]
            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            stack.append(t)
            continue

        # Si on arrive ici : action inconnue
        log(f"[ERREUR] Action inconnue : {act}")
        return {"accepted": False, "steps": steps}