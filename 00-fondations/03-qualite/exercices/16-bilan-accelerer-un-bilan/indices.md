# Indices — Bilan : accélérer un bilan

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Imagine Mujinga qui prépare le rapport à la main, avec le cahier des ventes. Pour chaque vendeur, combien de fois ouvre-t-elle le cahier depuis le début ? Pour quoi faire à chaque fois ?

Regarde ensuite chaque ligne de la boucle de `build_report`. Sa valeur change-t-elle d'un vendeur à l'autre ? Entre aussi dans les fonctions appelées : une lecture peut s'y cacher.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Trois changements, dans cet ordre. Relance les tests et `count_work.py` après chacun.

1. **Les lectures.** Lis chaque fichier une fois, au début de `build_report`. Donne ensuite aux fonctions la liste des ventes, à la place du chemin.
2. **La moyenne.** Elle est la même pour tous les vendeurs. Calcule-la avant la boucle. Pense au marché sans vendeur inscrit : la boucle ne tournait pas, mais ton calcul, lui, est lancé.
3. **Les boucles imbriquées.** Pour chaque vendeur, le programme parcourt toutes les ventes. Range plutôt les ventes par vendeur, en un seul passage. Chaque vendeur ne regarde alors que les siennes.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Un dictionnaire associe chaque vendeur à la liste de ses ventes. Remplace chaque `…` :

```python
groups = {}
for sale in …:
    groups.setdefault(…, []).append(…)
```

Dans la boucle des vendeurs, prends seulement son groupe :

```python
for vendor in …:
    own_sales = groups.get(…, …)
```

Avec ce petit groupe, calcule le total et le meilleur produit. Pour le produit, un second dictionnaire suffit : la clé est le produit, la valeur est ce qu'il a rapporté. Il garde l'ordre des premières ventes, ce qui aide en cas d'égalité.

</details>

<details>
<summary>Tu lis <code>KeyError</code> avec un code de vendeur ?</summary>

Ce vendeur est inscrit, mais il n'a aucune vente. Il n'a donc pas de clé dans ton dictionnaire. Lis avec `.get(…, …)` et choisis la bonne valeur de secours. Puis vérifie que sa ligne est bien dans le rapport.

</details>

<details>
<summary>Tu lis <code>ZeroDivisionError</code> ?</summary>

Tu as sorti la moyenne de la boucle, et tu as eu raison. Mais sans vendeur inscrit, tu divises maintenant par zéro. Que doit renvoyer `build_report` dans ce cas ? Réponds avant de diviser.

</details>

<details>
<summary>Chaque fichier est lu une fois, et les opérations restent à plus de x 5 ?</summary>

Quelque chose parcourt encore tout le marché pour chaque vendeur. Cherche dans la boucle, et dans les fonctions qu'elle appelle :

- un `for` sur **toutes** les ventes ;
- un `sum(…)` dont le résultat est le même à chaque tour ;
- une recherche dans une liste, avec `in` ou `.index(…)` ;
- un dictionnaire reconstruit à chaque tour.

</details>

<details>
<summary>Un rapport est faux, et tu ne sais plus quel changement l'a cassé ?</summary>

Reprends le programme de départ, si tu n'as pas encore fait de commit sur ce fichier. Dans le dossier `starter/` :

```bash
cp market_report.py my_report.py
git restore market_report.py
python -m pytest
```

Ta version reste dans `my_report.py`. Refais tes changements un par un, avec les tests entre chaque. Si une règle n'est pas testée, ajoute d'abord son test.

</details>

<details>
<summary>Ta réponse à la partie 4 est refusée ?</summary>

`usec` veut dire microseconde, et `nsec` nanoseconde. Il faut 1 000 nanosecondes pour une microseconde, et 1 000 microsecondes pour une milliseconde. Mets les deux durées en microsecondes avant de les soustraire.

</details>
