"""
Fusion des états CLR (LR(1)) pour obtenir LALR.

Rappel :
- Un état CLR = set d'items LR(1) : A -> α • β , a
- Le "core" d'un item = (A, αβ, dot)  (sans lookahead)
- Deux états CLR sont fusionnables s'ils ont le même core (ensemble de cores)

LALR = CLR + fusion des états qui ont le même core, puis union des lookaheads.

Exemple :
I1:
  A -> α • , $
I2:
  A -> α • , +

Même core => état LALR fusionné :
  A -> α • , $
  A -> α • , +

Ce fichier ne modifie pas les items : il regroupe les états et refait les transitions.
"""

from collections import defaultdict


def state_core(state):
    """
    Calcule le core d'un état CLR.

    state : set(LR1Item)
    Retour : frozenset des tuples core() de chaque item
             core(item) = (left, tuple(right), dot)
    """
    return frozenset(item.core() for item in state)


def merge_lalr_states(clr_automaton):
    """
    Transforme un automate CLR en automate LALR en fusionnant les états ayant le même core.

    Paramètre :
    - clr_automaton : dict renvoyé par build_clr_automaton()

    Retour :
    - lalr_automaton : dict similaire, avec :
        - "states" fusionnés
        - "transitions" recalculées
        - "old_to_new" mapping CLR->LALR (utile debug)
        - "groups" regroupements (utile debug)
    """

    clr_states = clr_automaton["states"]
    clr_transitions = clr_automaton["transitions"]

    # --------------------------------------------------------
    # 1) Grouper les indices d'états CLR par core
    # --------------------------------------------------------
    # groups[core] = [i1, i2, i3...] indices d’états CLR qui partagent le même core
    groups = defaultdict(list)
    for i, st in enumerate(clr_states):
        groups[state_core(st)].append(i)

    # --------------------------------------------------------
    # 2) Créer les nouveaux états LALR par fusion (union)
    # --------------------------------------------------------
    lalr_states = []
    old_to_new = {}  # mapping index CLR -> index LALR

    # Chaque groupe devient un seul état LALR
    for new_index, (core, old_indices) in enumerate(groups.items()):
        merged_state = set()

        # Union de tous les items (incluant leurs lookaheads)
        # => c'est ici que les lookaheads sont réunis
        for old_i in old_indices:
            merged_state |= set(clr_states[old_i])

        lalr_states.append(merged_state)

        # mémoriser l’appartenance des anciens états CLR au nouvel état LALR
        for old_i in old_indices:
            old_to_new[old_i] = new_index

    # --------------------------------------------------------
    # 3) Recalcul des transitions
    # --------------------------------------------------------
    # Une transition CLR: (i, X) -> j
    # devient en LALR: (old_to_new[i], X) -> old_to_new[j]
    lalr_transitions = {}
    for (old_i, sym), old_j in clr_transitions.items():
        new_i = old_to_new[old_i]
        new_j = old_to_new[old_j]
        lalr_transitions[(new_i, sym)] = new_j

    # --------------------------------------------------------
    # 4) Créer l’automate final (en copiant le reste)
    # --------------------------------------------------------
    lalr_automaton = dict(clr_automaton)
    lalr_automaton["states"] = lalr_states
    lalr_automaton["transitions"] = lalr_transitions
    lalr_automaton["old_to_new"] = old_to_new
    lalr_automaton["groups"] = {core: idxs for core, idxs in groups.items()}

    return lalr_automaton