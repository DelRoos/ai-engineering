# Indices — Bilan : tester et corriger les frais d'un collègue

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dessine une ligne avec les montants, de 0 à 450 000 FCFA. Trace un trait à chaque endroit où la règle change de réponse : refus, forfait, 1,5 %, refus. Quels sont les deux montants entiers qui touchent chaque trait ?

Le mot « inclus » te dit de quel côté du trait se trouve le nombre écrit dans la règle.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Pour calculer 1,5 % à la main : prends 1 % du montant (divise par 100), puis ajoute la moitié de ce résultat. S'il reste une virgule, monte au franc suivant.
2. Si tu dépasses 3 000, les frais attendus sont 3 000.
3. Mets les montants acceptés dans un premier tableau `parametrize`, avec deux noms : le montant et les frais attendus.
4. Mets les montants refusés dans un second tableau, avec un seul nom. La vérification est différente : il faut `pytest.raises`.
5. Lance les tests et classe les échecs. Quels cas rouges touchent un bord ? Quels cas rouges sont de grands montants ?
6. Dans `fees.py`, cherche la ligne qui décide pour chaque groupe. Relis la phrase de la règle, puis la ligne de code.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme des deux tests, avec des trous :

```python
@pytest.mark.parametrize(
    "amount, expected",
    [
        pytest.param(…, …, id="…"),
        …
    ],
)
def test_fee(…, …):
    assert … == …


@pytest.mark.parametrize("amount", […, …])
def test_amount_out_of_limits(…):
    with pytest.raises(…, match="…"):
        …
```

Pour `fees.py` :

- premier bug : regarde le signe de comparaison du second `if`. Que répond-il pour le dernier montant au forfait ?
- second bug : une des constantes en haut du fichier n'est utilisée nulle part. Le cours prend le plus grand de deux nombres avec `max`, pour le minimum de frais. Ici, il te faut le plus petit de deux nombres : c'est le rôle de `min`.

</details>

<details>
<summary>Tous tes tests sont verts dès le premier lancement ?</summary>

Tes montants évitent les deux bugs, ou tes résultats attendus viennent de `fees.py`. Vérifie que tu as les deux voisins du bord entre forfait et 1,5 %. Il te faut aussi un montant où 1,5 % dépasse 3 000 FCFA. Recalcule chaque résultat avec la règle.

</details>

<details>
<summary>Le contrôle dit qu'un test échoue « sur un code juste » ?</summary>

Le contrôle remplace `fees.py` par une version sans bug. Si ton test échoue avec elle, le résultat attendu est faux, ou le montant est du mauvais côté d'un bord. Regarde le nombre obtenu dans le message, puis refais le calcul à la main, sans oublier l'arrondi au franc supérieur.

</details>
