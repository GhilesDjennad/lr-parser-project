## Exemple complet CLR(1)

> **Objectif :** comprendre comment CLR(1) (aussi appelé LR(1) canonique) améliore SLR(1) en intégrant un **symbole de prévisualisation (lookahead)** directement dans chaque item, permettant de résoudre des conflits que SLR(1) ne peut pas gérer.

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

`FIRST(X)` est l'ensemble des terminaux pouvant apparaître **en tête** d'une dérivation de `X`. Ce calcul est identique à LR(0) et SLR(1).

| Non-terminal | FIRST    | Raisonnement                                            |
|:-------------|:--------:|:--------------------------------------------------------|
| `F`          | `{id}` | Seule règle : `F → id`                                  |
| `T`          | `{id}` | `T → F`, donc FIRST(T) = FIRST(F) = {id}             |
| `E`          | `{id}` | `E → T` et `E → E + T` commencent toutes deux par `id` |

> **Note :** en CLR(1), FIRST est utilisé pour calculer les **lookaheads** des items lors de la construction des états — c'est son rôle principal ici.

---

## 3. Calcul de FOLLOW

`FOLLOW(X)` est l'ensemble des terminaux pouvant **suivre** `X` dans une forme sentencielle.

| Non-terminal | FOLLOW      | Raisonnement                                                                      |
|:-------------|:-----------:|:----------------------------------------------------------------------------------|
| `E'`         | `{$}`     | Axiome augmenté                                                                   |
| `E`          | `{$,+}`  | Dans `E' → E` : `$` suit E. Dans `E → E + T` : `+` suit E                       |
| `T`          | `{$,+}`  | Dans `E → E + T` et `E → T` : FOLLOW(E) suit T                                   |
| `F`          | `{$,+}`  | Dans `T → F` : FOLLOW(T) suit F                                                   |

> **Attention :** en CLR(1), le FOLLOW global n'est **pas utilisé** pour remplir la table (contrairement à SLR). Chaque item porte son propre lookahead, calculé localement. Le tableau ci-dessus est donné à titre de référence pour comprendre l'origine des lookaheads.

---

## 4. Le concept clé de CLR(1) : les items LR(1)

### Différence fondamentale avec LR(0) et SLR(1)

| Méthode    | Item type                        | Lookahead                        |
|:-----------|:---------------------------------|:---------------------------------|
| LR(0)      | `A → α • β`                      | Aucun — réduction sur tout       |
| SLR(1)     | `A → α • β`                      | FOLLOW(A) global (approx.)       |
| **CLR(1)** | `[A → α • β, a]`                 | `a` précis, calculé par état     |

Un **item LR(1)** est un couple `[A → α • β, a]` où :
- `A → α • β` est un item LR(0) classique (règle avec point),
- `a` est le **lookahead** : le terminal qui doit être lu pour que la réduction `A → α` soit applicable.

### Règle de réduction CLR(1)

```
Pour un item complet [A → α •, a] dans l'état Iᵢ :
  ACTION[i, a] = reduce (A → α)

La réduction n'est placée que sur la colonne a,
et non sur tout FOLLOW(A) comme en SLR.
```

C'est cette précision accrue qui permet à CLR(1) de traiter davantage de grammaires sans conflits.

---

## 5. Calcul du lookahead dans closure

### Règle de propagation du lookahead

Lors du calcul de `closure`, si l'état contient l'item `[A → α • B β, a]`, on ajoute pour chaque règle `B → γ` :

```
[B → • γ, b]   pour tout b ∈ FIRST(β a)
```

- Si `β` peut dériver ε, alors `a` lui-même est propagé dans le lookahead.
- Si `β` ne peut pas dériver ε, on prend `FIRST(β)`.

---

## 6. Construction de l'automate CLR(1)

### État I₀ — État initial

**Noyau :** `[E' → • E, $]`

On applique closure :

```
[E' → • E,     $]      ← item de départ

  E apparaît → on ajoute les règles de E avec lookahead FIRST(ε $) = {$}
  Mais dans E' → • E, après E il n'y a rien, donc β = ε → lookahead = a = $

[E  → • E + T, $]      ← lookahead : ce qui suit E dans E'→E est $
[E  → • E + T, +]      ← lookahead : ce qui suit E dans E→E+T est +
[E  → • T,     $]
[E  → • T,     +]

  T apparaît → lookahead = FIRST(ε) avec a = $ ou + → {$,+}

[T  → • F,     $]
[T  → • F,     +]

  F apparaît → lookahead = {$,+}

[F  → • id,    $]
[F  → • id,    +]
```

