# Indices — Colis de gare et méthodes spéciales

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `__repr__`, utilise `!r` dans la f-string : `f"Parcel({self.city!r}, {self.fee!r})"`. Cela conserve automatiquement les guillemets autour du nom de la ville.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `__eq__`, ne fais jamais `return False` si `other` n'est pas un `Parcel` : renvoie `NotImplemented` (sans `raise`, c'est un singleton à renvoyer avec `return`).

</details>

<details>
<summary>Indice 3 — Erreur fréquente dans __str__</summary>

Ne confonds pas `print(...)` et `return ...` dans `__str__` et `__repr__` : ces méthodes doivent toujours renvoyer une chaîne (`str`), jamais afficher directement avec `print()`.

</details>
