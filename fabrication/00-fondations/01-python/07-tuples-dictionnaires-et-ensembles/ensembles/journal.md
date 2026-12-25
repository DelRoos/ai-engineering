# Journal de production — 0.1/ensembles

## Plan

- **Décisions** :
  - Sujet centré sur la création (`{...}`, `set()`, piège `{}`), la suppression des doublons, l'absence d'ordre/indices, le test d'appartenance rapide `in`, la modification (`add`, `remove`, `discard`, `clear`) et la hachabilité.
  - Les opérations mathématiques (`|`, `&`, `-`, `^`) sont laissées à la leçon suivante `0.1/operations-ensembles`.
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (Dakar) avec produits et moyens de paiement.
- **Écarté** : `frozenset`, `pop()`, opérations ensemblistes (traitées ailleurs ou non prioritaires à ce stade).
- **Doutes** : aucun.

## Rédaction

- **Structure** : 4 sous-sections progressives (`###`), analogie du tampon de pointage avec sa limite (ordre papier vs ensemble Python), schéma SVG (`viewBox="0 0 360 270"`, texte >= 14 px), 3 exemples exécutables dont 1 exemple d'erreur volontaire, 2 erreurs fréquentes, 2 mini-exercices avec solutions, « À retenir ».

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour éliminer les répétitions et tester une présence rapidement, Python propose un autre conteneur : un **ensemble** (*set*) » | f1 |
| « Tu peux créer un ensemble de deux façons » | f2 |
| « Quand tu connais déjà les valeurs, tu les places entre accolades… » | f2 |
| « Quand tu pars d'une collection existante, tu appelles la fonction `set()` avec un itérable » | f7 |
| « Pour créer un ensemble vide, tu dois écrire `set()` » | f2 |
| « Si tu écris `{}` avec des accolades vides, Python crée un dictionnaire vide » | f2 |
| « Il calcule d'abord une empreinte numérique fixe à partir de cet élément : sa **valeur de hachage** (*hash value*) » | f12 |
| « Cette empreinte sert d'adresse interne pour ranger l'élément » | f13 |
| « Python voit que la case est déjà occupée et ignore le doublon » | f1 |
| « l'ensemble ne mémorise ni leur position ni leur ordre d'arrivée » | f5 |
| « Dans un ensemble Python, l'ordre d'affichage peut changer d'une exécution à l'autre » | f3 |
| « tu ne peux pas lire un élément par sa position avec `[0]` ni découper avec un slicing » | f5 |
| « tu peux compter les éléments avec `len()`, parcourir l'ensemble avec `for`, et surtout tester l'appartenance avec `in` » | f5 |
| « Grâce à l'empreinte numérique, le test `in` saute directement au bon emplacement » | f4, f13 |
| « Sur une grande collection, ce test reste très rapide » | f4 |
| « Un ensemble est un objet modifiable : tu peux ajouter ou retirer des valeurs après sa création » | f6 |
| « Pour ajouter un élément, tu utilises la méthode `add()` » | f8 |
| « Python offre deux méthodes proches : `remove()` et `discard()` » | f9, f10 |
| « La méthode `remove()` supprime l'élément, mais lève une `KeyError` s'il n'existe pas dans l'ensemble » | f9 |
| « La méthode `discard()` supprime l'élément s'il est là, et ne fait rien s'il est absent » | f10 |
| « Enfin, la méthode `clear()` vide entièrement l'ensemble » | f11 |
| « Python exige que cette empreinte ne change jamais tant que l'objet existe » | f12 |
| « Un objet qui respecte cette règle et qui sait se comparer à d'autres est dit **hachable** (*hashable*) » | f12 |
| « Les types immuables courants (`int`, `float`, `str`, `bool`) sont hachables » | f14 |
| « une liste ou un dictionnaire peuvent être modifiés sur place : leur valeur change, donc ils ne sont pas hachables » | f14 |
| « Un tuple est immuable, mais il n'est hachable que si tous ses propres éléments sont hachables » | f14 |
| « Cette même règle s'applique aux clés d'un dictionnaire » | f13 |
