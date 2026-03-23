from config.grammar_examples import grammar_lr0_ok, grammar_slr_ok_not_lr0
from parsers.lr0.automaton import build_lr0_automaton
from parsers.lr0.table import build_lr0_table, print_lr0_table
from parsers.lr0.parser import parse_lr0

g = grammar_slr_ok_not_lr0

auto = build_lr0_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

table_res = build_lr0_table(auto)

print_lr0_table(table_res)

if table_res["conflicts"]:
    print("La grammaire n'est pas LR(0) : conflits détectés.")
else:
    result = parse_lr0(g["word"], table_res, start_state=0, debug=True)
    print("\nAccepted =", result["accepted"])