## Exemple complet LALR(1)

> **Objectif :** comprendre comment LALR(1) combine la **compacité de l'automate LR(0)** avec la **précision des lookaheads de CLR(1)**, en fusionnant les états LR(1) qui partagent le même noyau.

---

## 1. La grammaire de départ

On reprend la même grammaire d'expressions arithmétiques, avec la production augmentée `E' → E` comme axiome.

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

`FIRST(X)` est l'ensemble des terminaux pouvant apparaître **en tête** d'une dérivation de `X`. Identique aux méthodes précédentes.

| Non-terminal | FIRST    | Raisonnement                                            |
|:-------------|:--------:|:--------------------------------------------------------|
| `F`          | `{id}` | Seule règle : `F → id`                                  |
| `T`          | `{id}` | `T → F`, donc FIRST(T) = FIRST(F) = {id}             |
| `E`          | `{id}` | `E → T` et `E → E + T` commencent toutes deux par `id` |

> En LALR(1), FIRST est utilisé lors du `closure` LR(1) pour calculer les lookaheads propagés à chaque nouvel item ajouté.

---

## 3. Calcul de FOLLOW

`FOLLOW(X)` est l'ensemble des terminaux pouvant **suivre** `X` dans une forme sentencielle.

| Non-terminal | FOLLOW      | Raisonnement                                                                      |
|:-------------|:-----------:|:----------------------------------------------------------------------------------|
| `E'`         | `{$}`     | Axiome augmenté                                                                   |
| `E`          | `{$,+}`  | Dans `E' → E` : `$` suit E. Dans `E → E+T` : `+` suit E                       |
| `T`          | `{$,+}`  | Dans `E → E+T` et `E → T` : FOLLOW(E) suit T                                   |
| `F`          | `{$,+}`  | Dans `T → F` : FOLLOW(T) suit F                                                   |

> Comme en CLR(1), le FOLLOW **global** n'est pas utilisé directement dans la table LALR. Les lookaheads sont calculés localement par item puis **fusionnés** lors de la réduction des états.

---

## 4. Le concept clé de LALR(1) : fusion des états LR(1)

### Idée fondamentale

CLR(1) construit un automate très précis mais potentiellement très grand : deux états peuvent avoir le même **noyau LR(0)** (mêmes règles, mêmes positions de point) mais des **lookaheads différents**. LALR(1) fusionne ces états en un seul en **faisant l'union de leurs lookaheads**.

```
Deux états CLR(1) Iᵢ et Iⱼ sont fusionnables si :
  leur noyau LR(0) est identique (mêmes items, même position du •)

L'état LALR résultant a :
  les mêmes items LR(0)
  les lookaheads = union de ceux de Iᵢ et Iⱼ
```

### Risque de fusion

La fusion peut introduire des **conflits reduce/reduce** si les lookaheads fusionnés d'items complets différents se chevauchent. Si cela arrive, la grammaire est LALR(1)-incompatible (mais peut être CLR(1)-compatible).

### Comparaison des états

| Méthode     | Nombre d'états      | Lookahead                     |
|:------------|:-------------------:|:------------------------------|
| LR(0)/SLR   | Minimal             | Aucun / FOLLOW global         |
| CLR(1)      | Maximal             | Précis par item               |
| **LALR(1)** | **Même que LR(0)**  | **Union des lookaheads CLR**  |

---

## 5. Construction de l'automate LALR(1)

### Étape 1 — Construire l'automate CLR(1) complet

On commence par construire tous les états LR(1), avec leurs lookaheads précis.

---

#### État I₀ — État initial

**Noyau :** `[E' → • E, $]`

```
[E' → • E,     $    ]
[E  → • E + T, $ / +]
[E  → • T,     $ / +]
[T  → • F,     $ / +]
[F  → • id,    $ / +]
```

**Transitions depuis I₀ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁**    |
| `E`        | **I₂**    |
| `T`        | **I₃**    |
| `F`        | **I₄**    |

