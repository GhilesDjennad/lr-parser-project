"""
Génère un arbre syntaxique (Graphviz) pour la mini-grammaire FR
en utilisant le parseur LALR en mode Yoda.

Sortie :
- Fichier image dans : outputs/trees/
- Nom : parse_tree_french_lalr_yoda.png
"""

from pathlib import Path
from graphviz import Source

from config.grammar_french import french_compound2
from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table
from parsers.lalr.parser import parse_lalr_with_tree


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
    g = french_compound2
    out_dir = ensure_output_dir()

    # 2) Construire automate + table LALR
    auto = build_lalr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )
    table = build_lalr_table(auto)

    # 3) Vérifier les conflits avant le parsing
    if table["conflicts"]:
        print("La grammaire n'est pas LALR : conflits détectés.")
        for c in table["conflicts"]:
            print(" -", c)
        return
    else:
        print("Aucun conflit LALR")

    # 4) Phrase à analyser
    sentence = ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
    print("Phrase =", " ".join(sentence))

    # 5) Parsing en mode Yoda
    res = parse_lalr_with_tree(
        sentence,
        table,
        start_state=0,
        empty=g["empty"],
        debug=True,
        mode="yoda"
    )

    print("\nAccepted =", res["accepted"])
    print("Résultat Yoda =", res["translation"])

    if not res["accepted"] or res["tree"] is None:
        print("Pas d'arbre à générer (phrase refusée ou tree=None).")
        return

    # 6) Export DOT
    dot = res["tree"].to_dot(rankdir="TB")

    # 7) Générer image
    out_base = out_dir / "parse_tree_french_lalr_yoda"
    Source(dot).render(str(out_base), format="png", cleanup=True)

    print(f"\nImage générée : {out_base}.png")


if __name__ == "__main__":
    main()