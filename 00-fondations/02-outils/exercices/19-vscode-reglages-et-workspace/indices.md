# Indices — Réglages VS Code et espace de travail

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise `json.loads` dans un bloc `try ... except json.JSONDecodeError as exc:` et lève `ValueError(...) from exc` si le texte est invalide. Vérifie aussi `isinstance(data, dict)` avant de lire les clés.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `resolve_python_formatting`, crée un tuple ordonné des 4 couches : `(user_cfg, workspace_cfg, user_py, workspace_py)`. En parcourant ce tuple dans l'ordre, chaque couche qui contient `"editor.defaultFormatter"` ou `"editor.formatOnSave"` écrase la valeur précédente.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `build_workspace_configs`, commence la liste des recommandations avec `["ms-python.python", "charliermarsh.ruff"]`, puis ajoute chaque extension supplémentaire si elle n'est pas déjà dans la liste (`if ext_clean not in recommendations:`). Formate ensuite avec `json.dumps(obj, indent=4, ensure_ascii=False)`.

</details>

<details>
<summary>Attention à bool qui hérite de int en Python !</summary>

En Python, `isinstance(True, int)` renvoie `True` (car `bool` est une sous-classe de `int`). Pense à rejeter explicitement `isinstance(tab_size, bool)` lors de la validation de `tab_size`.

</details>
