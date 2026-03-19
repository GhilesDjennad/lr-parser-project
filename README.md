# LR Parser Project 

---

## 📌 Objectif du projet
Ce projet a pour but d’implémenter différents algorithmes de parsing :
- LR(0)
- SLR
- CLR (LR(1))
- LALR

L’objectif est de construire un parser capable d’analyser un mot selon une grammaire donnée.

---

## 🧱 Structure du projet

```
lr-parser-project/
│
├── README.md
├── main.py
├── requirements.txt
│
├── config/
│   ├── __init__.py
│   ├── grammar_examples.py
│   └── grammar_french.py
│
├── core/
│   ├── __init__.py
│   ├── grammar.py
│   ├── parse_tree.py
│   └── utils.py
│
├── docs/
│   ├── french_grammar.md
│   └── notes.md
│
├── first_follow/
│   ├── __init__.py
│   ├── first.py
│   └── follow.py
│
├── outputs/
│   └── trees/
│
├── parsers/
│   ├── __init__.py
│   ├── common/
│   │   ├── __init__.py
│   │   ├── automaton_base.py
│   │   ├── closure_base.py
│   │   ├── goto_base.py
│   │   ├── helpers.py
│   │   ├── item_base.py
│   │   ├── parser_base.py
│   │   └── state_base.py
│   │
│   ├── clr/
│   │   ├── __init__.py
│   │   ├── automaton.py
│   │   ├── closure.py
│   │   ├── clr_example.md
│   │   ├── goto.py
│   │   ├── items.py
│   │   ├── parser.py
│   │   └── table.py
│   │
│   ├── lalr/
│   │   ├── __init__.py
│   │   ├── automaton.py
│   │   ├── lalr_example.md
│   │   ├── merge_states.py
│   │   ├── parser.py
│   │   └── table.py
│   │
│   ├── lr0/
│   │   ├── __init__.py
│   │   ├── automaton.py
│   │   ├── closure.py
│   │   ├── goto.py
│   │   ├── items.py
│   │   ├── lr0_example.md
│   │   ├── parser.py
│   │   └── table.py
│   │
│   └── slr/
│       ├── __init__.py
│       ├── parser.py
│       ├── slr_example.md
│       └── table.py
│
└── tests/
    ├── __init__.py
    ├── test_clr.py
    ├── test_french_clr.py
    ├── test_french_lalr.py
    ├── test_lalr.py
    ├── test_lr0.py
    └── test_slr.py

```

## 📄 Fichiers racine

- `main.py`  
  👉 Point d'entrée principal du projet. Lance les parsers et exécute les tests.

- `requirements.txt`  
  👉 Liste des dépendances Python nécessaires pour le projet.

---

## 📂 Description des dossiers et fichiers

### 🔹 `config/`
Contient les **grammaires de test** utilisées pour valider les différents parsers.

- `grammar_examples.py`  
  👉 Définit plusieurs grammaires (axiome, règles, mot à parser) pour tester les implémentations.

- `grammar_french.py`  
  👉 Définit des grammaires spécifiques à la langue française pour les tests.

---

### 🔹 `core/`
Contient les **structures de base indépendantes des algorithmes LR**.

- `grammar.py`  
  👉 Représentation d’une grammaire : axiome, non-terminaux, terminaux, règles.  
  👉 Peut inclure des fonctions utiles (affichage, validation…).

- `parse_tree.py`  
  👉 Représentation et manipulation des arbres de parsing générés par les parsers.

- `utils.py`  
  👉 Fonctions utilitaires :
  - affichage des règles
  - debug
  - suppression des doublons
  - helpers généraux

---

### 🔹 `first_follow/`
Implémente les fonctions fondamentales utilisées dans certains parsers.

- `first.py`  
  👉 Calcul des ensembles **FIRST**

- `follow.py`  
  👉 Calcul des ensembles **FOLLOW**

---

### 🔹 `outputs/`
Contient les **sorties générées** par les parsers.

- `trees/`  
  👉 Dossier pour stocker les représentations des arbres de parsing.

---

### 🔹 `parsers/`
Contient toutes les implémentations des algorithmes de parsing.

- `__init__.py`  
  👉 Fichier d'initialisation du package parsers.

