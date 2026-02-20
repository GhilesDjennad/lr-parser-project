## Exemple complet LR(0)

> **Objectif :** comprendre comment un parseur LR(0) construit son automate, remplit sa table d'analyse et déroule le parsing d'un mot d'entrée.

---

## 1. La grammaire de départ

On travaille sur une grammaire simple d'expressions arithmétiques (addition et identificateurs). On ajoute une **production augmentée** `E' → E` qui sert de règle de départ artificielle — c'est une convention LR standard pour marquer l'acceptation.

```
(0)  E' → E          ← production augmentée (axiome)
(1)  E  → E + T
(2)  E  → T
(3)  T  → F
(4)  F  → id
```

**Mot à analyser :** `id + id $`  (le symbole `$` marque la fin du flux de tokens)

---

## 2. Calcul de FIRST

`FIRST(X)` est l'ensemble des terminaux qui peuvent apparaître **en tête** d'une dérivation de `X`.

| Non-terminal | FIRST      | Raisonnement                                               |
|:-------------|:----------:|:-----------------------------------------------------------|
| `F`          | `{id}`   | Seule règle : `F → id`, donc FIRST(F) = {id}            |
| `T`          | `{id}`   | `T → F`, donc FIRST(T) = FIRST(F) = {id}                |
| `E`          | `{id}`   | `E → T` ou `E → E+T`, les deux commencent par id via T    |

---

## 3. Calcul de FOLLOW

`FOLLOW(X)` est l'ensemble des terminaux qui peuvent suivre `X` dans une forme sentencielle.

| Non-terminal | FOLLOW      | Raisonnement                                                                                  |
|:-------------|:-----------:|:----------------------------------------------------------------------------------------------|
| `E'`         | `{$}`     | C'est l'axiome augmenté, seul `$` le suit                                                     |
| `E`          | `{$,+}`  | Dans `E' → E`, `$` suit E. Dans `E → E + T`, `+` suit E                                      |
| `T`          | `{$,+}`  | Dans `E → E + T`, FOLLOW(E) suit T. Dans `E → T`, FOLLOW(E) suit T                           |
| `F`          | `{$,+}`  | Dans `T → F`, FOLLOW(T) suit F                                                               |

> **Note :** les FOLLOW sont utilisés dans LR(0) pour décider sur quels symboles appliquer une réduction (remplir les colonnes de la table ACTION pour les `reduce`).

---

## 4. Construction de l'automate LR(0)

### Concepts clés

Avant de construire les états, rappelons deux opérations fondamentales :

- **Item LR(0) :** une règle avec un **point `•`** indiquant la position d'avancement du parseur.  
  Ex : `E → E • + T` signifie "j'ai reconnu `E`, j'attends `+` puis `T`".

- **closure(I) :** si un item `A → α • B β` est dans I (le point est juste avant le non-terminal `B`), alors on ajoute **tous les items** `B → • γ` à I (pour chaque production de B). On répète jusqu'à stabilisation.

- **goto(I, X) :** depuis l'état I, on avance le point sur le symbole `X` pour tous les items concernés, puis on applique closure.

---

### État I₀ — État initial

On part de l'item noyau `E' → • E`, puis on applique la fermeture.

```
Noyau :  E' → • E

closure :
  • E apparaît → on ajoute toutes les règles de E
  • T apparaît → on ajoute toutes les règles de T
  • F apparaît → on ajoute toutes les règles de F
```

**I₀ :**
```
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

On avance le point dans `F → • id` sur le symbole `id`.

```
F → id •
```

> Le point est en fin de règle : c'est un **item complet**. Le parseur devra réduire par la règle `F → id`.

---

### État I₂ — après lecture de `E`

On avance le point dans `E' → • E` et `E → • E + T` sur le symbole `E`.

```
E' → E •
E  → E • + T
```

> `E' → E •` est un item complet correspondant à **l'acceptation**.  
> `E → E • + T` attend encore le symbole `+`.

**Transitions depuis I₂ :**

| Symbole lu | goto vers |
|:----------:|:---------:|
| `+`        | **I₅**    |

---

### État I₃ — après lecture de `T`

On avance le point dans `E → • T` sur `T`.

```
E → T •
```

> Item complet → réduction par `E → T`.

---

### État I₄ — après lecture de `F`

On avance le point dans `T → • F` sur `F`.

```
T → F •
```

> Item complet → réduction par `T → F`.

---

### État I₅ — après lecture de `+` depuis I₂

On avance le point dans `E → E • + T` sur `+`, puis on applique closure.

```
Noyau :  E → E + • T

closure :
  • T apparaît → on ajoute les règles de T
  • F apparaît → on ajoute les règles de F
```

**I₅ :**
```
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

On avance le point dans `E → E + • T` sur `T`.

```
E → E + T •
```

> Item complet → réduction par `E → E + T`.

---

### Résumé de l'automate (diagramme des transitions)

```
        id          F       T       E
  I₀ ────────► I₁  ──► I₄  ──► I₃  ──► I₂
   │                              │         │
   │ (via closure)                │+        │+
   └──────────────────────────────▼─────────▼
                                  I₅
                             id /  \ T
                               I₁   I₆
                               │
                            F (via I₄)
