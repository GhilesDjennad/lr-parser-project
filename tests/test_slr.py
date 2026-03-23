from config.grammar_examples import grammar_slr_ok_not_lr0, grammar_lalr_ok_not_slr
from parsers.lr0.automaton import build_lr0_automaton
from parsers.slr.table import build_slr_table, print_slr_table
from parsers.slr.parser import parse_slr

g = grammar_lalr_ok_not_slr

auto = build_lr0_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

table_res = build_slr_table(auto, axiom=g["axiom"], empty=g["empty"])
print_slr_table(table_res)

if table_res["conflicts"]:
    print("La grammaire n'est pas SLR : conflits détectés.")
else:
    result = parse_slr(g["word"], table_res, start_state=0, empty=g["empty"], debug=True)
    print("\nAccepted =", result["accepted"])