---

## 📁 `parsers/common/`

Code **partagé entre tous les parsers** pour éviter la duplication.

- `item_base.py`  
  👉 Définition d’un item LR générique  
  Exemple : `A → α • β`

- `state_base.py`  
  👉 Représentation d’un état = ensemble d’items  
  👉 gestion des comparaisons d’états

- `closure_base.py`  
  👉 Logique générique de la fonction **closure**  
  👉 peut être adaptée pour LR(0) et LR(1)

- `goto_base.py`  
  👉 Implémentation de la fonction **GOTO**  
  👉 transition entre états

- `automaton_base.py`  
  👉 Structure de l’automate :
  - liste des états
  - transitions
  - état initial

- `helpers.py`  
  👉 Fonctions d'aide communes utilisées par tous les parsers.

- `parser_base.py`  
  👉 Classe de base pour les parsers, définissant l'interface commune.

---

## 📁 `parsers/lr0/`

Implémentation complète du parsing **LR(0)** (base du projet).

- `items.py`  
  👉 Gestion des items LR(0)

- `closure.py`  
  👉 Implémentation spécifique de **closure LR(0)**

- `goto.py`  
  👉 Implémentation de **GOTO LR(0)**

- `automaton.py`  
  👉 Construction de l’automate LR(0)

- `table.py`  
  👉 Construction de la table :
  - ACTION
  - GOTO

- `parser.py`  
  👉 Simulation du parsing LR(0) :
  - pile
  - shift / reduce
  - accept / erreur

- `lr0_example.md`  
  👉 Exemples et documentation spécifiques au parsing LR(0)

---

## 📁 `parsers/slr/`

Extension de LR(0) utilisant les ensembles **FOLLOW**.

- `table.py`  
  👉 Construction de la table SLR :
  - résout certains conflits LR(0)
  - utilise FOLLOW

- `parser.py`  
  👉 Parsing SLR basé sur la table

- `slr_example.md`  
  👉 Exemples et documentation spécifiques au parsing SLR

---

## 📁 `parsers/clr/` (LR(1))

Implémentation du parsing **LR(1)** avec lookahead.

- `items.py`  
  👉 Items LR(1) :  
  `A → α • β , a`

- `closure.py`  
  👉 Closure avec propagation des lookahead

- `goto.py`  
  👉 GOTO avec lookahead

- `automaton.py`  
  👉 Automate LR(1)

- `table.py`  
  👉 Table LR(1)

- `parser.py`  
  👉 Parsing LR(1)

- `clr_example.md`  
  👉 Exemples et documentation spécifiques au parsing CLR (LR(1))

---

## 📁 `parsers/lalr/`

Optimisation de LR(1) (réduction du nombre d’états).

- `merge_states.py`  
  👉 Fusion des états ayant le même noyau LR(0)

- `automaton.py`  
  👉 Construction de l'automate pour le parsing LALR.

- `table.py`  
  👉 Construction de la table LALR

- `parser.py`  
  👉 Parsing LALR

- `lalr_example.md`  
  👉 Exemples et documentation spécifiques au parsing LALR

---

### 🔹 `tests/`

Contient les **tests unitaires** pour chaque parser.

- `test_lr0.py`  
  👉 Test du parsing LR(0)
  > python -m tests.test_lr0

- `test_slr.py`  
  👉 Test du parsing SLR
  > python -m tests.slr

- `test_clr.py`  
  👉 Test du parsing LR(1)
  > python -m tests.test_clr

- `test_lalr.py`  
  👉 Test du parsing LALR
  > python -m tests.test_lalr

- `test_french_clr.py`  
  👉 Tests unitaires pour le parser CLR avec des grammaires françaises.
  > python -m tests.test_french_clr

- `test_french_lalr.py`  
  👉 Tests unitaires pour le parser LALR avec des grammaires françaises.
  > python -m tests.test_french_lalr

---

### 🔹 `docs/`

Documentation interne du projet.

- `notes.md`  
  👉 Notes personnelles

- `french_grammar.md`  
  👉 Documentation sur les grammaires françaises utilisées dans le projet.

---

## 🚀 Objectif final

Créer un parser complet capable d’analyser des expressions selon une grammaire donnée.
