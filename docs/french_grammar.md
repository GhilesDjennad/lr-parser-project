## Mini-grammaire du français

---

## Objectif

Dans le cadre de la **Partie 2 du projet**, l'objectif est de définir une **mini-grammaire du français** compatible avec les parseurs implémentés (LR(0), SLR, CLR, LALR).

Cette grammaire doit permettre d'analyser :
- Des **phrases simples** (sujet + verbe + complément)
- Des **phrases composées** (avec subordonnées, ex : "Robert pense que ...")

---

## Structure générale

Une phrase peut être une **phrase simple** ou une **phrase composée**.

```text
PHRASE → GN GV
PHRASE → GN GV SUB
```

---

## Règles de production

### 1. Groupe nominal (GN)

Un groupe nominal peut être un nom propre ou un déterminant suivi d'un nom.

```text
GN → NOM_PROPRE
GN → DET NOM
```

Exemples : `"Robert"`, `"le chat"`, `"la table"`

---

### 2. Groupe verbal (GV)

Un groupe verbal peut être un verbe seul ou un verbe suivi d'un complément.

```text
GV → VERBE
GV → VERBE GN
```

Exemples : `"mange"`, `"mange la table"`, `"voit le chat"`

---

### 3. Subordonnée (SUB)

Permet d'ajouter une subordonnée introduite par *que*.

```text
SUB → QUE PHRASE
```

Exemple : `"Robert pense que le chat mange la table"`

---

## Lexique (terminaux)

| Catégorie       | Terminaux                        |
|-----------------|----------------------------------|
| Noms propres    | `robert`, `alice`                |
| Déterminants    | `le`, `la`                       |
| Noms communs    | `chat`, `table`                  |
| Verbes          | `mange`, `voit`, `pense`         |
| Mot de liaison  | `que`                            |

---

## Exemples de phrases

### Acceptées : 

- `robert mange`
- `robert mange la table`
- `le chat mange`
- `le chat mange la table`
- `robert pense que le chat mange la table`

### Refusées : 

- `mange robert` — ordre incorrect
- `le mange chat` — syntaxe invalide
- `robert que mange` — structure incorrecte