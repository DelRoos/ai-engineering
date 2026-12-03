# Indices — La vérification de ton installation

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Des pistes fonction par fonction</summary>

- En Python, on peut comparer directement deux tuples de nombres avec `>=`.
- Pour `missing_tools`, parcours `required_tools`, garde ceux qui ne sont pas dans `available_tools`, puis trie avec `sorted(...)`.
- Avec `pathlib.Path`, on joint un dossier et un chemin relatif avec `/` (`repo_root / chemin`) et on teste son existence avec `.exists()`.
- Pour `extract_error_type`, découpe le texte en lignes avec `.splitlines()`, ignore les lignes vides, prends la dernière (`[-1]`), puis coupe sur `":"`.

</details>

<details>
<summary>Indice 2 — La méthode pour chaque fonction</summary>

1. **`is_python_ready`** : compare `version_info` et `(3, 11)` avec l'opérateur supérieur ou égal.
2. **`missing_tools`** : construis une liste des éléments `tool` de `required_tools` tels que `tool not in available_tools`, puis renvoie `sorted(...)`.
3. **`has_repo_files`** : pour chaque `relative_path` de `expected_files`, si `(repo_root / relative_path).exists()` est faux, renvoie `False`. Après la boucle, renvoie `True`.
4. **`extract_error_type`** : garde les lignes non vides après `.strip()`. Si la liste est vide, fais `raise ValueError("...")`. Sinon, prends `lines[-1].split(":", maxsplit=1)[0].strip()`.

</details>

<details>
<summary>Indice 3 — Squelette partiel (à compléter)</summary>

```python
# Dans missing_tools :
absents = [t for t in required_tools if t not in ...]
return sorted(...)

# Dans extract_error_type :
lignes = [l.strip() for l in traceback_text.splitlines() if l.strip()]
if len(lignes) == 0:
    raise ValueError("...")
derniere = lignes[...]
```

Il te reste à découper `derniere` sur `":"` et renvoyer le premier morceau sans espaces autour.

</details>

<details>
<summary>Le test <code>test_real_pc_environment_is_ready</code> échoue ?</summary>

Ce test vérifie ton propre ordinateur :
- assure-toi que `(.venv)` est bien activé (`source .venv/bin/activate`) ;
- vérifie que `pip install -r outils/requirements.txt` a bien été lancé ;
- vérifie que `git --version` répond dans ton terminal.

</details>