**I₀ :**
```
[E' → • E,     $      ]
[E  → • E + T, $ / +  ]
[E  → • T,     $ / +  ]
[T  → • F,     $ / +  ]
[F  → • id,    $ / +  ]
```

> On regroupe les items identiques avec des lookaheads multiples : `[F → • id, $ / +]` signifie deux items `[F → • id, $]` et `[F → • id, +]`.

**Transitions depuis I₀ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁**    |
| `E`        | **I₂**    |
| `T`        | **I₃**    |
| `F`        | **I₄**    |

---

### État I₁ — après lecture de `id`

On avance le point dans `[F → • id, $ / +]` sur `id`.

```
[F → id •, $]
[F → id •, +]
```

Items complets → réduction par `F → id` possible sur `$` et `+`.

---

### État I₂ — après lecture de `E`

On avance le point dans `[E' → • E, $]` et `[E → • E + T, $ / +]` sur `E`.

```
[E' → E •,     $    ]
[E  → E • + T, $ / +]
```

- `[E' → E •, $]` : item d'**acceptation** (sur `$`).
- `[E → E • + T, $ / +]` : attend encore `+`.

**Transitions depuis I₂ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `+`        | **I₅**    |

---

### État I₃ — après lecture de `T`

On avance le point dans `[E → • T, $ / +]` sur `T`.

```
[E → T •, $]
[E → T •, +]
```

Items complets → réduction par `E → T` sur `$` et `+`.

---

### État I₄ — après lecture de `F`

On avance le point dans `[T → • F, $ / +]` sur `F`.

```
[T → F •, $]
[T → F •, +]
```

Items complets → réduction par `T → F` sur `$` et `+`.

---

### État I₅ — après lecture de `+` depuis I₂

On avance le point dans `[E → E • + T, $ / +]` sur `+`, puis closure.

```
Noyau : [E → E + • T, $ / +]

  T apparaît → lookahead = FIRST(ε) avec a = $ ou + → { $, + }

[E → E + • T, $ / +]
[T → • F,     $ / +]
[F → • id,    $ / +]
```

**Transitions depuis I₅ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `id`       | **I₁**    |
| `T`        | **I₆**    |
| `F`        | **I₄**    |

> On remarque que I₁ et I₄ sont **réutilisés** depuis I₀ car leurs items LR(1) (noyau + lookaheads) sont identiques. C'est la fusion des états qui rend CLR économique ici.

---

### État I₆ — après lecture de `T` depuis I₅

On avance le point dans `[E → E + • T, $ / +]` sur `T`.

```
[E → E + T •, $]
[E → E + T •, +]
```

Items complets → réduction par `E → E + T` sur `$` et `+`.

---

### Résumé de l'automate CLR(1)

```
              id              F              T              E
    I₀ ────────► I₁    ──────► I₄    ──────► I₃    ──────► I₂
                 │                                            │
          (reduce F→id                                        │ +
           sur {$,+})                                         ▼
                                                             I₅
                                                      id /    |  \ T
                                                        I₁   I₄   I₆
```

---

## 7. Construction de la table CLR(1)

### Principe de remplissage

| Situation                                | Action                                                    |
|:-----------------------------------------|:----------------------------------------------------------|
| Item `[A → α • a β, b]`, `a` terminal   | `ACTION[i,a] = shift` vers goto(i,a)                   |
| Item complet `[A → α •, a]`             | `ACTION[i,a] = reduce (A → α)` **uniquement sur `a`**   |
| Item `[E' → E •, $]`                    | `ACTION[i,$] = acc`                                      |
| Item `[A → α • B β, a]`, B non-terminal | `GOTO[i,B] = goto(i,B)`                                 |

### Application sur chaque état

| État | Items complets               | Réductions                              |
|:----:|:-----------------------------|:----------------------------------------|
| I₁   | `[F → id •, $]` `[F → id •, +]` | r4 sur `$` et `+`                   |
| I₂   | `[E' → E •, $]`              | acc sur `$`                             |
| I₃   | `[E → T •, $]` `[E → T •, +]`   | r2 sur `$` et `+`                   |
| I₄   | `[T → F •, $]` `[T → F •, +]`   | r3 sur `$` et `+`                   |
| I₆   | `[E → E+T •, $]` `[E → E+T •, +]` | r1 sur `$` et `+`               |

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

## 8. Déroulement du parsing de `id + id $`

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
| 10    | `[0,2]`         | `$`             | ACTION[2,$] = **acc**                  |

