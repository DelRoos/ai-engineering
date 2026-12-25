# Journal de production — 0.1 / range

## Plan

- **Décisions** : introduire `range` avec 1, 2 et 3 arguments en s'appuyant sur le fil rouge de l'imprimerie de Kossi à Cotonou (numérotation de reçus, jours de cotisation, compte à rebours). Expliquer pourquoi `print(range(1000))` n'affiche pas la liste complète (mémoire constante, calcul à la demande) et montrer la combinaison avec `len()` sur une chaîne.
- **Écarté** : `list(range(...))` et le slicing de `range` (les listes sont enseignées au chapitre 6), ainsi que `enumerate()` (chapitre 6).
- **Doutes** : aucun.

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python règle ce problème avec `range`, un outil conçu pour… » | f1 |
| « Dans Python, **range** est un type de **séquence**… » | f2 |
| « On l'appelle le plus souvent avec un seul nombre entier… » | f3 |
| « Par défaut, `range(stop)` commence à `0` et avance de `1`… » | f3 |
| « Le point essentiel à retenir est que la valeur `stop`… » | f6 |
| « Par exemple, `range(5)` produit exactement `5` valeurs… » | f6 |
| « À chaque tour de boucle, Python calcule le numéro suivant… » | f11 |
| « …alors que `range` peut sauter des nombres ou reculer. » | f6 (controlflow) |
| « Tu peux alors donner deux entiers à `range` : `start`… » | f3 |
| « Le premier nombre `start` est toujours inclus, tandis que… » | f7 |
| « La règle reste identique : la boucle s'arrête dès qu'elle… » | f7 |
| « Tu ajoutes alors un troisième argument : le **pas**… » | f3 |
| « À chaque tour, Python ajoute la valeur de `step`… » | f7 |
| « Avec un pas positif, chaque valeur générée reste… » | f7 |
| « Dès que le calcul atteint ou dépasse `stop`, la suite… » | f7 |
| « Tu peux aussi choisir un pas négatif pour compter… » | f6 (controlflow) |
| « Dans ce cas, le départ `start` doit être plus grand… » | f8 |
| « Avec un pas négatif, chaque valeur générée reste… » | f8 |
| « Python n'affiche pas mille nombres à l'écran… » | f11 (controlflow) |
| « Un objet `range` ne fabrique pas toute la liste… » | f11 (controlflow) |
| « Il garde seulement trois petits entiers… » | f11 |
| « Qu'il représente `10` nombres ou `10 000 000` de nombres… » | f11 |
| « Sur un PC avec 4 Go ou 8 Go de RAM… » | règle de la formation |
| « Tu peux aussi combiner `range` et `len` pour lire… » | f10 |
| « Comme `range(len(texte))` commence à `0` et s'arrête… » | f6, f10 |
| « Les arguments passés à `range` doivent obligatoirement… » | f4 |
| « Si tu donnes un nombre décimal, Python lève une `TypeError`. » | f4 |
| « Avec un pas nul, on resterait bloqué… donc Python lève une `ValueError`. » | f5 |
| « Python ne lève pas d'erreur : il crée une séquence vide… » | f9 |
