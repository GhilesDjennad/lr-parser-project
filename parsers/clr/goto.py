from parsers.clr.closure import closure_lr1
from parsers.clr.items import LR1Item

def goto_lr1(items, symbol, rules, nterm, first, empty):
    """
    Fonction GOTO pour LR(1)

    items : set(LR1Item)
    symbol : symbole X
    rules : grammaire
    nterm : non-terminaux
    first : FIRST
    empty : ε
    """

    moved_items = set()

    # 1) Avancer le point
    for item in items:
        if item.next_symbol() == symbol:
            new_item = item.advance()
            if new_item:
                moved_items.add(new_item)

    # 2) Appliquer closure LR(1)
    if not moved_items:
        return set()

    return closure_lr1(moved_items, rules, nterm, first, empty)