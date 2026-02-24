"""
Parser CLR basé sur une table ACTION/GOTO (CLR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_clr_table(auto) contenant ACTION, GOTO, rules
- start_state : généralement 0
- empty : symbole epsilon

La logique de parsing est encapsulée dans la classe LRParser du module common.
"""

from parsers.common.parser_base import parse_with_table


def parse_clr(word, table_result, start_state=0, empty="\u03b5", debug=True):
    """
    Parser CLR (Canonical LR(1)) utilisant une table ACTION/GOTO.
    
    Args:
        word: liste de tokens
        table_result: dict avec "ACTION", "GOTO", "rules"
        start_state: état initial (généralement 0)
        empty: symbole epsilon
        debug: afficher les étapes
    
    Returns:
        dict avec "accepted" (bool) et "steps" (list)
    """
    return parse_with_table(word, table_result, start_state, empty, debug)