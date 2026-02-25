# ============================================================
# core/parse_tree.py
# ============================================================
"""
Parse tree (arbre syntaxique) + export Graphviz DOT.

But :
- Construire un arbre pendant le parsing LR (shift/reduce).
- Exporter un DOT Graphviz pour générer une image (png/pdf/svg).

Principe :
- Chaque token SHIFT devient une feuille.
- Chaque REDUCE A -> X1 X2 ... Xk crée un noeud A avec k enfants
  (les sous-arbres correspondants).
- ACCEPT : le sommet de la pile de noeuds = racine de l'arbre.

Graphviz :
- La méthode to_dot() produit un texte DOT.
- Ensuite tu peux faire :
    from graphviz import Source
    Source(dot).render("tree", format="png")
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Node:
    """
    Représente un noeud de l'arbre syntaxique.

    label : texte affiché dans Graphviz (ex: "PHRASE", "VERBE", "mange")
    children : liste des enfants (ordre important)
    """
    label: str
    children: List["Node"] = field(default_factory=list)

    def is_leaf(self) -> bool:
        """Retourne True si le noeud n'a pas d'enfants."""
        return len(self.children) == 0

    # --------------------------------------------------------
    # Export DOT (Graphviz)
    # --------------------------------------------------------
    def to_dot(self, rankdir: str = "TB") -> str:
        """
        Convertit l'arbre en texte DOT Graphviz.

        rankdir :
            - "TB" (top-bottom) = racine en haut, feuilles en bas
            - "LR" (left-right) = racine à gauche, feuilles à droite
        """
        lines: List[str] = []
        lines.append("digraph ParseTree {")
        lines.append(f"  rankdir={rankdir};")
        lines.append("  node [shape=box];")  # boîtes comme sur ta capture

        # compteur d'id unique pour les noeuds
        counter = {"i": 0}

        def new_id() -> str:
            counter["i"] += 1
            return f"n{counter['i']}"

        def esc(s: str) -> str:
            # échapper les guillemets pour DOT
            return s.replace('"', '\\"')

        def dfs(node: Node) -> str:
            """
            Parcours récursif.
            Retourne l'id DOT du noeud.
            """
            my_id = new_id()
            lines.append(f'  {my_id} [label="{esc(node.label)}"];')

            for child in node.children:
                child_id = dfs(child)
                lines.append(f"  {my_id} -> {child_id};")

            return my_id

        dfs(self)
        lines.append("}")
        return "\n".join(lines)


def token_leaf(token: str, category: str | None = None) -> Node:
    """
    Construit une feuille pour un token.

    Si category est fourni, on affiche par exemple :
    - "mange (VERBE)"
    - "chat (NOM)"
    """
    if category:
        return Node(label=f"{token} ({category})")
    return Node(label=token)


def pretty_sentence(tokens: List[str]) -> str:
    """
    Affiche une phrase lisible à partir d'une liste de tokens.
    """
    return " ".join(tokens)