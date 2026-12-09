# Indices — Mettre à jour la file des commandes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Les listes Python possèdent des méthodes intégrées pour modifier leur contenu sur place : `insert(indice, valeur)` pour insérer à une position précise, `pop(indice)` pour retirer et récupérer un élément, et `remove(valeur)` pour supprimer une valeur.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `add_urgent_order`, vérifie `if not client:` puis appelle `queue.insert(0, client)`.
2. Dans `serve_next`, vérifie `if not queue:` puis renvoie `queue.pop(0)`.
3. Dans `cancel_order`, teste `if client in queue:` avant d'appeler `queue.remove(client)`, afin d'éviter une erreur `ValueError` si le client est absent.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if client not in queue:
    return False
queue.remove(...)
return True
```

</details>

<details>
<summary>Tu obtiens ValueError: list.remove(x): x not in list ?</summary>

La méthode `remove` lève une exception si l'élément n'est pas dans la liste. Utilise `if client in queue:` avant d'appeler `queue.remove(client)`.

</details>
