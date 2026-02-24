"""
Tests de la mini-grammaire française avec le parseur CLR (LR(1)).

On teste :
- des phrases valides (french_tests_ok) => doivent être ACCEPT
- des phrases invalides (french_tests_ko) => doivent être REFUSE

Important :
- CLR est généralement le plus robuste (moins de conflits).
"""

from config.grammar_french import french_compound, french_tests_ok, french_tests_ko

from parsers.clr.automaton import build_clr_automaton
from parsers.clr.table import build_clr_table
from parsers.clr.parser import parse_clr


def build_parser_objects(grammar):
    """
    Construit l'automate CLR + la table CLR à partir de la grammaire.
    """
    auto = build_clr_automaton(
        axiom=grammar["axiom"],
        nterm=grammar["nterm"],
        rules=grammar["rules"],
        empty=grammar["empty"],
    )

    table = build_clr_table(auto)

    return auto, table


def run_one(sentence, table, empty, debug=False):
    """
    Lance le parsing d'une phrase tokenisée.
    """
    res = parse_clr(sentence, table, start_state=0, empty=empty, debug=debug)
    return res["accepted"]


def main():
    grammar = french_compound
    empty = grammar["empty"]

    print("===== TEST FRENCH (CLR) =====")

    # 1) Construction automate + table
    auto, table = build_parser_objects(grammar)

    # Afficher conflits éventuels
    if table["conflicts"]:
        print("\nConflits détectés dans la table CLR :")
        for c in table["conflicts"]:
            print(" -", c)
    else:
        print("\nAucun conflit dans la table CLR")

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
    print("\n===== RÉSUMÉ (CLR) =====")
    print("OK phrases :", "Tout est OK" if ok_all else "Y a des erreurs")
    print("KO phrases :", "Tout est OK" if ko_all else "Y a des erreurs")

if __name__ == "__main__":
    main()