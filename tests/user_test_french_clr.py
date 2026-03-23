from config.grammar_french import french_compound2
from parsers.clr.automaton import build_clr_automaton
from parsers.clr.table import build_clr_table
from parsers.clr.parser import parse_clr


def main():
    g = french_compound2

    auto = build_clr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )

    table = build_clr_table(auto)

    if table["conflicts"]:
        print("La grammaire n'est pas CLR : conflits détectés.")
        for c in table["conflicts"]:
            print(" -", c)
        return

    sentence = input("Entrez une phrase à parser : ").strip().lower()

    if not sentence:
        print("Phrase vide.")
        return

    tokens = sentence.split()

    print("\nTokens =", tokens)

    result = parse_clr(
        tokens,
        table,
        start_state=0,
        empty=g["empty"],
        debug=True
    )

    print("\nAccepted =", result["accepted"])


if __name__ == "__main__":
    main()