---

#### État I₁ — après lecture de `id` depuis I₀

```
[F → id •, $]
[F → id •, +]
```

Noyau LR(0) : `{F → id•}`  — lookaheads : `{$,+}`

---

#### État I₂ — après lecture de `E` depuis I₀

```
[E' → E •,     $    ]
[E  → E • + T, $ / +]
```

**Transitions depuis I₂ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `+`        | **I₅**    |

---

#### État I₃ — après lecture de `T` depuis I₀

```
[E → T •, $]
[E → T •, +]
```

Noyau LR(0) : `{E → T•}` — lookaheads : `{$,+}`

---

#### État I₄ — après lecture de `F` depuis I₀

```
[T → F •, $]
[T → F •, +]
```

Noyau LR(0) : `{T → F•}` — lookaheads : `{$,+}`

---

#### État I₅ — après lecture de `+` depuis I₂

```
[E → E + • T, $ / +]
[T → • F,     $ / +]
[F → • id,    $ / +]
```

**Transitions depuis I₅ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁'**   |
| `T`        | **I₆**    |
| `F`        | **I₄'**   |

> **I₁' et I₄'** sont de nouveaux états CLR créés depuis I₅. Regardons s'ils peuvent être fusionnés avec I₁ et I₄.

---

#### État I₁' — après lecture de `id` depuis I₅

```
[F → id •, $]
[F → id •, +]
```

Noyau LR(0) : `{F → id•}` — lookaheads : `{$,+}`

---

#### État I₄' — après lecture de `F` depuis I₅

```
[T → F •, $]
[T → F •, +]
```

Noyau LR(0) : `{T → F•}` — lookaheads : `{$,+}`

---

#### État I₆ — après lecture de `T` depuis I₅

```
[E → E + T •, $]
[E → E + T •, +]
```

Noyau LR(0) : `{E → E+T•}` — lookaheads : `{$,+}`

---

### Étape 2 — Identifier les états fusionnables

On compare les **noyaux LR(0)** de tous les états CLR(1) :

| Noyau LR(0)       | États CLR(1) avec ce noyau | Lookaheads      | Fusion possible ? |
|:------------------|:--------------------------:|:---------------:|:-----------------:|
| `F → id•`        | I₁ et I₁'                 | `{$,+}` et `{$,+}` | Oui          |
| `T → F•`         | I₄ et I₄'                 | `{$,+}` et `{$,+}` | Oui          |
| `E → T•`         | I₃ seulement               | `{$,+}`         | (pas de doublon)  |
| `E → E+T•`     | I₆ seulement               | `{$,+}`         | (pas de doublon)  |

Dans cet exemple, les lookaheads sont déjà identiques car la grammaire est simple. La fusion ne change donc rien ici — c'est pourquoi LALR(1) et CLR(1) donnent la même table sur cet exemple.

---

### Étape 3 — États LALR résultants après fusion

| État LALR | Fusion de         | Items résultants                          |
|:---------:|:-----------------:|:------------------------------------------|
| **I₀**    | I₀                | (inchangé)                                |
| **I₁**    | I₁ + I₁'          | `[F → id •, $ / +]` (union des lookaheads) |
| **I₂**    | I₂                | (inchangé)                                |
| **I₃**    | I₃                | (inchangé)                                |
| **I₄**    | I₄ + I₄'          | `[T → F •, $ / +]` (union des lookaheads) |
| **I₅**    | I₅                | (inchangé)                                |
| **I₆**    | I₆                | (inchangé)                                |

L'automate LALR(1) final contient **7 états** — exactement autant que l'automate LR(0)/SLR(1).

---

### Automate LALR(1) final (états et transitions)

