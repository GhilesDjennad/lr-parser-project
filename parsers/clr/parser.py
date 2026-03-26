from core.parse_tree import Node


# ============================================================
# Fonctions de génération - mode normal
# ============================================================

def f_phrase_normal(t):
    sujet, verbe, complement = t
    return f"{sujet} {verbe} {complement}".strip()


def f_complement_gn_normal(t):
    return t[0]


def f_complement_que_phrase_normal(t):
    return f"que {t[1]}".strip()


def f_sujet_gn_normal(t):
    return t[0]


def f_gn_nomp_normal(t):
    return t[0]


def f_gn_article_nomc_normal(t):
    return f"{t[0]} {t[1]}".strip()


# ============================================================
# Fonctions de génération - mode Yoda
# ============================================================

def f_phrase_yoda(t):
    sujet, verbe, complement = t
    return f"{complement} {sujet} {verbe}".strip()


def f_complement_gn_yoda(t):
    return t[0]


def f_complement_que_phrase_yoda(t):
    return f"que {t[1]}".strip()


def f_sujet_gn_yoda(t):
    return t[0]


def f_gn_nomp_yoda(t):
    return t[0]


def f_gn_article_nomc_yoda(t):
    return f"{t[0]} {t[1]}".strip()


# ============================================================
# Fonction identité
# ============================================================

def f_identity(t):
    return t[0] if t else ""


# ============================================================
# Dictionnaires des fonctions attachées aux règles
# ============================================================

RULE_ACTIONS_NORMAL = {
    ("PHRASE", ("SUJET", "VERBE", "COMPLEMENT")): f_phrase_normal,
    ("COMPLEMENT", ("GN",)): f_complement_gn_normal,
    ("COMPLEMENT", ("que", "PHRASE")): f_complement_que_phrase_normal,
    ("SUJET", ("GN",)): f_sujet_gn_normal,
    ("GN", ("NOMP",)): f_gn_nomp_normal,
    ("GN", ("ARTICLE", "NOMC")): f_gn_article_nomc_normal,
}

RULE_ACTIONS_YODA = {
    ("PHRASE", ("SUJET", "VERBE", "COMPLEMENT")): f_phrase_yoda,
    ("COMPLEMENT", ("GN",)): f_complement_gn_yoda,
    ("COMPLEMENT", ("que", "PHRASE")): f_complement_que_phrase_yoda,
    ("SUJET", ("GN",)): f_sujet_gn_yoda,
    ("GN", ("NOMP",)): f_gn_nomp_yoda,
    ("GN", ("ARTICLE", "NOMC")): f_gn_article_nomc_yoda,
}


def get_rule_actions(mode="normal"):
    if mode == "yoda":
        return RULE_ACTIONS_YODA
    return RULE_ACTIONS_NORMAL


def apply_rule_action(A, rhs, values, rule_actions, empty="\u03b5"):
    if len(rhs) == 1 and rhs[0] == empty:
        return ""

    key = (A, tuple(rhs))

    if key in rule_actions:
        return rule_actions[key](values)

    if len(values) == 1:
        return f_identity(values)

    return " ".join(values).strip()


def parse_clr_with_tree(
    word,
    table_result,
    start_state=0,
    empty="\u03b5",
    debug=True,
    mode="normal"
):
    """
    Parser CLR + construction d'un arbre syntaxique + génération de texte.

    Modes disponibles :
    - mode="normal" : reconstruit la phrase française normale
    - mode="yoda"   : traduit en style maître Yoda

    Retour :
    {
      "accepted": bool,
      "tree": Node | None,
      "translation": str | None,
      "steps": list[str]
    }
    """

    action_table = table_result["ACTION"]
    goto_table = table_result["GOTO"]
    rules = table_result["rules"]

    rule_actions = get_rule_actions(mode)

    inp = list(word) + ["$"]
    i = 0

    state_stack = [start_state]
    node_stack = []
    value_stack = []

    steps = []

    def log(msg: str):
        steps.append(msg)
        if debug:
            print(msg)

    log(f"===== PARSING CLR (mode={mode}, avec arbre + génération) =====")
    log(f"Input = {inp}")

    while True:
        s = state_stack[-1]
        a = inp[i]

        act = action_table[s].get(a, "")

        log(f"\nEtats={state_stack} | reste={inp[i:]} | ACTION[{s}][{a}] = {act}")

        # ------------------------------------------------
        # ERREUR
        # ------------------------------------------------
        if act == "":
            log(f"[ERREUR] Aucune action pour (state={s}, symbol={a})")
            return {
                "accepted": False,
                "tree": None,
                "translation": None,
                "steps": steps
            }

        # ------------------------------------------------
        # ACCEPT
        # ------------------------------------------------
        if act == "acc":
            root = node_stack[-1] if node_stack else None
            translation = value_stack[-1] if value_stack else ""
            log("[OK] ACCEPT")
            log(f"Résultat = {translation}")
            return {
                "accepted": True,
                "tree": root,
                "translation": translation,
                "steps": steps
            }

        # ------------------------------------------------
        # SHIFT
        # ------------------------------------------------
        if act.startswith("s"):
            j = int(act[1:])
            log(f"SHIFT -> push state {j}, consume '{a}'")

            state_stack.append(j)
            node_stack.append(Node(label=a))
            value_stack.append(a)

            i += 1
            continue

        # ------------------------------------------------
        # REDUCE
        # ------------------------------------------------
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

            # dépiler états
            for _ in range(pop_len):
                state_stack.pop()

            # dépiler noeuds
            children = []
            for _ in range(pop_len):
                children.append(node_stack.pop())
            children.reverse()

            # dépiler valeurs sémantiques
            values = []
            for _ in range(pop_len):
                values.append(value_stack.pop())
            values.reverse()

            # construire noeud parent
            if pop_len == 0:
                parent = Node(label=A, children=[Node(label=empty)])
            else:
                parent = Node(label=A, children=children)

            # calcul sémantique
            parent_value = apply_rule_action(A, rhs, values, rule_actions, empty)

            # goto
            s2 = state_stack[-1]
            t = goto_table[s2].get(A, "")
            if t == "":
                log(f"[ERREUR] GOTO[{s2}][{A}] non défini après réduction")
                return {
                    "accepted": False,
                    "tree": None,
                    "translation": None,
                    "steps": steps
                }

            log(f"GOTO -> push state {t} (depuis state {s2} avec {A})")
            state_stack.append(t)
            node_stack.append(parent)
            value_stack.append(parent_value)
            continue

        # ------------------------------------------------
        # Action inconnue
        # ------------------------------------------------
        log(f"[ERREUR] Action inconnue : {act}")
        return {
            "accepted": False,
            "tree": None,
            "translation": None,
            "steps": steps
        }


# Alias pour compatibilité avec les tests
parse_clr = parse_clr_with_tree