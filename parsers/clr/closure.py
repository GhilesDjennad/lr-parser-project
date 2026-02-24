from parsers.clr.items import LR1Item
from first_follow.first import first_of_sequence

""" 
Closure LR(1) (Canonical LR(1)).
L'algorithme de closure LR(1) est similaire à celui de closure LR(0), mais il prend en compte les lookaheads.

Si on a un item de la forme :
A → α • B β , a (où a est un lookahead)

Si B est non-terminal, on ajoute les nouveaux items B → • γ, b pour chaque production B → γ

Où b appartient à FIRST(β a) (c'est-à-dire FIRST de la séquence formée par β suivi du lookahead a).
"""

def closure_lr1(items, rules, nterm, first, empty):
    """
    closure LR(1)

    items : set(LR1Item)
    rules : liste de règles
    nterm : set des non-terminaux
    first : dict FIRST
    empty : symbole ε
    """

    closure_set = set(items)
    changed = True

    while changed:
        changed = False

        for item in list(closure_set):
            B = item.next_symbol()

            # Si le symbole après le point est un non-terminal
            if B is not None and B in nterm:

                # β = ce qu'il y a après B
                beta = item.right[item.dot + 1:]

                # βa
                sequence = beta + [item.lookahead]

                # FIRST(βa)
                lookaheads = first_of_sequence(sequence, first, empty)

                # Pour chaque règle B → γ
                for rule in rules:
                    if rule["left"] == B:

                        for la in lookaheads:
                            new_item = LR1Item(B, rule["right"], 0, la)

                            if new_item not in closure_set:
                                closure_set.add(new_item)
                                changed = True

    return closure_set