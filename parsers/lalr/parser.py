"""
Parser LALR.

IMPORTANT :
- Le parsing (pile + shift/reduce) est identique à LR(0) / SLR / CLR.
- La seule différence se trouve dans la table fournie (table LALR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : build_lalr_table(...) renvoie ACTION/GOTO/rules

La logique de parsing est encapsulée dans la classe LRParser du module common.
"""

from parsers.common.parser_base import parse_with_table


def parse_lalr(word, table_result, start_state=0, empty="\u03b5", debug=True):
    """
    Parser LALR utilisant une table ACTION/GOTO.
    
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