```

---

## 5. Table d'analyse LR(0)

La table se compose de deux sous-tables :

- **ACTION** (colonnes = terminaux + `$`) : indique `shift n` (lire le prochain token et aller en état n), `reduce r` (réduire par la règle r), ou `acc` (accepter).
- **GOTO** (colonnes = non-terminaux) : indique l'état suivant après une réduction.

**Convention :** `s n` = shift vers état n | `r k` = reduce par règle k | `acc` = acceptation

### Table ACTION

| État | `id` | `+`  | `$`  |
|:----:|:----:|:----:|:----:|
|  0   |  s1  |      |      |
|  1   |  r4  |  r4  |  r4  |
|  2   |      |  s5  | acc  |
|  3   |  r2  |  r2  |  r2  |
|  4   |  r3  |  r3  |  r3  |
|  5   |  s1  |      |      |
|  6   |  r1  |  r1  |  r1  |

> **Règles rappelées :**
> - r1 : `E → E + T`
> - r2 : `E → T`
> - r3 : `T → F`
> - r4 : `F → id`

### Table GOTO

| État | `E` | `T` | `F` |
|:----:|:---:|:---:|:---:|
|  0   |  2  |  3  |  4  |
|  5   |     |  6  |  4  |

---

## 6. Déroulement du parsing de `id + id $`

Le parseur maintient une **pile d'états** et consomme les tokens un à un.

| Étape | Pile         | Entrée restante | Action                                 |
|:-----:|:-------------|:----------------|:---------------------------------------|
|  1    | `[0]`        | `id+id$`     | ACTION[0,id] = **s1**→shift        |
|  2    | `[0,1]`     | `+id$`        | ACTION[1,+] = **r4**(F→id)        |
|  3    | `[0,4]`     | `+id$`        | ACTION[4,+] = **r3**(T→F)         |
|  4    | `[0,3]`     | `+id$`        | ACTION[3,+] = **r2**(E→T)         |
|  5    | `[0,2]`     | `+id$`        | ACTION[2,+] = **s5**→shift        |
|  6    | `[0,2,5]`  | `id$`          | ACTION[5,id] = **s1**→shift        |
|  7    | `[0,2,5,1]` | `$`           | ACTION[1,$] = **r4** (F→id)        |
|  8    | `[0,2,5,4]` | `$`           | ACTION[4,$] = **r3**(T→F)         |
|  9    | `[0,2,5,6]` | `$`           | ACTION[6,$] = **r1**(E→E+T)     |
| 10    | `[0,2]`     | `$`             | ACTION[2,$] = **acc**              |

### Détail des réductions (comment la pile évolue)

Lors d'une réduction par une règle de longueur `n`, on **dépile `n` états**, puis on consulte GOTO[état_sommet, LHS] pour pousser le nouvel état.

- **Étape 2** : `F→id` (longueur 1) → dépile 1 état → sommet = 0 → GOTO[0, F] = **4** → pile `[0,4]`
- **Étape 3** : `T→F` (longueur 1) → dépile 1 → sommet = 0 → GOTO[0, T] = **3** → pile `[0,3]`
- **Étape 4** : `E→T` (longueur 1) → dépile 1 → sommet = 0 → GOTO[0, E] = **2** → pile `[0,2]`
- **Étape 7** : `F→id` (longueur 1) → dépile 1 → sommet = 5 → GOTO[5, F] = **4** → pile `[0,2,5,4]`
- **Étape 8** : `T→F` (longueur 1) → dépile 1 → sommet = 5 → GOTO[5, T] = **6** → pile `[0,2,5,6]`
- **Étape 9** : `E→E+T` (longueur 3) → dépile 3 → sommet = 0 → GOTO[0, E] = **2** → pile `[0,2]`

---

## 7. Conclusion et points à retenir

| Concept      | Rôle dans LR(0)                                                              |
|:-------------|:-----------------------------------------------------------------------------|
| **Item LR(0)** | Règle avec un `•` indiquant l'avancement dans la reconnaissance            |
| **closure**  | Complète un état avec tous les items dérivables depuis un non-terminal       |
| **goto**     | Calcule l'état suivant en avançant le `•` sur un symbole donné              |
| **FIRST**    | Aide à comprendre quels tokens démarrent une dérivation                      |
| **FOLLOW**   | Détermine sur quels tokens une réduction peut s'appliquer                   |
| **shift**    | Lire le prochain token et empiler le nouvel état                             |
| **reduce**   | Dépiler `|rhs|` états et transiter via GOTO sur le LHS de la règle          |
| **accept**   | Atteint quand l'item `E'→E•` est actif et que l'entrée est épuisée (`$`) |

> **Limites de LR(0) :** cette méthode est la plus simple mais aussi la plus restrictive. Un conflit shift/reduce ou reduce/reduce signifie que la grammaire n'est pas LR(0). Dans ce cas, on peut passer à **SLR(1)** (utilise FOLLOW), **LALR(1)** ou **LR(1)** pour des grammaires plus complexes.