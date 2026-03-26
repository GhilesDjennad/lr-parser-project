"""
La fonction closure permet d'étendre un ensemble d'items
en ajoutant toutes les productions nécessaires lorsque
le point (•) est placé devant un non-terminal.

Principe :
----------
Si un item contient :

    A → α • B β

où B est un non-terminal, alors on doit ajouter tous les items :

    B → • γ

pour chaque règle de production de B.

Ce processus est appliqué de manière récursive jusqu'à
ce qu'aucun nouvel item ne puisse être ajouté.

"""
from parsers.common.item_base import Item

def closure(items, rules, nterm):
    """
    Calcule la fermeture (closure) d'un ensemble d'items LR(0).

    Paramètres :
    ------------
    items : iterable
        Ensemble initial d'items (set ou liste)

    rules : list
        Liste des règles de production :
        {'left': 'A', 'right': ['B', 'c']}

    nterm : set ou list
        Ensemble des non-terminaux

    Retour :
    --------
    set
        Ensemble d'items après fermeture
    """

    # Initialiser la fermeture avec les items donnés
    # On utilise un set pour éviter les doublons
    closure_set = set(items)
    
    # Indique si des modifications ont été apportées
    changed = True

    # Boucle jusqu’à ce qu’aucun nouvel item ne soit ajouté
    while changed:
        changed = False

        # Parcourir une copie pour éviter modification pendant l’itération
        for item in list(closure_set):

            # Récupérer le symbole après le point
            x = item.next_symbol()

            # Si le symbole est un non-terminal
            if x is not None and x in nterm:

                # Ajouter toutes les productions de ce non-terminal
                for rule in rules:
                    # Si la règle a ce non-terminal à gauche
                    if rule["left"] == x:

                        # Créer un nouvel item avec le point au début
                        new_item = Item(rule["left"], rule["right"], 0)

                        # Ajouter s'il n'existe pas déjà
                        if new_item not in closure_set:
                            closure_set.add(new_item)
                            changed = True  # Indiquer qu’un changement a eu lieu

    return closure_set
