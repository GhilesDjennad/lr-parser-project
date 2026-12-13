# 🔍 LR Parser Project

> Implémentation et comparaison de parseurs ascendants LR(0), SLR, CLR et LALR, avec analyse d'une mini-grammaire française et traduction en style maître Yoda.

---

## Table des matières

- [Objectif](#objectif)
- [Fonctionnalités](#fonctionnalités)
- [Structure du projet](#structure-du-projet)
- [Description des modules](#description-des-modules)
- [Mini-grammaire française](#mini-grammaire-française)
- [Mode Yoda](#mode-yoda)
- [Comparaison des parseurs](#comparaison-des-parseurs)
- [Exécution](#exécution)
- [Arbres syntaxiques](#arbres-syntaxiques)
- [Auteur](#auteur)

---

## Objectif

Ce projet implémente et compare quatre algorithmes de parsing ascendant :

| Parseur | Description |
|---------|-------------|
| **LR(0)** | Parsing de base sans lookahead |
| **SLR** | LR(0) étendu avec ensembles FOLLOW |
| **CLR (LR(1))** | Items LR(1) avec lookahead explicite |
| **LALR** | Fusion des états CLR de même noyau |

Chaque parseur est capable de :
- Analyser un mot ou une phrase selon une grammaire donnée
- Détecter les conflits dans les tables d'analyse (shift/reduce, reduce/reduce)
- Simuler les actions de parsing : **shift**, **reduce**, **accept**, **erreur**
- Générer un **arbre syntaxique** exporté en PNG via Graphviz

La partie linguistique ajoute l'analyse d'une **mini-grammaire du français** avec une génération de texte en **mode normal** ou **mode Yoda**.

---

## Fonctionnalités

- Construction des automates LR (LR(0), LR(1), LALR)
- Génération des tables **ACTION** et **GOTO**
- Simulation du parsing étape par étape
- Détection et signalement des conflits
- Génération d'**arbres syntaxiques** (Graphviz, format PNG)
- Analyse d'une **mini-grammaire du français**
- Traduction en **style maître Yoda** via fonctions sémantiques
- Menu interactif principal (`main.py`)
- Scripts de test par parseur et par grammaire

---

## Structure du projet
```text
lr-parser-project/
│   main.py                        # Point d'entrée principal
│   README.md
│   .gitignore
│
├── config/
│   │   grammar_examples.py        # Grammaires d'exemple (LR(0), SLR, CLR, LALR)
│   │   grammar_french.py          # Mini-grammaire française
│   │   __init__.py
│
├── core/
│   │   parse_tree.py              # Structure des arbres syntaxiques + export DOT
│   │   utils.py                   # Fonctions utilitaires générales
│   │   __init__.py
│
├── first_follow/
│   │   first.py                   # Calcul des ensembles FIRST
│   │   follow.py                  # Calcul des ensembles FOLLOW
│   │   __init__.py
│
├── outputs/
│   └── trees/                     # Arbres syntaxiques générés (.png), créés à l'exécution et ignorés par git
│           parse_tree_french_clr.png
│           parse_tree_french_clr_yoda.png
│           parse_tree_french_lalr.png
│           parse_tree_french_lalr_user.png
│           parse_tree_french_lalr_yoda.png
│
├── parsers/
│   │   __init__.py
│   │
│   ├── common/                    # Éléments partagés entre parseurs
│   │   │   helpers.py
│   │   │   item_base.py
│   │   │   parser_base.py
│   │   │   __init__.py
│   │
│   ├── lr0/                       # Parseur LR(0)
│   │   │   closure.py
│   │   │   goto.py
│   │   │   automaton.py
│   │   │   table.py
│   │   │   parser.py
│   │   │   lr0_example.md
│   │   │   __init__.py
│   │
│   ├── slr/                       # Parseur SLR
│   │   │   table.py
│   │   │   parser.py
│   │   │   slr_example.md
│   │   │   __init__.py
│   │
│   ├── clr/                       # Parseur CLR (LR(1))
│   │   │   items.py
│   │   │   closure.py
│   │   │   goto.py
│   │   │   automaton.py
│   │   │   table.py
│   │   │   parser.py
│   │   │   clr_example.md
│   │   │   __init__.py
│   │
│   └── lalr/                      # Parseur LALR
│       │   merge_states.py
│       │   automaton.py
│       │   table.py
│       │   parser.py
│       │   lalr_example.md
│       │   __init__.py
│
└── tests/
    │   test_lr0.py
    │   test_slr.py
    │   test_clr.py
    │   test_lalr.py
    │   test_french_clr.py
    │   test_french_clr_yoda.py
    │   test_french_lalr.py
    │   test_french_lalr_yoda.py
    │   user_test_french_clr.py    # Version interactive (saisie utilisateur)
    │   user_test_french_lalr.py   # Version interactive (saisie utilisateur)
    │   __init__.py
```

---

## Description des modules

### `config/`

| Fichier | Rôle |
|---------|------|
| `grammar_examples.py` | Grammaires théoriques pour tester les 4 parseurs |
| `grammar_french.py` | Mini-grammaire française avec fonctions sémantiques |

### `core/`

| Fichier | Rôle |
|---------|------|
| `parse_tree.py` | Définition des nœuds d'arbre et export Graphviz DOT |
| `utils.py` | Fonctions utilitaires partagées |

### `first_follow/`

Calcul des ensembles **FIRST** et **FOLLOW**, utilisés notamment pour la construction de la table SLR.

### `parsers/`

Chaque sous-dossier correspond à un parseur et suit la même organisation :

| Fichier | Rôle |
|---------|------|
| `closure.py` | Calcul de la fermeture (LR(0) ou LR(1)) |
| `goto.py` | Fonction de transition GOTO |
| `automaton.py` | Construction de l'automate |
| `table.py` | Génération des tables ACTION et GOTO |
| `parser.py` | Simulation du parsing + arbre syntaxique |
| `*_example.md` | Documentation et exemple pour ce parseur |

> **LALR uniquement :** `merge_states.py` fusionne les états CLR partageant le même noyau LR(0).

---

## Mini-grammaire française

Définie dans `config/grammar_french.py`.

### Règles principales
```text
PHRASE     → SUJET VERBE COMPLEMENT

COMPLEMENT → GN
COMPLEMENT → que PHRASE

SUJET      → GN

GN         → NOMP
GN         → ARTICLE NOMC
```

### Exemple de phrase acceptée
```text
robert pense que le chat mange la table
```

Tokens : `["robert", "pense", "que", "le", "chat", "mange", "la", "table"]`

### Éléments reconnus

| Catégorie | Exemples |
|-----------|----------|
| Noms propres | `robert`, `alice`, `marie`, `jean`, `karim`, ... |
| Articles | `le`, `la`, `un`, `une`, `mon`, `sa`, ... |
| Noms communs | `chat`, `livre`, `table`, `voiture`, `film`, ... |
| Verbes | `pense`, `mange`, `aime`, `observe`, `cherche`, ... |

---

## Mode Yoda

Les parseurs CLR et LALR supportent deux modes de génération via un dictionnaire de **fonctions sémantiques** associées aux règles.

| Mode | Ordre de génération |
|------|---------------------|
| Normal | `SUJET VERBE COMPLEMENT` |
| Yoda | `COMPLEMENT SUJET VERBE` |

**Exemple :**
```text
# Phrase source
robert pense que le chat mange la table

# Mode normal
robert pense que le chat mange la table

# Mode Yoda
que la table le chat mange robert pense
```

> L'arbre syntaxique généré est identique dans les deux modes. Seules les **actions sémantiques** lors des réductions diffèrent.

---

## Comparaison des parseurs

### Quel parseur accepte quelle grammaire ?

Les grammaires de `config/grammar_examples.py` sont choisies pour qu'à chaque niveau, une grammaire échoue avec un parseur et passe avec le suivant :

| Grammaire | LR(0) | SLR | LALR | CLR |
|-----------|-------|-----|------|-----|
| `grammar_lr0_ok` : `S → a S \| b` | ✅ | ✅ | ✅ | ✅ |
| `grammar_slr_ok_not_lr0` : expressions arithmétiques | ❌ 2 conflits shift/reduce | ✅ | ✅ | ✅ |
| `grammar_lalr_ok_not_slr` : affectations `L = R` | ❌ 1 conflit shift/reduce | ❌ 1 conflit shift/reduce | ✅ | ✅ |
| `grammar_clr_ok_not_lalr` | ❌ 6 conflits reduce/reduce | ❌ 2 conflits reduce/reduce | ❌ 2 conflits reduce/reduce | ✅ |
| `french_compound2` : mini-grammaire du français | ✅ | ✅ | ✅ | ✅ |

On retrouve la hiérarchie **LR(0) ⊂ SLR ⊂ LALR ⊂ CLR**.

### Taille des automates

| Grammaire | LR(0) et SLR | CLR (LR(1)) | LALR |
|-----------|--------------|-------------|------|
| Expressions arithmétiques | 12 états | 22 états | 12 états |
| Affectations `L = R` | 10 états | 14 états | 10 états |
| `grammar_clr_ok_not_lalr` | 13 états | 14 états | 13 états |
| Mini-grammaire du français | 67 états | 100 états | 67 états |

LALR garde le nombre d'états de l'automate LR(0), tout en conservant les symboles de prévision de CLR. Sur la grammaire du français, il obtient une table sans conflit avec 67 états au lieu de 100.

---

## Exécution

### Lancement du menu principal
```bash
python main.py
```

Le menu principal :
```text
1. Test LR(0)
2. Test SLR
3. Test LALR
4. Test CLR
5. Français avec LALR
6. Français avec CLR
0. Quitter
```

- **Options 1 à 4** : chacune construit l'automate et la table du parseur, puis affiche les conflits ou la trace du parsing. Les options 1 à 3 utilisent une grammaire qui provoque un conflit pour ce parseur, pour montrer sa limite. L'option 4 montre que CLR accepte la grammaire qui fait échouer LALR.
- **Options 5 et 6** : le programme demande ensuite le mode (français normal ou maître Yoda), le mode debug (trace des actions shift et reduce), puis la phrase à analyser (laisser vide pour la phrase par défaut). Il propose enfin de générer l'image de l'arbre.

### Scripts de test

Chaque script construit l'automate et la table, affiche les conflits éventuels et la trace du parsing, et génère l'arbre pour la grammaire française.
```bash
# Parseurs théoriques
python -m tests.test_lr0
python -m tests.test_slr
python -m tests.test_clr
python -m tests.test_lalr

# Grammaire française
python -m tests.test_french_lalr
python -m tests.test_french_lalr_yoda
python -m tests.test_french_clr
python -m tests.test_french_clr_yoda

# Versions interactives (saisie libre)
python -m tests.user_test_french_lalr
python -m tests.user_test_french_clr
```

### Prérequis

- Python 3.9 ou plus
- Le paquet Python `graphviz` :

```bash
pip install graphviz
```

> Graphviz doit également être installé sur le système : [graphviz.org/download](https://graphviz.org/download/)

---

## Arbres syntaxiques

Les arbres sont générés au format **DOT** puis convertis en **PNG** et stockés dans :
```text
outputs/trees/
```

Exemple de sortie pour `robert pense que le chat mange la table` :
```text
outputs/trees/parse_tree_french_clr.png
outputs/trees/parse_tree_french_clr_yoda.png
outputs/trees/parse_tree_french_lalr.png
outputs/trees/parse_tree_french_lalr_yoda.png
```

---

## Auteur

**Ghiles Djennad**
