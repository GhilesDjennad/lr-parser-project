# Représente une règle de production avec un point indiquant la position actuelle dans la règle
class Item:
    
    def __init__(self, left, right, dot):
        self.left = left # Le côté gauche de la règle (non-terminal)
        self.right = right # Le côté droit de la règle (liste de symboles)
        if dot < 0 or dot > len(right):
            raise ValueError("Dot position must be between 0 and the length of the right side")
        self.dot = dot # La position du point dans la règle (index dans right)
    
    # Retourne le symbole après le point, ou None si le point est à la fin de la règle
    def next_symbol(self):
        if self.dot < len(self.right):
            return self.right[self.dot]
        return None
    
    # Vérifie si le point est à la fin de la règle
    def is_complete(self):
        return self.dot == len(self.right)
    
    # Avance le point d'une position (si possible)
    def advance(self):
        if not self.is_complete():
            return Item(self.left, self.right[:], self.dot + 1)
        return None
    
    # Représentation textuelle de l'item, avec un point indiquant la position actuelle
    def __str__(self):
        right_with_dot = self.right[:]
        right_with_dot.insert(self.dot, '•')
        return f"{self.left} -> {' '.join(right_with_dot)}"
    
    # Comparaison d'items basée sur les attributs left, right et dot
    def __eq__(self, value):
        if not isinstance(value, Item): 
            return False
        return (self.left, self.right, self.dot) == (value.left, value.right, value.dot)
    
    # Permet d'utiliser les items dans des ensembles (set) en définissant un hash basé sur les attributs left, right et dot
    def __hash__(self):
        return hash((self.left, tuple(self.right), self.dot))

# Exemple d'utilisation
i = Item("E", ["E", "+", "T"], 3)
print(i)                 # E -> E • + T
print(i.next_symbol())   # +
print(i.advance())       # E -> E + • T
print(i.is_complete())   # False

        