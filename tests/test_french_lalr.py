"""
Tests de la mini-grammaire française avec le parseur LALR.

Même logique que CLR :
- phrases valides => ACCEPT
- phrases invalides => REFUSE

LALR est plus compact que CLR (fusion d'états),
mais peut réintroduire des conflits selon la grammaire.
"""

from config.grammar_french import french_compound, french_tests_ok, french_tests_ko

from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table
from parsers.lalr.parser import parse_lalr


def build_parser_objects(grammar):
    """
    Construit l'automate LALR + la table LALR à partir de la grammaire.
    """
    auto = build_lalr_automaton(
        axiom=grammar["axiom"],
        nterm=grammar["nterm"],
        rules=grammar["rules"],
        empty=grammar["empty"],
    )

    table = build_lalr_table(auto)

    return auto, table


def run_one(sentence, table, empty, debug=False):
    """
    Lance le parsing d'une phrase tokenisée.
    """
    res = parse_lalr(sentence, table, start_state=0, empty=empty, debug=debug)
    return res["accepted"]


def main():
    grammar = french_compound
    empty = grammar["empty"]

    print("===== TEST FRENCH (LALR) =====")

    # 1) Construction automate + table
    auto, table = build_parser_objects(grammar)

    # Afficher conflits éventuels
    if table["conflicts"]:
        print("\nConflits détectés dans la table LALR :")
        for c in table["conflicts"]:
            print(" -", c)
    else:
        print("\nAucun conflit dans la table LALR")

    # 2) Tests OK
    print("\n--- Phrases ACCEPTÉES attendues ---")
    ok_all = True
    for sent in french_tests_ok:
        accepted = run_one(sent, table, empty, debug=False)
        print(f"Phrase: {' '.join(sent):<60} => {accepted}")
        if not accepted:
            ok_all = False

    # 3) Tests KO
    print("\n--- Phrases REFUSÉES attendues ---")
    ko_all = True
    for sent in french_tests_ko:
        accepted = run_one(sent, table, empty, debug=False)
        print(f"Phrase: {' '.join(sent):<60} => {accepted}")
        if accepted:
            ko_all = False

    # Résumé
    print("\n===== RÉSUMÉ (LALR) =====")
    print("OK phrases :", "Tout est OK" if ok_all else "Y a des erreurs")
    print("KO phrases :", "Tout est OK" if ko_all else "Y a des erreurs")

if __name__ == "__main__":
    main()