```
              id              F              T              E
    I₀ ────────► I₁    ──────► I₄    ──────► I₃    ──────► I₂
                 │              │              │              │
         [F→id•,   [T→F•,    [E→T•,          │ +
          $/+]      $/+]      $/+]            ▼
                                             I₅
                                    id /      |      \ T
                                    I₁        I₄      I₆
                                (fusionné) (fusionné) [E→E+T•,$/+]
```

---

## 6. Construction de la table LALR(1)

### Principe de remplissage

La règle est la même qu'en CLR(1), mais appliquée aux états **fusionnés** :

```
Pour un item complet [A → α •, a] dans l'état Iᵢ (LALR) :
  ACTION[i, a] = reduce (A → α)   ← uniquement sur le lookahead a

Pour un item [A → α • t β, b], t terminal :
  ACTION[i, t] = shift vers goto(i, t)

Pour [E' → E •, $] :
  ACTION[i, $] = acc
```

### Application sur chaque état

| État | Items complets                             | Lookaheads  | Réductions          |
|:----:|:-------------------------------------------|:-----------:|:--------------------|
| I₁   | `[F → id •, $]` et `[F → id •, +]`        | `{$,+}`  | r4 sur `$` et `+`  |
| I₂   | `[E' → E •, $]`                            | `{$}`     | acc sur `$`         |
| I₃   | `[E → T •, $]` et `[E → T •, +]`          | `{$,+}`  | r2 sur `$` et `+`  |
| I₄   | `[T → F •, $]` et `[T → F •, +]`          | `{$,+}`  | r3 sur `$` et `+`  |
| I₆   | `[E → E + T •, $]` et `[E → E + T •, +]`  | `{$,+}`  | r1 sur `$` et `+`  |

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

## 7. Déroulement du parsing de `id+id$`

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
| 10    | `[0,2]`         | `$`             | ACTION[2,$] = **acc**                    |

### Détail des réductions (évolution de la pile)

| Étape | Règle appliquée | Long. | Dépile vers | GOTO consulté  | Nouvel état empilé |
|:-----:|:----------------|:-----:|:-----------:|:--------------:|:------------------:|
|   2   | `F → id`        |   1   | sommet = 0  | GOTO[0,F] = 4 | **4**              |
|   3   | `T → F`         |   1   | sommet = 0  | GOTO[0,T] = 3 | **3**              |
|   4   | `E → T`         |   1   | sommet = 0  | GOTO[0,E] = 2 | **2**              |
|   7   | `F → id`        |   1   | sommet = 5  | GOTO[5,F] = 4 | **4**              |
|   8   | `T → F`         |   1   | sommet = 5  | GOTO[5,T] = 6 | **6**              |
|   9   | `E → E + T`     |   3   | sommet = 0  | GOTO[0,E] = 2 | **2**              |

---

## 8. Quand LALR(1) fait vraiment la différence — Conflit CLR résolu, conflit LALR introduit

### Cas où LALR(1) réussit là où SLR échoue

Reprenons la grammaire classique :

```
S → L = R  |  R
L → * R    |  id
R → L
```

En SLR(1), l'état contenant `[R → L •]` et `[S → L • = R]` produit un conflit shift/reduce car `=` ∈ FOLLOW(R) = `{ $, = }`.

En CLR(1) et LALR(1), l'item complet est `[R → L •, $]` — le lookahead est `$` uniquement, pas `=`. Le shift sur `=` et la réduction sur `$` ne se chevauchent plus : **pas de conflit**.

### Cas où LALR(1) échoue là où CLR(1) réussit

Considérons la grammaire suivante (exemple classique de Aho, Lam, Sethi, Ullman) :

```
S → a E c  |  a F d  |  b F c  |  b E d
E → e
F → e
```

En CLR(1), les deux états ayant pour noyau `{ E → e •, F → e • }` ont des lookaheads **disjoints** selon le contexte (c ou d), donc pas de conflit reduce/reduce.

En LALR(1), ces deux états sont fusionnés. L'union de leurs lookaheads mélange `c` et `d` pour les deux items complets → **conflit reduce/reduce** : le parseur ne sait pas s'il doit réduire `E → e` ou `F → e`.

