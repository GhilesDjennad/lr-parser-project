"""
Fonctions helper partagées par tous les parseurs LR.

Ces fonctions sont utilisées par LR(0), SLR, CLR et LALR pour :
- augmenter la grammaire avec une règle de départ
- extraire les terminaux
- chercher des états existants
"""


def augment_grammar(axiom, nterm, rules):
    """
    Augmente la grammaire en ajoutant une règle de départ :
        S' → S
    
    Cela permet de détecter l'acceptation du mot (quand on réduit par S' → S).
    
    Args:
        axiom: symbole de départ (ex: "E", "S")
        nterm: liste/set des non-terminaux
        rules: liste de règles avec {"left": A, "right": [X, Y, ...]}
    
    Returns:
        tuple (start_prime, aug_nterm, aug_rules)
        - start_prime: nouveau symbole de départ avec apostrophe
        - aug_nterm: set augmenté avec start_prime
        - aug_rules: liste augmentée avec la nouvelle règle
    """
    start_prime = axiom + "'"
    
    # Ajouter la nouvelle règle au début
    aug_rules = [{"left": start_prime, "right": [axiom]}] + list(rules)
    
    # Ajouter start_prime aux non-terminaux
    aug_nterm = set(nterm)
    aug_nterm.add(start_prime)
    
    return start_prime, aug_nterm, aug_rules


def compute_terminals(rules, nterm, empty):
    """
    Extrait tous les symboles terminaux des règles de production.
    
    Un terminal est un symbole qui :
    - N'est pas un non-terminal
    - N'est pas le symbole epsilon
    
    Args:
        rules: liste de règles
        nterm: liste/set des non-terminaux
        empty: symbole epsilon (ex: "ε")
    
    Returns:
        set des terminaux extraits
    """
    term = set()
    nterm_set = set(nterm)
    
    for rule in rules:
        for symbol in rule["right"]:
            # Si ce n'est pas un non-terminal et pas ε
            if symbol != empty and symbol not in nterm_set:
                term.add(symbol)
    
    return term


def find_state_index(states, new_state):
    """
    Cherche un état dans une liste d'états.
    
    Deux états LR(0) ou LR(1) sont égaux si leurs ensembles d'items sont égaux.
    
    Args:
        states: liste des états (des sets d'items)
        new_state: l'état à chercher
    
    Returns:
        int: index de l'état si trouvé, -1 sinon
    """
    for i, state in enumerate(states):
        if state == new_state:
            return i
    
    return -1
