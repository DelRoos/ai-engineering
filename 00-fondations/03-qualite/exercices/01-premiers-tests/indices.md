# Indices — Écrire tes premiers tests

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un test pose une question au code : « Pour ces membres et cette cotisation, la somme remise est-elle bien celle-ci ? »

Il te faut donc trois choses : deux nombres à donner à la fonction, un appel, et un résultat attendu. Ce résultat vient de ta feuille, jamais du programme.

Relis l'exemple 2 de la leçon « Ton premier test avec pytest ». Ton test a la même forme, avec une autre fonction.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque test :

1. Multiplie le nombre de membres par la cotisation : tu as la cagnotte.
2. Cherche son cas dans la règle. Est-elle inférieure à 20 000 FCFA ? Sinon, 2 % de la cagnotte dépassent-ils 5 000 FCFA ?
3. Enlève la bonne retenue. Note la somme remise.
4. Dans le test, appelle la fonction avec les deux nombres, dans l'ordre : membres, puis cotisation.
5. Compare le résultat à la somme notée, avec `assert` et `==`.

Écris la somme elle-même dans le test, pas la formule. Un test qui refait le calcul du code peut refaire la même erreur.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

L'import a la même forme que dans la leçon : `from <fichier sans .py> import <fonction>`.

Voici le squelette d'un test. Remplace chaque `…` :

```python
def test_usual_payout():
    # Préparer
    members = …
    contribution = …

    # Agir
    payout = …

    # Vérifier
    assert payout == …
```

Pour `test_fee_cap`, 2 % de la cagnotte font plus de 5 000 FCFA. La retenue s'arrête donc à 5 000. Enlève 5 000 de la cagnotte, et non les 2 %.

</details>

<details>
<summary>Tu lis NameError: name 'compute_payout' is not defined ?</summary>

Python ne connaît pas encore la fonction. La ligne d'import manque en haut de `test_tontine.py`, ou elle est encore dans un commentaire, derrière un `#`.

Tu lis plutôt `ModuleNotFoundError` ? Vérifie le nom écrit après `from`, sans `.py`. Vérifie aussi avec `pwd` que tu es bien dans `starter/`.

</details>
