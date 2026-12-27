# Indices — Trouver le coupable

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

**Pour l'enquête.** Mets les options de `cProfile` avant le nom du fichier. La première ligne du tableau trié par `tottime` donne le coupable. Son nom est écrit entre parenthèses, tout à droite.

**Pour la correction.** Prends une seule pesée, et suis la fonction lente avec ton doigt. Combien de fiches de membres faut-il lire pour cette pesée ? Et pour la suivante, où recommence-t-on ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

La fonction lente cherche chaque membre dans une **liste** de fiches, en partant toujours du début. Avec un **dictionnaire**, tu vas droit à la bonne valeur grâce à sa clé (module 0.1, chapitre 7).

1. **Avant** la boucle des pesées, crée un dictionnaire vide. Sa clé sera le code du membre, sa valeur sera la section.
2. Parcours les fiches une seule fois pour le remplir.
3. Dans la boucle des pesées, remplace la recherche par une lecture du dictionnaire. Pense au code qui n'a pas de fiche.

Le calcul du poids net et l'addition ne changent pas.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme du début de la fonction. Remplace chaque `…` :

```python
sections = {}
for … in members:
    if … not in sections:
        sections[…] = …

totals = {}
for … in weighings:
    section = sections.get(…, …)
```

La fin de la boucle reste comme au départ.

</details>

<details>
<summary>Le programme est rapide, mais les poids ont un peu changé ?</summary>

Regarde les membres qui ont deux fiches. Quand tu écris deux fois sous la même clé, la deuxième valeur remplace la première. Or c'est la **première** fiche qui compte. Vérifie que la clé est absente avant d'écrire.

</details>

<details>
<summary>Tu lis une <code>KeyError</code> avec un code de membre ?</summary>

Ce membre n'a pas de fiche. Avec `.get(clé, valeur)`, un dictionnaire renvoie la valeur que tu as choisie quand la clé est absente.

</details>

<details>
<summary>Le total de <code>count_work.py</code> ne baisse pas assez ?</summary>

Une recherche dans une liste se cache peut-être encore dans la boucle des pesées : une boucle, `in`, ou `.index(…)`. Vérifie aussi que ton dictionnaire est rempli **avant** cette boucle, et non à chaque tour.

</details>

<details>
<summary>Tu as corrigé avant de lire le profil ?</summary>

Mets ta version à l'abri, puis reprends celle de départ. Dans le dossier `starter/`, si tu n'as pas encore fait de commit sur ce fichier :

```bash
cp coop_report.py my_report.py
git restore coop_report.py
python -m cProfile -s tottime coop_report.py | head -30
mv my_report.py coop_report.py
```

La dernière commande remet ta version en place.

</details>
