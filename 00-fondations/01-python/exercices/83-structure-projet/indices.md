# Indices — Structurer un vrai projet Python

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Créer les dossiers et les fichiers avec pathlib</summary>

Appelle `.mkdir(parents=True, exist_ok=True)` sur `root / "src" / package_name`, `root / "tests"` et `root / "docs"`, puis utilise `.write_text(..., encoding="utf-8")` pour chaque fichier.

</details>

<details>
<summary>Indice 2 — Distinguer dossier et fichier lors de l'audit</summary>

Utilise `.is_dir()` pour `src` et `tests`, et `.is_file()` pour `README.md`, `requirements.txt` et `.gitignore`. Ainsi, un fichier nommé `src` ne sera pas confondu avec un dossier.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur la liste missing</summary>

Trie la liste `missing` par ordre alphabétique (`sorted(...)`) pour obtenir un résultat toujours prévisible : `[".gitignore", "README.md", "requirements.txt", "src", "tests"]`.

</details>
