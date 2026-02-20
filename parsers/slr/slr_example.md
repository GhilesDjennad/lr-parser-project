## Exemple complet SLR(1)

> **Objectif :** comprendre en quoi SLR(1) améliore LR(0), comment les ensembles FOLLOW permettent de résoudre des conflits, et comment la table d'analyse est construite et utilisée.

---

## 1. La grammaire de départ

On reprend la même grammaire d'expressions arithmétiques que pour LR(0), avec la production augmentée `E'→E` comme axiome.

```
(0)  E' → E          ← production augmentée (axiome)
(1)  E  → E + T
(2)  E  → T
(3)  T  → F
(4)  F  → id
```

**Mot à analyser :** `id+id$`  (le symbole `$` marque la fin du flux de tokens)

---

## 2. Calcul de FIRST

`FIRST(X)` est l'ensemble des terminaux pouvant apparaître **en tête** d'une dérivation de `X`. Ce calcul est identique à LR(0) — il ne dépend que de la structure de la grammaire, pas de la méthode d'analyse.

| Non-terminal | FIRST    | Raisonnement                                            |
|:-------------|:--------:|:--------------------------------------------------------|
| `F`          | `{id}` | Seule règle : `F→id`                                  |
| `T`          | `{id}` | `T→F`, donc FIRST(T) = FIRST(F) = {id}             |
| `E`          | `{id}` | `E→T` et `E→E+T` commencent toutes deux par `id` |

---

## 3. Calcul de FOLLOW

`FOLLOW(X)` est l'ensemble des terminaux pouvant **suivre** `X` dans une forme sentencielle. C'est ici que SLR(1) se distingue de LR(0) : ces ensembles servent à **restreindre** les réductions dans la table d'analyse.

**Règle générale :**
- `$` est toujours dans FOLLOW de l'axiome augmenté.
- Si `A → αBβ`, alors FIRST(β) \ {ε} ⊆ FOLLOW(B).
- Si `A → αB` (ou β ⟹* ε), alors FOLLOW(A) ⊆ FOLLOW(B).

| Non-terminal | FOLLOW      | Raisonnement                                                                                       |
|:-------------|:-----------:|:---------------------------------------------------------------------------------------------------|
| `E'`         | `{$}`     | Axiome augmenté, seul `$` le suit                                                                  |
| `E`          | `{$,+}`  | Dans `E'→E` : `$` suit E. Dans `E→E+T` : `+` suit E                                        |
| `T`          | `{$,+}`  | Dans `E→E+T` : FOLLOW(E) suit T. Dans `E→T` : FOLLOW(E) suit T                             |
| `F`          | `{$,+}`  | Dans `T→F` : FOLLOW(T) suit F                                                                    |

---

## 4. Automate LR(0) — base commune à SLR

L'automate utilisé par SLR(1) est **identique** à celui de LR(0). La différence entre les deux méthodes réside uniquement dans la façon de remplir la table d'analyse, pas dans la construction des états.

### Rappel des concepts

- **Item LR(0) :** une règle avec un point `•` indiquant la position d'avancement.  
  Ex : `E → E • + T` signifie "j'ai reconnu `E`, j'attends `+` puis `T`".
- **closure(I) :** si `A → α • B β` est dans I, on ajoute tous les items `B → • γ` pour chaque règle de B, et on répète jusqu'à stabilisation.
- **goto(I, X) :** on avance le point sur `X` dans tous les items concernés, puis on applique closure.

---

### État I₀ — État initial

```
Noyau :  E' → • E

Après closure :
  E' → • E
  E  → • E + T
  E  → • T
  T  → • F
  F  → • id
```

**Transitions depuis I₀ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁**    |
| `E`        | **I₂**    |
| `T`        | **I₃**    |
| `F`        | **I₄**    |

---

### État I₁ — après lecture de `id`

```
F → id •
```
Item complet → réduction candidate par `F → id`.

---

### État I₂ — après lecture de `E`

```
E' → E •
E  → E • + T
```
`E' → E •` est l'item d'acceptation. `E → E • + T` attend encore `+`.

**Transitions depuis I₂ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `+`        | **I₅**    |

---

### État I₃ — après lecture de `T`

```
E → T •
```
Item complet → réduction candidate par `E → T`.

---

### État I₄ — après lecture de `F`

```
T → F •
```
Item complet → réduction candidate par `T → F`.

---

### État I₅ — après lecture de `+` depuis I₂

```
Noyau :  E → E + • T

Après closure :
  E → E + • T
  T → • F
  F → • id
```

**Transitions depuis I₅ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁**    |
| `T`        | **I₆**    |
| `F`        | **I₄**    |

---

### État I₆ — après lecture de `T` depuis I₅

```
E → E + T •
```
Item complet → réduction candidate par `E → E + T`.

---

## 5. Construction de la table SLR(1)

### La différence fondamentale avec LR(0)

