# Indices — Tester les refus de la caisse d'entraide

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un refus est une erreur attendue. Quel outil de pytest fait réussir un test seulement si une erreur précise est levée ?

Regarde ensuite les deux messages de `ValueError` dans l'énoncé. Quels mots se trouvent dans l'un, mais pas dans l'autre ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque test :

1. Crée une caisse : un dictionnaire avec un solde et une liste de retraits.
2. Choisis un montant qui enfreint une seule règle. Pour le refus faute d'argent, prends un multiple de 500.
3. Ouvre un bloc qui annonce le type d'erreur du tableau. Pour les deux refus de montant, ajoute la raison attendue.
4. Dans ce bloc, écris seulement l'appel à `withdraw`.
5. Pour le dernier test, sors du bloc, puis compare le solde et la liste aux valeurs de départ.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme d'un test qui vérifie le type et la raison. Remplace chaque `...` :

```python
fund = {"balance": ..., "withdrawals": ...}
with pytest.raises(..., match="..."):
    withdraw(fund, ...)
```

Pour le dernier test, il faut deux `assert` de plus, alignés sur `with` : un pour `fund["balance"]`, un pour `fund["withdrawals"]`.

</details>

<details>
<summary>Tu lis « reste vert alors que le refus arrive avec le message d'un autre refus » ?</summary>

Ton test vérifie le type, mais pas la vraie raison. Les deux messages de `ValueError` commencent par les mêmes mots, et finissent tous deux par `0 FCFA`. Choisis un morceau du milieu, propre à un seul message.

</details>

<details>
<summary>Tu lis « reste vert alors que le solde baisse malgré le refus » ?</summary>

Vérifie deux choses.

- Tes `assert` sont-ils **après** le bloc `with` ? Dans le bloc, les lignes placées après l'erreur ne sont jamais lues.
- As-tu écrit `before = fund` ? Ce n'est pas une copie : les deux noms désignent le même dictionnaire, donc ils sont toujours égaux. Compare plutôt avec les valeurs de départ, écrites à la main.

</details>
