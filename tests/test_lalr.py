from config.grammar_examples import grammar_lalr_ok_not_slr, grammar_clr_ok_not_lalr
from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table, print_lalr_table
from parsers.lalr.parser import parse_lalr

g = grammar_clr_ok_not_lalr

auto = build_lalr_automaton(
    g["axiom"],
    g["nterm"],
    g["rules"],
    g["empty"]
)

table = build_lalr_table(auto)
print_lalr_table(table)

if table["conflicts"]:
    print("La grammaire n'est pas LALR : conflits détectés.")
else:
    res = parse_lalr(g["word"], table, empty=g["empty"], debug=True)
    print("\nAccepted =", res["accepted"])