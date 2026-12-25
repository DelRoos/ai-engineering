# Journal de fabrication — `0.1/decimal`

## Plan

- **Décisions** : ancrer la leçon au marché de Sandaga avec Fatou et Ibrahima (frais Mobile Money et ventes en espèces en FCFA, plus un exemple d'export en euros pour illustrer les centimes). Expliquer la cause binaire de `0.1 + 0.2 != 0.3` (IEEE 754 sur 53 bits), le fonctionnement exact de `Decimal` en base 10, le piège de `Decimal(0.1)`, le refus du mélange `Decimal` + `float` (`TypeError`), `.quantize()` avec `ROUND_HALF_EVEN` et `ROUND_HALF_UP`, `InvalidOperation` et le choix pragmatique `int` vs `Decimal`.
- **Écarté** : les contextes avancés (`localcontext()`, `BasicContext`, `ExtendedContext`, signaux `Clamped`/`Subnormal`, `NaN`/`sNaN` détaillés) pour rester concentré sur l'usage monétaire fiable en étape 0.
- **Doutes** : aucun doute technique sur les comportements documentés ; tous les faits s'appuient sur la documentation officielle Python 3 (`floatingpoint.html` et `decimal.html`).

## Rédaction

- **Structure** : problème d'Ibrahima sur les commissions Mobile Money → explication binaire (`float`, base 2, IEEE 754 53 bits) + analogie calculatrice `1/3` → mécanisme `Decimal` (base 10, immuable, zéros significatifs, limite `1/3` à 28 chiffres) → piège `Decimal(0.1)` vs `Decimal("0.1")` + schéma SVG + Exemple 1 → arrondi à virgule fixe avec `.quantize()` (`ROUND_HALF_EVEN` vs `ROUND_HALF_UP`) + Exemple 2 → gestion de `InvalidOperation` + `<Attention>` sur `NaN` → critère de choix `int` (FCFA entiers) vs `Decimal` + Exemple 3 → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir.
- **Écarté** : écriture d'une classe monétaire complète (déjà vue dans les notions d'objets, ici on garde des fonctions simples et lisibles).
- **Doutes** : vérifier le nombre exact de mots, la longueur des phrases (<= 20 mots) et la sortie exacte de chaque bloc Python avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « C'est le module `decimal` et son type **`Decimal`**. » | f5 |
| « Les nombres `float` sont donc enregistrés comme des fractions en base 2. » | f1 |
| « Sur presque toutes les machines, Python utilise la norme **IEEE 754** en double précision sur 53 bits. » | f4 |
| « En base 2, la fraction `1 / 10` (`0,1`) joue le même tour à l'ordinateur. » | f3 |
| « Elle forme une suite binaire infinie qui se répète. » | f3 |
| « Comme la mémoire est limitée à 53 bits, la machine coupe cette suite infinie. » | f2, f4 |
| « Elle stocke en réalité `0,10000000000000000555...` au lieu de `0,1`. » | f2 |
| « Python masque ce détail à l'affichage en montrant `0.1`, mais l'erreur reste en mémoire. » | f2 |
| « Lorsque tu additionnes ou soustrais plusieurs `float`, ces écarts s'accumulent et cassent les tests d'égalité. » | f6 |
| « Un objet **`Decimal`** stocke et calcule les nombres en base 10, exactement comme tu le fais sur papier. » | f5 |
| « Il garde en mémoire un signe, une suite de chiffres et un exposant. » | f9 |
| « Ainsi, `Decimal("0.1")` représente exactement `1 / 10`, sans aucune approximation binaire. » | f5 |
| « Dans ce système, `0.1 + 0.1 + 0.1 - 0.3` vaut exactement zéro. » | f6 |
| « Cette exactitude rend les comparaisons fiables pour la comptabilité et la facturation. » | f6 |
| « Un objet `Decimal` est **immuable** (*immutable*) : une fois créé, sa valeur ne change jamais. » | f9 |
| « De plus, `Decimal` conserve les zéros à droite après la virgule. » | f7 |
| « Par exemple, `Decimal("1.30") + Decimal("1.20")` donne `Decimal("2.50")`, ce qui suit l'affichage monétaire habituel. » | f7 |
| « Python l'arrondit alors à la précision du contexte de calcul, fixée par défaut à 28 chiffres. » | f8 |
| « Tu peux créer un `Decimal` à partir d'un texte (`str`), d'un entier (`int`) ou d'un `float`. » | f10 |
| « Si tu passes un `float` comme `Decimal(0.1)`, Python lit d'abord le `float` binaire déjà approché. » | f11 |
| « Il convertit ensuite cette valeur binaire sans perte vers son équivalent exact en base 10. » | f11 |
| « Python refuse d'additionner ou de multiplier un `Decimal` avec un `float`. » | f12 |
| « Une telle opération lève immédiatement une exception `TypeError`. » | f12 |
| « En revanche, tu peux combiner un `Decimal` avec un entier `int` sans problème. » | f20 |
| « La méthode **`quantize`** sert justement à arrondir un `Decimal` à un format précis. » | f13 |
| « Tu lui passes un modèle `Decimal` qui indique la précision voulue… » | f13 |
| « `ROUND_HALF_EVEN` : c'est le mode par défaut du module `decimal`. » | f14 |
| « En cas d'égalité exacte (comme `2,5`), il arrondit vers le chiffre pair le plus proche (`2`). » | f15 |
| « En cas d'égalité exacte (comme `2,5` ou `1,225`), il arrondit loin de zéro (`3` ou `1,23`). » | f16 |
| « Dans le contexte par défaut de `decimal`, l'erreur **`InvalidOperation`** est piégée et lève une exception. » | f14, f17 |
| « La même exception se déclenche si tu demandes une opération mathématique impossible, comme `Decimal("0") / Decimal("0")`. » | f18 |
| « Sans ce piège, `Decimal` renvoie silencieusement la valeur spéciale `NaN` (*Not a Number*), qui contamine ensuite tous les totaux suivants. » | f17, f19 |
| « **Cause** : Python crée d'abord le `float` `0.1` en base 2, puis le copie tel quel dans `Decimal`. » | f11 |
| « **Cause** : Tu as multiplié un `Decimal` avec un `float`. Python interdit ce mélange pour éviter de réintroduire une erreur binaire. » | f12 |
