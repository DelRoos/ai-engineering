# Indices — Annoter un profil d'agriculteur

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`list(crops)` crée une copie de la liste pour éviter qu'une modification extérieure n'altère la fiche enregistrée.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `build_farmer_profile` : renvoie un dictionnaire avec les clés `"name"`, `"crops"` (`list(crops)`) et `"phone"`.
2. `summarize_harvests` : parcours `harvests.items()`, vérifie que la liste n'est pas vide et qu'aucun élément n'est `< 0`, puis stocke `round(sum(weights), 2)`.
3. `find_farmer_phone` : parcours `profiles`, compare `profile.get("name")` à `target_name.strip()`, et renvoie `phone` si `isinstance(phone, str)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
resultat: dict[str, float] = {}
for culture, liste_poids in harvests.items():
    if not liste_poids:
        raise ValueError("Liste vide.")
    # vérifie les poids négatifs puis calcule round(sum(liste_poids), 2)
```

</details>

<details>
<summary>Erreur sur la modification de la liste crops d'origine ?</summary>

Si tu écris `"crops": crops` au lieu de `"crops": list(crops)`, ajouter un élément à `crops` après l'appel modifiera aussi le dictionnaire renvoyé.

</details>