En LR(0), un item complet `A → α •` provoque une réduction **sur tous les terminaux** (y compris ceux qui n'ont aucun sens à cet endroit), ce qui génère facilement des conflits.

En **SLR(1)**, on ne place la réduction `reduce A → α` dans la colonne `a` que si `a ∈ FOLLOW(A)`. Cela **restreint** les réductions aux seuls contextes où elles sont légitimes, éliminant ainsi de nombreux conflits.

```
Règle SLR :
  Pour chaque état Iᵢ et item complet A → α • :
    Pour chaque a ∈ FOLLOW(A) :
      ACTION[i, a] = reduce (A → α)
```

### Application sur notre exemple

| État | Item complet         | LHS | FOLLOW(LHS)  | Colonnes reduce |
|:----:|:---------------------|:---:|:------------:|:---------------:|
| I₁   | `F → id•`           | F   | `{$,+}`   | `+`, `$`        |
| I₃   | `E → T•`            | E   | `{$,+}`   | `+`, `$`        |
| I₄   | `T → F•`            | T   | `{$,+}`   | `+`, `$`        |
| I₆   | `E → E+T•`        | E   | `{$,+}`   | `+`, `$`        |

> Dans cet exemple, LR(0) et SLR(1) donnent la même table car la grammaire est aussi LR(0). Sur des grammaires plus complexes, SLR(1) évite des conflits là où LR(0) échouerait.

---

### Table ACTION

| État | `id` | `+`  | `$`  |
|:----:|:----:|:----:|:----:|
|  0   |  s1  |      |      |
|  1   |      |  r4  |  r4  |
|  2   |      |  s5  | acc  |
|  3   |      |  r2  |  r2  |
|  4   |      |  r3  |  r3  |
|  5   |  s1  |      |      |
|  6   |      |  r1  |  r1  |

**Convention :** `sN` = shift vers état N | `rK` = reduce par règle K | `acc` = acceptation | (vide) = erreur

**Règles rappelées :**
- r1 : `E → E + T`
- r2 : `E → T`
- r3 : `T → F`
- r4 : `F → id`

### Table GOTO

| État | `E` | `T` | `F` |
|:----:|:---:|:---:|:---:|
|  0   |  2  |  3  |  4  |
|  5   |     |  6  |  4  |

---

## 6. Déroulement du parsing de `id + id $`

Le parseur maintient une **pile d'états** et consomme les tokens un à un.

| Étape | Pile             | Entrée restante | Action                                       |
|:-----:|:-----------------|:----------------|:---------------------------------------------|
|  1    | `[0]`            | `id+id$`     | ACTION[0,id] = **s1** → shift               |
|  2    | `[0,1]`         | `+id$`        | ACTION[1,+] = **r4** → reduce F → id        |
|  3    | `[0,4]`         | `+id$`        | ACTION[4,+] = **r3** → reduce T → F         |
|  4    | `[0,3]`         | `+id$`        | ACTION[3,+] = **r2** → reduce E → T         |
|  5    | `[0,2]`         | `+id$`        | ACTION[2,+] = **s5** → shift                |
|  6    | `[0,2,5]`      | `id$`          | ACTION[5,id] = **s1** → shift               |
|  7    | `[0,2,5,1]`   | `$`             | ACTION[1,$] = **r4** → reduce F → id        |
|  8    | `[0,2,5,4]`   | `$`             | ACTION[4,$] = **r3** → reduce T → F         |
|  9    | `[0,2,5,6]`   | `$`             | ACTION[6,$] = **r1** → reduce E → E + T     |
| 10    | `[0,2]`         | `$`             | ACTION[2,$] = **acc**                     |

### Détail des réductions (évolution de la pile)

Lors d'une réduction par une règle de longueur `n`, on **dépile `n` états**, puis on consulte GOTO[état_sommet, LHS].

| Étape | Règle appliquée | Long. | Dépile vers | GOTO consulté    | Nouvel état empilé |
|:-----:|:----------------|:-----:|:-----------:|:----------------:|:------------------:|
|   2   | `F → id`        |   1   | sommet=0  | GOTO[0,F] = 4   | **4**              |
|   3   | `T → F`         |   1   | sommet=0  | GOTO[0,T] = 3   | **3**              |
|   4   | `E → T`         |   1   | sommet=0  | GOTO[0,E] = 2   | **2**              |
|   7   | `F → id`        |   1   | sommet=5  | GOTO[5,F] = 4   | **4**              |
|   8   | `T → F`         |   1   | sommet=5  | GOTO[5,T] = 6   | **6**              |
|   9   | `E → E + T`     |   3   | sommet=0  | GOTO[0,E] = 2   | **2**              |

---

## 7. Comparaison LR(0) vs SLR(1) vs LALR(1) vs LR(1)

| Méthode    | Automate utilisé | Critère de réduction             | Puissance        | Complexité de construction |
|:-----------|:----------------:|:--------------------------------:|:----------------:|:--------------------------:|
| **LR(0)**  | LR(0)            | Tous les terminaux               | La plus faible   | Très simple                |
| **SLR(1)** | LR(0)            | `a ∈ FOLLOW(A)`                  | Intermédiaire    | Simple                     |
| **LALR(1)**| LR(1) fusionné   | Lookahead local (par état fusionné) | Quasi LR(1)   | Modéré (utilisé en pratique) |
| **LR(1)**  | LR(1)            | Lookahead exact par item         | La plus forte    | Complexe (états nombreux)  |

> **SLR(1) en pratique :** la majorité des grammaires de langages de programmation réels ne sont pas SLR(1). On utilise alors **LALR(1)** (utilisé par yacc/bison) qui offre la même puissance pratique que LR(1) avec un automate compact.

---

## 8. Conclusion et points à retenir

| Concept            | Rôle dans SLR(1)                                                                            |
|:-------------------|:--------------------------------------------------------------------------------------------|
| **Automate LR(0)** | Identique à LR(0) — SLR ne change pas la construction des états                            |
| **FOLLOW(A)**      | Restreint les réductions aux contextes légitimes → résout les conflits de LR(0)            |
| **shift**          | Lire le prochain token et empiler le nouvel état                                             |
| **reduce**         | Dépiler `|rhs|` états, transiter via GOTO sur le LHS de la règle                           |
| **accept**         | Atteint quand `E' → E •` est actif et l'entrée est épuisée (`$`)                           |
| **Conflit SLR**    | Si `a ∈ FOLLOW(A)` et `a` déclenche aussi un shift → conflit shift/reduce non résolu → LALR |