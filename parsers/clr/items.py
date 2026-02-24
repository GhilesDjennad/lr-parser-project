"""
Item LR(1) (Canonical LR(1)).

Un item LR(1) est de la forme :
    A -> α • β , a

- A : non-terminal (left)
- αβ : partie droite (right, liste de symboles)
- • : position du point (dot)
- a : lookahead (terminal attendu après réduction)
"""

class LR1Item:
    def __init__(self, left, right, dot=0, lookahead="$"):
        self.left = left
        self.right = right              # liste de symboles
        self.dot = dot                  # position du point
        self.lookahead = lookahead      # terminal ou "$"

    def next_symbol(self):
        """Retourne le symbole après le point, ou None si le point est à la fin."""
        if self.dot < len(self.right):
            return self.right[self.dot]
        return None

    def is_complete(self):
        """Vrai si le point est à la fin de la production."""
        return self.dot == len(self.right)

    def advance(self):
        """Retourne un nouvel item avec le point avancé d'une position (ou None si complet)."""
        if self.is_complete():
            return None
        return LR1Item(self.left, self.right, self.dot + 1, self.lookahead)

    def core(self):
        """
        Retourne le 'core' LR(0) de l'item (utilisé plus tard pour LALR).
        Core = (left, right, dot) sans lookahead.
        """
        return (self.left, tuple(self.right), self.dot)

    def __str__(self):
        """Affichage lisible : A -> α • β , a"""
        right_with_dot = list(self.right)
        right_with_dot.insert(self.dot, "•")
        return f"{self.left} -> {' '.join(right_with_dot)} , {self.lookahead}"

    def __repr__(self):
        return str(self)

    def __eq__(self, other):
        if not isinstance(other, LR1Item):
            return False
        return (self.left, self.right, self.dot, self.lookahead) == (
            other.left, other.right, other.dot, other.lookahead
        )

    def __hash__(self):
        return hash((self.left, tuple(self.right), self.dot, self.lookahead))