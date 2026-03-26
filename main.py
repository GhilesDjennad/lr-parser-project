from pathlib import Path
from graphviz import Source

from config.grammar_examples import (
    grammar_slr_ok_not_lr0,
    grammar_lalr_ok_not_slr,
    grammar_clr_ok_not_lalr,
)
from config.grammar_french import french_compound2

from parsers.lr0.automaton import build_lr0_automaton
from parsers.lr0.table import build_lr0_table, print_lr0_table
from parsers.lr0.parser import parse_lr0

from parsers.slr.table import build_slr_table, print_slr_table
from parsers.slr.parser import parse_slr

from parsers.lalr.automaton import build_lalr_automaton
from parsers.lalr.table import build_lalr_table, print_lalr_table
from parsers.lalr.parser import parse_lalr_with_tree

from parsers.clr.automaton import build_clr_automaton
from parsers.clr.table import build_clr_table, print_clr_table
from parsers.clr.parser import parse_clr_with_tree


def ensure_output_dir() -> Path:
    out_dir = Path("outputs") / "trees"
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def normalize_sentence(sentence: str) -> list[str]:
    sentence = sentence.strip().lower()

    for ch in [".", ",", ";", ":", "!", "?", "(", ")", "\"", "'"]:
        sentence = sentence.replace(ch, "")

    return sentence.split()


def pause():
    input("\nAppuyez sur Entrée pour continuer...")


def print_header(title: str):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def choose_debug() -> bool:
    choice = input("Activer le mode debug ? (o/n) [o] : ").strip().lower()
    return choice in ("", "o")


def ask_yes_no(prompt: str, default: bool = True) -> bool:
    suffix = "[o]" if default else "[n]"
    choice = input(f"{prompt} {suffix} : ").strip().lower()

    if choice == "":
        return default
    return choice == "o"


def maybe_render_tree(tree, filename_base: str):
    if tree is None:
        print("Pas d'arbre à générer.")
        return

    out_dir = ensure_output_dir()
    dot = tree.to_dot(rankdir="TB")
    out_base = out_dir / filename_base

    Source(dot).render(str(out_base), format="png", cleanup=True)
    print(f"Image générée : {out_base}.png")


# ============================================================
# TESTS EXEMPLES
# ============================================================

def run_lr0_example():
    print_header("TEST LR(0)")

    g = grammar_slr_ok_not_lr0

    auto = build_lr0_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )

    table_res = build_lr0_table(auto)
    print_lr0_table(table_res)

    if table_res["conflicts"]:
        print("La grammaire n'est pas LR(0) : conflits détectés.")
    else:
        debug = choose_debug()
        result = parse_lr0(g["word"], table_res, start_state=0, debug=debug)
        print("\nAccepted =", result["accepted"])


def run_slr_example():
    print_header("TEST SLR")

    g = grammar_lalr_ok_not_slr

    auto = build_lr0_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )

    table_res = build_slr_table(auto, axiom=g["axiom"], empty=g["empty"])
    print_slr_table(table_res)

    if table_res["conflicts"]:
        print("La grammaire n'est pas SLR : conflits détectés.")
    else:
        debug = choose_debug()
        result = parse_slr(
            g["word"],
            table_res,
            start_state=0,
            empty=g["empty"],
            debug=debug
        )
        print("\nAccepted =", result["accepted"])


def run_lalr_example():
    print_header("TEST LALR")

    g = grammar_clr_ok_not_lalr

    auto = build_lalr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"]
    )

    table = build_lalr_table(auto)
    print_lalr_table(table)

    if table["conflicts"]:
        print("La grammaire n'est pas LALR : conflits détectés.")
    else:
        debug = choose_debug()
        res = parse_lalr_with_tree(
            g["word"],
            table,
            start_state=0,
            empty=g["empty"],
            debug=debug,
            mode="normal"
        )
        print("\nAccepted =", res["accepted"])
        print("Résultat =", res.get("translation"))


def run_clr_example():
    print_header("TEST CLR")

    g = grammar_clr_ok_not_lalr

    auto = build_clr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )

    table_res = build_clr_table(auto)
    print_clr_table(table_res)

    if table_res["conflicts"]:
        print("La grammaire n'est pas CLR : conflits détectés.")
    else:
        debug = choose_debug()
        result = parse_clr_with_tree(
            g["word"],
            table_res,
            start_state=0,
            empty=g["empty"],
            debug=debug,
            mode="normal"
        )
        print("\nAccepted =", result["accepted"])
        print("Résultat =", result.get("translation"))


