from config.grammar_examples import grammar2
from parsers.lr0.closure import closure
from parsers.common.item_base import Item

g = grammar2

rules = g["rules"]
nterm = set(g["nterm"])

# item initial : E → • T
initial_items = {Item("E", ["T"], 0)}

closure_result = closure(initial_items, rules, nterm)

print("===== CLOSURE RESULT =====")
for item in closure_result:
    print(item)
