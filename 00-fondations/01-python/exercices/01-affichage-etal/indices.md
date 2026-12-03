# Indices — L'affiche de l'étal de Fatou

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Tu dois fabriquer un texte (`str`) en combinant des morceaux fixes (`"Produit : "`, `" FCFA | Stock : "`) avec les trois variables reçues en paramètres, puis le renvoyer avec `return`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Construis une première variable texte pour la ligne du produit.
2. Construis une deuxième variable texte pour la ligne du prix et du stock.
3. Assemble les deux lignes en plaçant `"\n"` entre elles, puis renvoie le résultat.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Tu peux utiliser une f-string (ou `str(...)` avec `+`) pour insérer les variables dans chaque ligne :

```python
ligne_produit = f"Produit : {product}"
```

Fais pareil pour la deuxième ligne avec `price_fcfa` et `quantity`, puis renvoie les deux lignes reliées par `"\n"`.

</details>

<details>
<summary>Le test dit que ta fonction a renvoyé <code>None</code> ?</summary>

Tu as probablement écrit `print(...)` au lieu de `return ...`. `print()` affiche à l'écran mais renvoie toujours `None` : les tests automatiques ne peuvent alors pas lire ton résultat.

</details>
