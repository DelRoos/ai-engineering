# Indices — Protocole d'itération pour les colis à Bobo-Dioulasso

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

- Dans `ParcelIterator.__iter__`, il suffit d'écrire `return self`.
- Dans `OrderBook.__init__`, écris `self._orders = list(orders)` pour copier la liste.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `ParcelIterator.__next__` :
1. Teste `if self.current > self.end: raise StopIteration`.
2. Sauvegarde `self.current` dans une variable temporaire.
3. Ajoute `1` à `self.current`, puis renvoie la variable sauvegardée.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
def __iter__(self):
    for item in self._orders:
        texte = item.strip()
        if texte:
            yield texte
```

</details>

<details>
<summary>Le deuxième parcours d'OrderBook renvoie une liste vide ?</summary>

Si tu as écrit `__iter__` qui renvoie `self` et `__next__` sur `OrderBook`, l'objet s'épuise au premier passage. Utilise plutôt `yield` directement dans `__iter__` : chaque `for` ou `list(book)` créera un générateur neuf.

</details>
