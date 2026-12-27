# Indices — Partager un stock entre deux fichiers de tests

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pose-toi deux questions.

- Qu'est-ce qui transforme une fonction ordinaire en fixture ? C'est une seule ligne, et elle a besoin d'un `import`.
- Comment un test dit-il à pytest : « j'ai besoin de ce stock » ? Regarde ce qu'il y a entre ses parenthèses, dans la leçon sur les fixtures.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `conftest.py`, importe pytest et place le décorateur juste au-dessus de `def`.
2. Construis le dictionnaire **dans** la fonction, et renvoie-le.
3. Dans chaque test, écris le nom de la fixture comme paramètre. N'importe rien depuis `conftest.py`.
4. Pour une vente : appelle `remove_boxes`, puis regarde le nombre de boîtes de l'article dans le stock.
5. Pour les dernières boîtes : vends exactement ce que contient le stock du matin pour cet article.
6. Pour le total : additionne les trois nombres à la main. Après une vente, enlève les boîtes vendues.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme d'une fixture et d'un test, avec des trous :

```python
@pytest.…
def pharmacy_stock():
    return {"aspirine": …, …}


def test_…(…):
    remove_boxes(…, "…", …)
    assert …["…"] == …
```

La fixture va dans `conftest.py`, et le test dans `test_remove.py`. Un test sur le total compare `total_boxes(…)` avec ton nombre.

</details>

<details>
<summary>Tu lis <code>fixture 'pharmacy_stock' not found</code> ?</summary>

pytest a cherché ce nom sans le trouver. Vérifie trois choses : le fichier s'appelle exactement `conftest.py`, la ligne du décorateur est là, et le nom est écrit pareil dans la fixture et dans le test.

</details>

<details>
<summary>Un test passe seul, mais échoue avec les autres ?</summary>

Tes tests partagent le même dictionnaire. Deux causes sont probables : il est créé en haut du fichier, en dehors de la fonction, ou le décorateur a un `scope`. Dans les deux cas, Python le fabrique une seule fois. Une vente faite par un test manque alors au suivant.

</details>
