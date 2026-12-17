# Indices — Entrepôt de mangues : math, random et statistics

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Arrondir vers le haut ou vers le bas</summary>

La fonction intégrée `round()` arrondit au plus proche, ce qui peut laisser des fruits sans caisse. Utilise `math.ceil()` pour le nombre minimal de caisses nécessaires et `math.floor()` pour compter uniquement les caisses pleines.

</details>

<details>
<summary>Indice 2 — Tirage reproductible sans modifier la liste</summary>

Appelle `random.seed(seed)` juste avant `random.sample(crates, k=sample_size)`. Contrairement à `random.shuffle()`, `random.sample()` renvoie une nouvelle liste et laisse `crates` intacte.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec stdev() sur un seul élément</summary>

`statistics.stdev()` divise par `N - 1` et lève `StatisticsError` s'il y a moins de deux éléments. Vérifie `len(amounts) >= 2` avant de l'appeler, et renvoie `None` pour `"stdev"` quand il n'y a qu'une seule valeur.

</details>