### Détail des réductions (évolution de la pile)

| Étape | Règle appliquée | Long. | Dépile vers | GOTO consulté    | Nouvel état empilé |
|:-----:|:----------------|:-----:|:-----------:|:----------------:|:------------------:|
|   2   | `F → id`        |   1   | sommet = 0  | GOTO[0,F] = 4   | **4**              |
|   3   | `T → F`         |   1   | sommet = 0  | GOTO[0,T] = 3   | **3**              |
|   4   | `E → T`         |   1   | sommet = 0  | GOTO[0,E] = 2   | **2**              |
|   7   | `F → id`        |   1   | sommet = 5  | GOTO[5,F] = 4   | **4**              |
|   8   | `T → F`         |   1   | sommet = 5  | GOTO[5,T] = 6   | **6**              |
|   9   | `E → E+T`     |   3   | sommet = 0  | GOTO[0,E] = 2   | **2**              |

---

## 9. Quand CLR(1) fait vraiment la différence — Exemple de conflit SLR résolu

Considérons une grammaire ambiguë pour SLR :

```
S → L = R  |  R
L → * R    |  id
R → L
```

En SLR(1), l'état contenant `[R → L •]` et `[S → L • = R]` crée un **conflit shift/reduce** car `=` ∈ FOLLOW(R).

En CLR(1), l'item complet serait `[R → L •, $]` (lookahead `$` seulement, car R n'apparaît qu'en fin de dérivation ici). Le symbole `=` n'est **pas** dans le lookahead de cet item, donc il n'y a pas de réduction sur `=` → **le conflit disparaît**.

> C'est la précision du lookahead local (par item, par état) qui donne à CLR(1) sa supériorité sur SLR(1).

---

## 10. Comparaison complète LR(0) / SLR(1) / CLR(1) / LALR(1)

| Critère                  | LR(0)                  | SLR(1)                    | CLR(1)                         | LALR(1)                        |
|:-------------------------|:----------------------:|:-------------------------:|:------------------------------:|:------------------------------:|
| **Automate utilisé**     | LR(0)                  | LR(0)                     | LR(1) canonique                | LR(1) fusionné                 |
| **Lookahead**            | Aucun                  | FOLLOW(A) global           | Lookahead local par item       | Lookahead local (fusionné)     |
| **Critère de réduction** | Tous les terminaux     | `a ∈ FOLLOW(A)`           | `a` = lookahead de l'item      | `a` = lookahead fusionné       |
| **Nombre d'états**       | Minimal                | Minimal                   | Maximal (peut être très grand) | Même qu'LR(0)/SLR              |
| **Puissance**            | La plus faible         | Intermédiaire              | La plus forte                  | Quasi équivalente à CLR(1)     |
| **Conflits résolus**     | Peu                    | Plus que LR(0)             | Maximum                        | Presque autant que CLR(1)      |
| **Utilisé en pratique**  | Rarement               | Rarement                  | Rarement (trop d'états)        | **Oui** — yacc, bison, menhir  |

> **Pourquoi LALR(1) plutôt que CLR(1) en pratique ?** CLR(1) génère un automate avec potentiellement des milliers d'états pour des grammaires réelles. LALR(1) fusionne les états LR(1) qui ont le même noyau LR(0), produisant un automate compact avec les mêmes performances sur la quasi-totalité des grammaires de langages de programmation.

---

## 11. Conclusion et points à retenir

| Concept              | Rôle dans CLR(1)                                                                              |
|:---------------------|:----------------------------------------------------------------------------------------------|
| **Item LR(1)**       | Couple `[A → α • β, a]` — intègre le lookahead directement dans l'item                       |
| **closure LR(1)**    | Propage les lookaheads via FIRST(β a) lors de l'ajout de nouveaux items                      |
| **goto LR(1)**       | Avance le point sur un symbole, préserve les lookaheads                                       |
| **FIRST**            | Utilisé pour calculer les lookaheads dans closure                                             |
| **FOLLOW**           | Non utilisé directement dans la table CLR — remplacé par les lookaheads locaux               |
| **shift**            | Lire le prochain token et empiler le nouvel état                                              |
| **reduce**           | Dépiler `|rhs|` états, transiter via GOTO — déclenché **uniquement** sur le lookahead `a`    |
| **Avantage sur SLR** | Lookahead précis par item → moins de conflits, grammaires plus riches acceptées              |
| **Limite de CLR**    | Nombre d'états potentiellement très élevé → en pratique on préfère LALR(1)                  |