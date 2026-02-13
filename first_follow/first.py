"""
FIRST(X) = ensemble des symboles terminaux pouvant apparaître
en premier dans une chaîne dérivée de X.

Exemples :
----------
A → aB      => FIRST(A) = {a}
A → ε       => FIRST(A) = {ε}
A → B C     => FIRST(A) dépend de FIRST(B), puis de C si B → ε

- compute_first() : calcule FIRST pour tous les symboles
- first_of_sequence() : calcule FIRST pour une chaîne de symboles
"""

# ============================================================
# CALCUL FIRST DES SYMBOLES : compute_first()
# ============================================================

def compute_first(nterm, term, rules, empty):
    """
    Calcule les ensembles FIRST pour tous les symboles
    (terminaux et non-terminaux).

    Paramètres :
    ------------
    nterm : list
        Liste des non-terminaux
    term : list
        Liste des terminaux
    rules : list
        Liste des règles de production sous forme :
        {'left': 'A', 'right': ['B', 'c']}
    empty : str
        Symbole représentant ε (mot vide)

    Retour :
    --------
    dict
        Dictionnaire FIRST tel que :
        FIRST[X] = liste des symboles possibles au début

    Principe :
    ----------
    - Initialiser FIRST(terminal) = {terminal}
    - Initialiser FIRST(non-terminal) = vide
    - Appliquer les règles jusqu’à stabilisation
    """

    # Dictionnaire FIRST
    first = {}

    # FIRST des terminaux = eux-mêmes
    for t in term:
        first[t] = [t]

    # FIRST des non-terminaux = vide au début
    for nt in nterm:
        first[nt] = []

    changed = True  # Permet de détecter si des changements ont lieu

    # Boucle jusqu’à stabilisation (point fixe)
    while changed:
        changed = False

        # Parcourir toutes les règles de production
        for rule in rules:
            # A → α
            A = rule['left']
            alpha = rule['right']

            # ===============================
            # Cas 1 : A → ε
            # ===============================
            if alpha == [empty]:
                # Ajouter ε à FIRST(A) si pas déjà présent
                if empty not in first[A]:
                    first[A].append(empty)
                    changed = True

            # ===============================
            # Cas général : A → X1 X2 ... Xn
            # ===============================
            else:
                # Parcourir les symboles de la partie droite
                for i in range(len(alpha)):
                    X = alpha[i]

                    # Ajouter FIRST(X) sans ε dans FIRST(A)
                    for symbol in first[X]:
                        if symbol != empty and symbol not in first[A]:
                            first[A].append(symbol)
                            changed = True

                    # Si X ne produit pas ε → on s’arrête
                    if empty not in first[X]:
                        break

                    # Si tous les symboles produisent ε → ajouter ε
                    if i == len(alpha) - 1:
                        if empty not in first[A]:
                            first[A].append(empty)
                            changed = True

    return first

# ============================================================
# CALCUL FIRST D’UNE CHAÎNE
# ============================================================

def first_of_sequence(seq, first, empty):
    """
    Calcule FIRST d’une séquence de symboles.

    Paramètres :
    ------------
    seq : list
        Liste de symboles (ex: ['A','B'])
    first : dict
        Dictionnaire FIRST calculé précédemment
    empty : str
        Symbole ε

    Retour :
    --------
    list
        Liste des terminaux pouvant apparaître au début de la séquence

    Principe :
    ----------
    Pour une séquence X1 X2 ... Xn :
    - Ajouter FIRST(X1) sans ε
    - Si X1 → ε, alors ajouter FIRST(X2), etc.
    - Si tous peuvent produire ε → ajouter ε

    Exemple :
    ---------
    A → a | ε
    B → b

    FIRST([A, B]) = {a, b}
    """

    result = []

    # Parcourir chaque symbole de la séquence
    for i in range(len(seq)):
        X = seq[i]

        # Ajouter FIRST(X) sans ε
        for s in first[X]:
            if s != empty and s not in result:
                result.append(s)

        # Si X ne produit pas ε → on s’arrête
        if empty not in first[X]:
            return result

    # Si tous les symboles produisent ε
    result.append(empty)
    return result
