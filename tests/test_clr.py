from config.grammar_examples import grammar_clr_ok_not_lalr
from parsers.clr.automaton import build_clr_automaton
from parsers.clr.table import build_clr_table, print_clr_table
from parsers.clr.parser import parse_clr

g = grammar_clr_ok_not_lalr

auto = build_clr_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

table_res = build_clr_table(auto)

print_clr_table(table_res)

if table_res["conflicts"]:
    print("La grammaire n'est pas CLR : conflits détectés.")
else:
    result = parse_clr(g["word"], table_res, start_state=0, empty=g["empty"], debug=True)
    print("\nAccepted =", result["accepted"])