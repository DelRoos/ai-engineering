# Indices — Bilan : le test d'abord

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dessine deux lignes sur ton papier. Sur la première, place les distances, de 0 à un peu plus de 15 000 mètres. Sur la seconde, place les heures, de 0 à 23.

Trace un trait à chaque endroit où la réponse change. Sur la ligne des distances, le prix change aussi à chaque nouveau kilomètre : un seul de ces traits suffit. Quels sont les deux nombres entiers qui touchent chaque trait ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Avance dans cet ordre, avec un tour complet à chaque fois :

1. Une course de jour, loin des bords.
2. Une course qui tombe juste sur un nombre entier de kilomètres, puis la même avec un mètre de plus. Les deux prix sont différents.
3. Une course de nuit, le soir. Puis une course de nuit, le matin tôt : l'heure est alors un petit nombre.
4. Les heures voisines du début et de la fin de la nuit.
5. La plus petite et la plus grande distance acceptées.
6. Les deux distances refusées les plus proches, avec `pytest.raises`.

Dans tous les tests d'heure, garde la même distance. Dans tous les tests de distance, garde la même heure de jour. Si un test échoue, tu sais alors quelle partie de la règle est en cause.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme des deux sortes de tests, avec des trous :

```python
def test_…():
    assert compute_fare(…, …) == …


def test_…():
    with pytest.raises(…):
        compute_fare(…, …)
```

Pour `ride.py`, quatre étapes dans cet ordre :

- refuser la distance si elle est trop petite **ou** trop grande ;
- compter les kilomètres entamés. Dans `fees.py`, tu ajoutais 999 avant de diviser par 1 000 avec `//`, pour arrondir au-dessus. Le même geste marche ici ;
- calculer le prix de jour ;
- ajouter le supplément si c'est la nuit. Aucune heure n'est à la fois après 22 h et avant 5 h : faut-il relier les deux conditions avec `and` ou avec `or` ?

</details>

<details>
<summary>Le contrôle dit « TES TESTS », mais tout est vert chez toi ?</summary>

Tes tests réussissent avec ton code, mais ils ne verraient pas une erreur à l'endroit indiqué. Il manque souvent un voisin de bord. Par exemple, un test à minuit ne dit rien sur l'heure exacte où la nuit commence.

Si le message dit qu'un test échoue sur un `ride.py` juste, ton résultat attendu est faux. Et si ton test est vert chez toi, ton code contient la même erreur. Refais le calcul avec la règle, puis corrige les deux.

</details>

<details>
<summary>Le contrôle dit « TON CODE », mais tous tes tests sont verts ?</summary>

Ton code est faux pour une course que tu n'as pas testée. Ne corrige pas tout de suite. Choisis un cas du même genre, calcule son prix à la main, écris le test et regarde-le échouer. Corrige ensuite `ride.py`.

</details>
