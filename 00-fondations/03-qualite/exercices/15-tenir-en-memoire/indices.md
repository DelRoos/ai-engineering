# Indices — Tenir en mémoire

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Suis un seul relevé dans le programme, de la lecture jusqu'au résultat. Dans combien de listes est-il rangé ?

Pose-toi ensuite cette question pour chaque fonction : quand je passe au relevé suivant, de quoi ai-je encore besoin ? Pour un total, il ne faut pas tous les nombres.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Avance fonction par fonction, et relance `measure.py` à chaque fois :

1. **`read_readings`** : transforme-la en générateur. Elle donne chaque relevé valable avec `yield`, au lieu de l'ajouter à une liste.
2. **`total_by_station`** : garde un seul nombre par station, et augmente-le à chaque relevé.
3. **`wettest_day`** : garde seulement le meilleur jour vu jusqu'ici. Compare chaque nouveau relevé à lui.

Dans `read_readings`, la boucle doit rester **dans** le bloc `with` : le fichier est lu pendant qu'elle tourne.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme des trois boucles. Remplace chaque `…` :

```python
# read_readings
for row in …:
    if …:
        …
        yield …

# total_by_station
totals = {}
for reading in …:
    totals[…] = totals.get(…, …) + …

# wettest_day
best = None
for reading in …:
    if … and (best is None or …):
        best = …
```

</details>

<details>
<summary>Tu as mis <code>yield</code>, et le pic grandit encore ?</summary>

Quelque chose garde encore les valeurs. Cherche `list(…)`, `sorted(…)`, `.append(…)`, `read()` et `readlines()`, dans **toutes** les fonctions. Une liste de nombres par station grandit aussi avec le fichier.

La photo de la leçon 4.3, `take_snapshot()`, peut te montrer la ligne. Prends-la juste avant le `return` de la fonction.

</details>

<details>
<summary>Tous tes totaux sont vides, et tu découpes les lignes avec <code>split</code> ?</summary>

Le dernier morceau contient encore le retour à la ligne : `"12\n"`. Ce texte n'est pas fait seulement de chiffres. Nettoie la ligne avec `.strip()` avant de la découper.

</details>

<details>
<summary>Tu lis <code>StopIteration</code> avec un fichier vide ?</summary>

`next(file)` réclame une ligne, et il n'y en a pas. Donne-lui une valeur de secours : `next(file, None)`.

</details>

<details>
<summary>Tu as changé le code avant de le mesurer ?</summary>

Mets ta version à l'abri, puis reprends celle de départ. Dans le dossier `starter/`, si tu n'as pas encore fait de commit sur ce fichier :

```bash
cp rain_report.py my_report.py
git restore rain_report.py
python measure.py
mv my_report.py rain_report.py
```

La dernière commande remet ta version en place.

</details>
