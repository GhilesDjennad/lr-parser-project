from config.grammar_examples import grammar2
from parsers.lr0.automaton import build_lr0_automaton
from parsers.slr.table import build_slr_table
from parsers.slr.parser import parse_slr

g = grammar2

# 1) Automate LR(0)
auto = build_lr0_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

# 2) Table SLR
table_res = build_slr_table(auto, axiom=g["axiom"], empty=g["empty"])

# 3) Parsing SLR
result = parse_slr(g["word"], table_res, start_state=0, empty=g["empty"], debug=True)
print("\nAccepted =", result["accepted"])