from config.grammar_examples import grammar2
from parsers.clr.automaton import build_clr_automaton
from parsers.clr.table import build_clr_table
from parsers.clr.parser import parse_clr

g = grammar2

# 1) Automate CLR
auto = build_clr_automaton(
    axiom=g["axiom"],
    nterm=g["nterm"],
    rules=g["rules"],
    empty=g["empty"],
)

# 2) Table CLR
table_res = build_clr_table(auto)

# Vérifier conflits
if table_res["conflicts"]:
    print("CONFLITS :", table_res["conflicts"])

# 3) Parsing CLR
result = parse_clr(g["word"], table_res, start_state=0, empty=g["empty"], debug=True)
print("\nAccepted =", result["accepted"])