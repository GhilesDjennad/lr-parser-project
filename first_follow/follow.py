"""
FOLLOW(A) = ensemble des terminaux pouvant apparaître
immédiatement après le non-terminal A dans une dérivation.

Exemples :
----------
S → A B      => FIRST(B) ⊆ FOLLOW(A)
A → a        => FOLLOW(A) dépend du contexte
S → A        => FOLLOW(S) ⊆ FOLLOW(A)

FOLLOW est utilisé pour :
- résoudre les conflits en SLR
- construire les tables de parsing

Ce module utilise la fonction first_of_sequence du module FIRST.
"""

# Import de la fonction FIRST sur une séquence
from first_follow.first import first_of_sequence

# ============================================================
# CALCUL FOLLOW DES NON-TERMINAUX
# ============================================================

def compute_follow(nterm, rules, first, axiom, empty):
    """
    Calcule les ensembles FOLLOW pour tous les non-terminaux.

    Paramètres :
    ------------
    nterm : list
        Liste des non-terminaux
    rules : list
        Liste des règles de production :
        {'left': 'A', 'right': ['B', 'c']}
    first : dict
        Dictionnaire FIRST déjà calculé
    axiom : str
        Symbole de départ de la grammaire
    empty : str
        Symbole représentant ε

    Retour :
    --------
    dict
        Dictionnaire FOLLOW tel que :
        FOLLOW[A] = liste des symboles pouvant suivre A

    Principe :
    ----------
    1. Ajouter '$' à FOLLOW(axiome)
    2. Pour chaque règle A → α B β :
       - ajouter FIRST(β) sans ε dans FOLLOW(B)
       - si β peut produire ε, ajouter FOLLOW(A) dans FOLLOW(B)
    3. Si B est en fin (A → α B) :
       - ajouter FOLLOW(A) dans FOLLOW(B)
    4. Répéter jusqu’à stabilisation
    """

    # Initialisation FOLLOW : vide pour chaque non-terminal
    follow = {}
    for nt in nterm:
        follow[nt] = []

    # Ajouter le symbole de fin '$' à l'axiome
    follow[axiom].append('$')

    changed = True  # pour détecter les changements

    # Boucle jusqu’à stabilisation (point fixe)
    while changed:
        changed = False

        # Parcourir toutes les règles
        for rule in rules:
            A = rule['left']
            alpha = rule['right']

            # Parcourir la partie droite de la règle
            for i in range(len(alpha)):
                B = alpha[i]

                # On ne traite que les non-terminaux
                if B in nterm:

                    # ===============================
                    # Cas 1 : A → α B β
                    # ===============================
                    if i < len(alpha) - 1:
                        beta = alpha[i+1:]

                        # Calcul FIRST(β)
                        first_beta = first_of_sequence(beta, first, empty)

                        # Ajouter FIRST(β) sans ε dans FOLLOW(B)
                        for s in first_beta:
                            if s != empty and s not in follow[B]:
                                follow[B].append(s)
                                changed = True

                        # Si β peut produire ε → ajouter FOLLOW(A)
                        if empty in first_beta:
                            for s in follow[A]:
                                if s not in follow[B]:
                                    follow[B].append(s)
                                    changed = True

                    # ===============================
                    # Cas 2 : A → α B (B en fin)
                    # ===============================
                    else:
                        # Ajouter FOLLOW(A) dans FOLLOW(B)
                        for s in follow[A]:
                            if s not in follow[B]:
                                follow[B].append(s)
                                changed = True

    return follow
