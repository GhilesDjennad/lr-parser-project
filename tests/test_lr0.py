from config.grammar_examples import grammar2
from parsers.lr0.automaton import build_lr0_automaton
from parsers.lr0.table import build_lr0_table
from parsers.lr0.parser import parse_lr0

g = grammar2

auto = build_lr0_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

table_res = build_lr0_table(auto)

result = parse_lr0(g["word"], table_res, start_state=0, debug=True)
print("\nAccepted =", result["accepted"])