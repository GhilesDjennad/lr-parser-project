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
│   └── grammar_examples.py
│
├── core/
│   ├── grammar.py
│   └── utils.py
│
├── first_follow/
│   ├── first.py
│   └── follow.py
│
├── parsers/
│   ├── common/
│   │   ├── item_base.py
│   │   ├── state_base.py
│   │   ├── closure_base.py
│   │   ├── goto_base.py
│   │   └── automaton_base.py
│   │
│   ├── lr0/
│   │   ├── items.py
│   │   ├── closure.py
│   │   ├── goto.py
│   │   ├── automaton.py
│   │   ├── table.py
│   │   └── parser.py
│   │
│   ├── slr/
│   │   ├── table.py
│   │   └── parser.py
│   │
│   ├── clr/
│   │   ├── items.py
│   │   ├── closure.py
│   │   ├── goto.py
│   │   ├── automaton.py
│   │   ├── table.py
│   │   └── parser.py
│   │
│   └── lalr/
│       ├── merge_states.py
│       ├── table.py
│       └── parser.py
│
├── tests/
│   ├── test_lr0.py
│   ├── test_slr.py
│   ├── test_clr.py
│   └── test_lalr.py
│
└── docs/
    └── notes.md
```

---

## 📂 Description des dossiers

### 🔹 config/
Contient les exemples de grammaires utilisées pour tester les parsers.

### 🔹 core/
Contient les structures principales :
- `grammar.py` : représentation d’une grammaire
- `utils.py` : fonctions utilitaires (affichage, debug)

### 🔹 first_follow/
Implémentation des fonctions :
- FIRST
- FOLLOW

Utilisé dans SLR et CLR.

### 🔹 parsers/
Contient toutes les implémentations des parsers.

#### 📁 common/
Code partagé entre tous les parsers :
- structure des items
- états
- fonctions closure et goto
- construction d’automate

#### 📁 lr0/
Implémentation du parsing LR(0) :
- items
- closure
- goto
- automate
- table
- parser

#### 📁 slr/
Extension de LR(0) utilisant FOLLOW pour améliorer la table.

#### 📁 clr/
Implémentation LR(1) avec lookahead.

#### 📁 lalr/
Optimisation de CLR en fusionnant les états.

### 🔹 tests/
Tests unitaires pour chaque type de parser.

### 🔹 docs/
Notes et explications du projet.

---

## ⚙️ Étapes du projet

1. Implémenter LR(0)
2. Ajouter SLR (avec FOLLOW)
3. Implémenter CLR (LR(1))
4. Implémenter LALR

---

## 🚀 Objectif final

Créer un parser complet capable d’analyser des expressions selon une grammaire donnée.
