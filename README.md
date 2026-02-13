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

## 📂 Description des dossiers et fichiers

### 🔹 `config/`
Contient les **grammaires de test** utilisées pour valider les différents parsers.

- `grammar_examples.py`  
  👉 Définit plusieurs grammaires (axiome, règles, mot à parser) pour tester les implémentations.

---

### 🔹 `core/`
Contient les **structures de base indépendantes des algorithmes LR**.

- `grammar.py`  
  👉 Représentation d’une grammaire : axiome, non-terminaux, terminaux, règles.  
  👉 Peut inclure des fonctions utiles (affichage, validation…).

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
  👉 Calcul des ensembles **FIRST** :

- `follow.py`  
  👉 Calcul des ensembles **FOLLOW** :


---

### 🔹 `parsers/`
Contient toutes les implémentations des algorithmes de parsing.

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

---

## 📁 `parsers/slr/`

Extension de LR(0) utilisant les ensembles **FOLLOW**.

- `table.py`  
  👉 Construction de la table SLR :
  - résout certains conflits LR(0)
  - utilise FOLLOW

- `parser.py`  
  👉 Parsing SLR basé sur la table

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

---

## 📁 `parsers/lalr/`

Optimisation de LR(1) (réduction du nombre d’états).

- `merge_states.py`  
  👉 Fusion des états ayant le même noyau LR(0)

- `table.py`  
  👉 Construction de la table LALR

- `parser.py`  
  👉 Parsing LALR

---

### 🔹 `tests/`

Contient les **tests unitaires** pour chaque parser.

- `test_lr0.py`  
  👉 Test du parsing LR(0)

- `test_slr.py`  
  👉 Test du parsing SLR

- `test_clr.py`  
  👉 Test du parsing LR(1)

- `test_lalr.py`  
  👉 Test du parsing LALR

---

### 🔹 `docs/`

Documentation interne du projet.

- `notes.md`  
  👉 Notes personnelles :
  - explications théoriques
  - exemples
  - schémas
  - debugging

---

## ⚙️ Étapes du projet

1. Implémenter LR(0)
2. Ajouter SLR (avec FOLLOW)
3. Implémenter CLR (LR(1))
4. Implémenter LALR

---

## 🚀 Objectif final

Créer un parser complet capable d’analyser des expressions selon une grammaire donnée.
