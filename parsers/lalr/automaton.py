"""
Construction de l'automate LALR.

Stratégie standard :
1) Construire l'automate CLR (LR(1)) complet
2) Fusionner les états ayant le même core => automate LALR

Pourquoi ?
- LALR est défini comme une "compression" de CLR
- On garde la précision LR(1) sur les lookaheads,
  mais on réduit le nombre d'états (plus proche de SLR en taille)

build_lalr_automaton(...) = merge_lalr_states(build_clr_automaton(...))
"""

from parsers.clr.automaton import build_clr_automaton
from parsers.lalr.merge_states import merge_lalr_states

def build_lalr_automaton(axiom, nterm, rules, empty):
    """
    Construit l'automate LALR.

    Paramètres :
    - axiom : axiome de la grammaire (ex: "E")
    - nterm : liste des non-terminaux (ex: ["E","T","F"])
    - rules : règles (liste de dict {left, right})
    - empty : symbole epsilon

    Retour :
    - automate LALR (dict) au même format que CLR
    """
    # 1) construire CLR
    clr_auto = build_clr_automaton(
        axiom=axiom,
        nterm=nterm,
        rules=rules,
        empty=empty
    )

    # 2) fusionner => LALR
    lalr_auto = merge_lalr_states(clr_auto)
    return lalr_auto


def print_lalr_stats(lalr_auto):
    """
    Affiche quelques stats utiles.
    """
    print("===== STATS LALR =====")
    print("Nombre d'états =", len(lalr_auto["states"]))
    print("Nombre de transitions =", len(lalr_auto["transitions"]))