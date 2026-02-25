"""
Génère un arbre syntaxique (Graphviz) pour la mini-grammaire FR
en utilisant le parseur LALR.

Sortie :
- Fichier image dans : outputs/trees/
- Nom : parse_tree_french_lalr.png
"""

from pathlib import Path
from graphviz import Source

from config.grammar_french import french_compound
from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table
from parsers.lalr.parser import parse_lalr_with_tree  # <-- ta fonction "avec arbre"


def ensure_output_dir() -> Path:
    """
    Crée le dossier outputs/trees/ s'il n'existe pas.
    Retourne le Path du dossier.
    """
    out_dir = Path("outputs") / "trees"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main():
    # 1) Préparer grammaire + dossier sortie
    g = french_compound
    out_dir = ensure_output_dir()

    # 2) Construire automate + table LALR
    auto = build_lalr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )
    table = build_lalr_table(auto)

    # Afficher conflits éventuels
    if table["conflicts"]:
        print("Conflits LALR détectés :")
        for c in table["conflicts"]:
            print(" -", c)
    else:
        print("Aucun conflit LALR")

    # 3) Phrase à analyser (tokenisée)
    sentence = ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
    print("Phrase =", " ".join(sentence))

    # 4) Parsing + récupération de l'arbre
    res = parse_lalr_with_tree(sentence, table, start_state=0, empty=g["empty"], debug=True)
    print("\nAccepted =", res["accepted"])

    if not res["accepted"] or res["tree"] is None:
        print("Pas d'arbre à générer (phrase refusée ou tree=None).")
        return

    # 5) Export DOT
    dot = res["tree"].to_dot(rankdir="TB")

    # 6) Générer image
    out_base = out_dir / "parse_tree_french_lalr"
    Source(dot).render(str(out_base), format="png", cleanup=True)

    print(f"\nImage générée : {out_base}.png")

if __name__ == "__main__":
    main()