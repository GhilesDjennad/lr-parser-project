"""
Version utilisateur :
- utilise la mini-grammaire française
- construit l'automate et la table LALR
- vérifie les conflits
- demande à l'utilisateur de saisir une phrase
- parse la phrase
- génère l'arbre syntaxique si la phrase est acceptée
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
    """
    out_dir = Path("outputs") / "trees"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def normalize_sentence(sentence: str) -> list[str]:
    """
    Nettoie légèrement la phrase puis la découpe en tokens.
    """
    sentence = sentence.strip().lower()

    for ch in [".", ",", ";", ":", "!", "?", "(", ")", "\"", "'"]:
        sentence = sentence.replace(ch, "")

    return sentence.split()


def main():
    g = french_compound2
    out_dir = ensure_output_dir()

    # 1) Construire automate + table LALR
    auto = build_lalr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )
    table = build_lalr_table(auto)

    # 2) Vérifier les conflits
    if table["conflicts"]:
        print("La grammaire n'est pas LALR : conflits détectés.")
        for c in table["conflicts"]:
            print(" -", c)
        return

    print("Aucun conflit LALR")

    # 3) Saisie utilisateur
    raw_sentence = input("Entrez une phrase à parser : ")

    tokens = normalize_sentence(raw_sentence)

    if not tokens:
        print("Phrase vide.")
        return

    print("Tokens =", tokens)

    # 4) Parsing + arbre
    res = parse_lalr_with_tree(
        tokens,
        table,
        start_state=0,
        empty=g["empty"],
        debug=True
    )

    print("\nAccepted =", res["accepted"])

    if not res["accepted"] or res["tree"] is None:
        print("Pas d'arbre à générer.")
        return

    # 5) Génération de l'image
    dot = res["tree"].to_dot(rankdir="TB")
    out_base = out_dir / "parse_tree_french_lalr_user"

    Source(dot).render(str(out_base), format="png", cleanup=True)

    print(f"\nImage générée : {out_base}.png")


if __name__ == "__main__":
    main()