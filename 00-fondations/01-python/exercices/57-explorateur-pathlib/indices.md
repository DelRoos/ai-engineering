# Indices — Explorateur de rapports avec pathlib

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. `Path(root_dir).rglob("*.txt")` parcourt aussi les sous-dossiers.
2. Filtre avec `if path.is_file():` pour ignorer un éventuel dossier dont le nom finirait par `.txt`.
3. `path.stem` donne le nom du fichier sans son extension.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `merge_txt_files`, crée le dossier parent avant d'écrire avec `.parent.mkdir(parents=True, exist_ok=True)`, puis utilise `.write_text(..., encoding="utf-8")`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour gérer le cas où aucun fichier `.txt` n'est non vide, joins les morceaux avec `"\n"` et ajoute `"\n"` uniquement si la liste des morceaux n'est pas vide (sinon `""`).

</details>

<details>
<summary>Une erreur FileNotFoundError sur output_file ?</summary>

Vérifie que tu appelles bien `out_path.parent.mkdir(parents=True, exist_ok=True)` **avant** `out_path.write_text(...)`.

</details>
