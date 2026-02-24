from config.grammar_examples import grammar2
from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table
from parsers.lalr.parser import parse_lalr

g = grammar2

auto = build_lalr_automaton(g["axiom"], g["nterm"], g["rules"], g["empty"])
table = build_lalr_table(auto)

print("CLR/LALR conflicts =", len(table["conflicts"]))

res = parse_lalr(g["word"], table, empty=g["empty"], debug=True)
print("\nAccepted =", res["accepted"])