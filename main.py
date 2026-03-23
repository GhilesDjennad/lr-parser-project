def main():
    print("=" * 55)
    print("         LR PARSER PROJECT - Menu des commandes")
    print("=" * 55)

    commands = [
        ("LR(0)",         "python -m tests.test_lr0"),
        ("SLR",           "python -m tests.test_slr"),
        ("CLR / LR(1)",   "python -m tests.test_clr"),
        ("LALR",          "python -m tests.test_lalr"),
        ("French CLR",  "python -m tests.test_french_clr"),
        ("French LALR", "python -m tests.test_french_lalr"),
        ("User french CLR",  "python -m tests.user_test_french_clr"),
        ("User french LALR", "python -m tests.user_test_french_lalr")
    ]

    print("\n  Commandes disponibles pour lancer les tests :\n")
    for label, cmd in commands:
        print(f"  [{label}]")
        print(f"    > {cmd}\n")

if __name__ == "__main__":
    main()