"""
Parser SLR basé sur une table ACTION/GOTO (SLR).

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_slr_table(auto, axiom, empty)
  contenant ACTION, GOTO, rules
- start_state : généralement 0

La logique de parsing est encapsulée dans la classe LRParser du module common.
"""

from parsers.common.parser_base import parse_with_table


def parse_slr(word, table_result, start_state=0, empty="ε", debug=True):
    """
    Parser SLR utilisant une table ACTION/GOTO.
    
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