# ============================================================
# FRANÇAIS : LALR / CLR
# ============================================================

def get_user_french_sentence(default_tokens: list[str]) -> list[str]:
    print("\nLaissez vide pour utiliser la phrase par défaut.")
    print("Phrase par défaut =", " ".join(default_tokens))

    raw_sentence = input("Entrez une phrase à parser : ").strip()

    if raw_sentence == "":
        return default_tokens

    tokens = normalize_sentence(raw_sentence)
    return tokens


def choose_french_mode() -> str:
    print("\nChoisissez le mode de génération :")
    print("1. Français normal")
    print("2. Traduction maître Yoda")

    choice = input("Votre choix [1] : ").strip()

    if choice == "2":
        return "yoda"
    return "normal"


def run_french_lalr():
    print_header("FRANÇAIS - LALR")

    g = french_compound2

    auto = build_lalr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )
    table = build_lalr_table(auto)

    if table["conflicts"]:
        print("La grammaire n'est pas LALR : conflits détectés.")
        for c in table["conflicts"]:
            print(" -", c)
        return
    else:
        print("Aucun conflit LALR")

    mode = choose_french_mode()
    debug = choose_debug()

    default_sentence = ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
    tokens = get_user_french_sentence(default_sentence)

    if not tokens:
        print("Phrase vide.")
        return

    print("Tokens =", tokens)

    res = parse_lalr_with_tree(
        tokens,
        table,
        start_state=0,
        empty=g["empty"],
        debug=debug,
        mode=mode
    )

    print("\nAccepted =", res["accepted"])
    print("Résultat =", res.get("translation"))

    if res["accepted"] and res["tree"] is not None:
        filename = "parse_tree_french_lalr" if mode == "normal" else "parse_tree_french_lalr_yoda"
        if ask_yes_no("Générer l'image de l'arbre ?", True):
            maybe_render_tree(res["tree"], filename)


def run_french_clr():
    print_header("FRANÇAIS - CLR")

    g = french_compound2

    auto = build_clr_automaton(
        axiom=g["axiom"],
        nterm=g["nterm"],
        rules=g["rules"],
        empty=g["empty"],
    )
    table = build_clr_table(auto)

    if table["conflicts"]:
        print("La grammaire n'est pas CLR : conflits détectés.")
        for c in table["conflicts"]:
            print(" -", c)
        return
    else:
        print("Aucun conflit CLR")

    mode = choose_french_mode()
    debug = choose_debug()

    default_sentence = ["robert", "pense", "que", "le", "chat", "mange", "la", "table"]
    tokens = get_user_french_sentence(default_sentence)

    if not tokens:
        print("Phrase vide.")
        return

    print("Tokens =", tokens)

    res = parse_clr_with_tree(
        tokens,
        table,
        start_state=0,
        empty=g["empty"],
        debug=debug,
        mode=mode
    )

    print("\nAccepted =", res["accepted"])
    print("Résultat =", res.get("translation"))

    if res["accepted"] and res["tree"] is not None:
        filename = "parse_tree_french_clr" if mode == "normal" else "parse_tree_french_clr_yoda"
        if ask_yes_no("Générer l'image de l'arbre ?", True):
            maybe_render_tree(res["tree"], filename)


# ============================================================
# MENU PRINCIPAL
# ============================================================

def show_main_menu():
    print_header("PROJET PARSEURS LR - MENU PRINCIPAL")
    print("1. Test LR(0)")
    print("2. Test SLR")
    print("3. Test LALR")
    print("4. Test CLR")
    print("5. Français avec LALR")
    print("6. Français avec CLR")
    print("0. Quitter")


def main():
    while True:
        show_main_menu()
        choice = input("Votre choix : ").strip()

        if choice == "1":
            run_lr0_example()
            pause()

        elif choice == "2":
            run_slr_example()
            pause()

        elif choice == "3":
            run_lalr_example()
            pause()

        elif choice == "4":
            run_clr_example()
            pause()

        elif choice == "5":
            run_french_lalr()
            pause()

        elif choice == "6":
            run_french_clr()
            pause()

        elif choice == "0":
            print("Au revoir.")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()