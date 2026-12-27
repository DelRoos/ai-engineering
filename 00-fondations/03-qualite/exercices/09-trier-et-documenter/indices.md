# Indices — Trier et documenter

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

- **Exemples** : doctest compare deux textes. `Expected` vient de la docstring, `Got` vient du code. Lequel des deux respecte la règle « toujours deux chiffres pour les secondes » ?
- **Test long** : un marqueur est une étiquette. Où l'écris-tu, et comment pytest apprend-il qu'elle existe ?
- **Bug connu** : quel marqueur saute le test ? Lequel le lance et attend un échec ? Un seul des deux peut te prévenir d'une réparation.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans la docstring de `format_duration`, change seulement la réponse attendue. Garde les guillemets simples.
2. Dans celle de `parse_duration`, laisse une ligne vide après la phrase. Écris ensuite trois chevrons, un espace et l'appel. Mets la réponse juste en dessous, avec le même retrait. Le résultat est un nombre : pas de guillemets.
3. Crée le dossier avec `mkdir`, puis déplace le fichier avec `mv`. Il ne doit rester aucune copie à côté de `duration.py`.
4. Dans la sortie de `--durations=5`, lis le nom du test sur la ligne `call` la plus longue. Pose `slow` sur la ligne juste au-dessus de son `def`.
5. Dans `pytest.toml`, il faut une section et une liste de marqueurs, comme en leçon 2.5.
6. Pour le bug connu, donne deux réglages au marqueur : la raison, et celui qui rend rouge une réussite inattendue.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme de chaque morceau. Remplace les `…` :

```text
    >>> parse_duration("…")
    …
```

```toml
[…]
markers = [
    "…: …",
]
```

```python
@pytest.mark.…
def …


@pytest.mark.xfail(reason="…", strict=…)
def …
```

</details>

<details>
<summary>« pytest ne connaît pas le marqueur » alors que tu l'as déclaré ?</summary>

Lance `python -m pytest` dans `starter/` et cherche la ligne `configfile: pytest.toml`.

- Elle manque : le fichier est mal nommé, ou il n'est pas à côté de `duration.py`.
- Elle est là : vérifie la ligne `[pytest]`, puis compare le nom dans `markers` et le nom au-dessus du test, lettre par lettre.

</details>

<details>
<summary>Tu lis « import file mismatch » ?</summary>

`test_duration.py` existe à deux endroits : dans `tests/` et à côté de `duration.py`. Garde celui de `tests/`, supprime l'autre dans VS Code, puis relance.

</details>
