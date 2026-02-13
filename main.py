from config.grammar_examples import grammar1
from first_follow.first import compute_first
from first_follow.follow import compute_follow
from core.utils import print_grammar

# Afficher la grammaire
print_grammar(grammar1)

# Choisir la grammaire à analyser
g = grammar1

# Extraire les éléments de la grammaire
axiom = g["axiom"]
nterm = g["nterm"]
rules = g["rules"]
empty = g["empty"]

# Extraire terminaux
term = []
# Parcourir les règles
for r in rules:
    # Parcourir la partie droite
    for x in r["right"]:
        # Si x n'est ni un non-terminal ni déjà dans les terminaux, l'ajouter
        if x not in nterm and x not in term:
            term.append(x)

# FIRST
first = compute_first(nterm, term, rules, empty)
print("FIRST =", first)

# FOLLOW
follow = compute_follow(nterm, rules, first, axiom, empty)
print("FOLLOW =", follow)
