# Indices — Organiser des dossiers avec os et shutil

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `organize_by_extension`, construis le chemin complet avec `os.path.join(source_dir, name)` avant de tester `os.path.isfile(...)`.
2. Passe l'extension en minuscules avec `.lower()` pour gérer `.CSV` comme `.csv`.
3. Dans `archive_and_clean`, `shutil.copytree` échoue si `backup_dir` existe déjà : supprime-le d'abord si besoin.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour compter tous les fichiers dans `backup_dir` et ses sous-dossiers, parcours `os.walk(backup_dir)` et additionne `len(files)` à chaque étape, puis appelle `shutil.rmtree(folder)` à la fin.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `organize_by_extension`, crée le sous-dossier cible avec `os.makedirs(..., exist_ok=True)`, copie le fichier avec `shutil.copy2(...)`, puis incrémente le compteur de la catégorie avec `.get(category, 0) + 1`.

</details>

<details>
<summary>Une erreur FileExistsError ou IsADirectoryError ?</summary>

- `FileExistsError` dans `copytree` : pense à vérifier `if os.path.exists(backup_dir): shutil.rmtree(backup_dir)` avant.
- `IsADirectoryError` dans `copy2` : vérifie `if not os.path.isfile(src_path): continue` dans `organize_by_extension`.

</details>
