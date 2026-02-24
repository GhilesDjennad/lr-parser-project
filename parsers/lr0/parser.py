"""
Parser LR(0) basé sur une table ACTION/GOTO.

Entrées :
- word : liste de tokens (ex: ["id", "+", "id"])
- table_result : résultat de build_lr0_table(auto) contenant ACTION, GOTO, rules
- start_state : généralement 0

La logique de parsing est encapsulée dans la classe LRParser du module common.
"""

from parsers.common.parser_base import parse_with_table


def parse_lr0(word, table_result, start_state=0, debug=True):
    """
    Parser LR(0) utilisant une table ACTION/GOTO.
    
    Args:
        word: liste de tokens
        table_result: dict avec "ACTION", "GOTO", "rules"
        start_state: état initial (généralement 0)
        debug: afficher les étapes
    
    Returns:
        dict avec "accepted" (bool) et "steps" (list)
    """
    return parse_with_table(word, table_result, start_state, empty="ε", debug=debug)