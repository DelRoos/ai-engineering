# Indices — Préparer un paquet local installable (pyproject.toml)

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Lire du TOML avec la bibliothèque standard</summary>

Depuis Python 3.11, le module `tomllib` est intégré à la bibliothèque standard. Ouvre `pyproject.toml` en lecture binaire (`"rb"`) et passe le fichier à `tomllib.load(fh)` pour obtenir un dictionnaire Python.

</details>

<details>
<summary>Indice 2 — Exclure __pycache__ lors du comptage des fichiers</summary>

Avec `Path.rglob("*.py")`, vérifie que `"__pycache__"` n'est pas dans `p.parts` avant de compter un fichier.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les noms de paquets</summary>

Un nom de distribution sur `pyproject.toml` peut contenir des majuscules, des tirets ou des points (comme `Agri-Tools`), alors que le dossier Python dans `src/` doit utiliser des minuscules et des underscores (`agri_tools`). Réutilise `normalize_package_name` partout pour éviter les écarts.

</details>