> Cela illustre la seule limite de LALR(1) par rapport à CLR(1) : la fusion peut, dans des cas rares, créer des conflits reduce/reduce artificiels. En pratique, la quasi-totalité des grammaires de langages réels sont LALR(1).

---

## 9. Comparaison complète LR(0) / SLR(1) / CLR(1) / LALR(1)

| Critère                    | LR(0)               | SLR(1)                  | CLR(1)                          | LALR(1)                          |
|:---------------------------|:-------------------:|:-----------------------:|:-------------------------------:|:--------------------------------:|
| **Automate utilisé**       | LR(0)               | LR(0)                   | LR(1) canonique                 | LR(1) fusionné                   |
| **Lookahead**              | Aucun               | FOLLOW(A) global        | Lookahead local par item        | Union des lookaheads CLR         |
| **Critère de réduction**   | Tous les terminaux  | `a ∈ FOLLOW(A)`         | `a` = lookahead de l'item       | `a` = lookahead fusionné         |
| **Nombre d'états**         | Minimal             | Minimal                 | Maximal                         | **Même que LR(0)**               |
| **Conflits shift/reduce**  | Nombreux            | Moins                   | Minimum                         | Quasi-minimum                    |
| **Conflits reduce/reduce** | Nombreux            | Moins                   | Minimum                         | Légèrement plus que CLR(1)       |
| **Puissance**              | La plus faible      | Intermédiaire           | La plus forte                   | Quasi-équivalente à CLR(1)       |
| **Utilisé en pratique**    | Non                 | Rarement                | Non (trop d'états)              | **Oui — yacc, bison, menhir**    |

---

## 10. Algorithme de construction LALR(1) résumé

```
1. Construire l'automate CLR(1) complet (tous les états LR(1))

2. Regrouper les états CLR(1) par noyau LR(0) commun :
     noyau(Iᵢ) = { A → α • β  |  [A → α • β, a] ∈ Iᵢ }

3. Pour chaque groupe d'états partageant le même noyau :
     Fusionner en un seul état LALR
     Lookahead(item fusionné) = ⋃ lookaheads de chaque état du groupe

4. Vérifier l'absence de conflits dans les états fusionnés :
     Si deux items complets [A → α •, a] et [B → β •, a] coexistent
     dans un même état LALR avec le même a → conflit reduce/reduce

5. Remplir la table ACTION/GOTO comme en CLR(1)
   en utilisant les lookaheads fusionnés
```

---

## 11. Conclusion et points à retenir

| Concept                | Rôle dans LALR(1)                                                                              |
|:-----------------------|:-----------------------------------------------------------------------------------------------|
| **Item LR(1)**         | Couple `[A → α • β, a]` — base de la construction initiale (identique à CLR)                  |
| **Noyau LR(0)**        | Critère de fusion : deux états CLR avec le même noyau sont fusionnés en un état LALR           |
| **Fusion des états**   | Réduit le nombre d'états à celui de LR(0) tout en conservant les lookaheads                   |
| **Lookahead fusionné** | Union des lookaheads des états fusionnés — peut créer des conflits reduce/reduce rares         |
| **FIRST**              | Utilisé dans closure LR(1) pour propager les lookaheads                                        |
| **FOLLOW**             | Non utilisé directement dans la table — remplacé par les lookaheads locaux                     |
| **Avantage sur CLR**   | Automate compact (même taille que LR(0)) → utilisable en pratique pour des langages réels      |
| **Avantage sur SLR**   | Lookaheads plus précis que FOLLOW global → moins de conflits                                   |
| **Limite vs CLR**      | La fusion peut introduire des conflits reduce/reduce absents en CLR(1) (cas très rares)        |
| **Outil réel**         | yacc, GNU bison, menhir (OCaml), ANTLR (mode SLL), Cup (Java) utilisent tous LALR(1)          |