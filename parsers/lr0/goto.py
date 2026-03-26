"""
La fonction GOTO permet de calculer la transition entre deux états
de l'automate LR(0) en fonction d'un symbole donné.

Elle est définie comme suit :
    GOTO(I, X) = closure({ A → α X • β | A → α • X β ∈ I })

Autrement dit :
---------------
1. On sélectionne tous les items où le point est suivi du symbole X
2. On avance le point (•) d'une position
3. On applique la fermeture (closure) sur le nouvel ensemble
"""

from parsers.lr0.closure import closure

def goto(items, symbol, rules, nterm):
    """
    Paramètres :
    ------------
    items : set
        Ensemble d'items représentant un état

    symbol : str
        Symbole (terminal ou non-terminal) utilisé pour la transition

    rules : list
        Liste des règles de production :
        {'left': 'A', 'right': ['B', 'c']}

    nterm : set
        Ensemble des non-terminaux

    Retour :
    --------
    set
        Nouvel ensemble d'items après application de GOTO et closure

    Principe :
    ----------
    1. Sélectionner les items contenant :
           A → α • X β
       où X = symbol

    2. Avancer le point :
           A → α X • β

    3. Appliquer closure sur le résultat

    Exemple :
    ---------
    État I :
        E → • T
        T → • F
        F → • id

    GOTO(I, T) :
        E → T •

    GOTO(I, id) :
        F → id •

    GOTO(I, '(') :
        F → ( • E )
        + closure → ajoute E → • T, etc.
    """

    # Ensemble des items après déplacement du point
    moved = set()

    # Étape 1 : sélectionner les items où le symbole suit le point
    for item in items:
        if item.next_symbol() == symbol:

            # Étape 2 : avancer le point
            new_item = item.advance()

            # Vérifier que l'item n'est pas complet
            if new_item is not None:
                moved.add(new_item)

    # Étape 3 : appliquer closure sur le nouvel ensemble
    return closure(moved, rules, nterm)
