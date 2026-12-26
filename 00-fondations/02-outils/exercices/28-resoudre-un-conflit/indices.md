# Indices — Résoudre un conflit de fusion

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Fais d'abord l'exercice à la main, dans un dépôt d'essai, comme dans la leçon « Résoudre un conflit ». Note chaque commande que tu tapes : `git merge`, `git status -s`, `git add`, `git commit`, `git merge --abort`. Chaque fonction en reprend une ou deux.

Trois fonctions ont besoin de la liste des fichiers en conflit. Écris une petite fonction d'aide qui la calcule, puis appelle-la partout.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Pour la liste des conflits, pars de `_run_git(repo_dir, ["status", "-s"]).stdout`. Découpe ce texte en lignes avec `splitlines()`. Garde les lignes dont les deux premiers caractères valent `"UU"`, puis trie les noms.
2. Pour les marqueurs : découpe `final_text` en lignes, puis teste chaque ligne avec `startswith`. `startswith` accepte un tuple : `ligne.startswith(("a", "b"))` teste les deux débuts d'un coup.
3. Fais toutes les vérifications **avant** d'écrire quoi que ce soit. Une fonction qui refuse ne doit rien changer au dépôt.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Le squelette de `resolve_file` :

```python
if path not in ...:
    raise ValueError("...")
for line in final_text.splitlines():
    if ...:
        raise ValueError("...")
# écris final_text dans Path(repo_dir) / path, en UTF-8
# puis lance git add sur path avec _run_git
```

Pour `finish_merge`, l'ordre est le même. D'abord les deux refus : `_merge_in_progress`, puis ta liste des conflits. Ensuite le commit, et enfin `git log -1 --format=%H` pour le hash.

</details>

<details>
<summary>Tu obtiens une ValueError alors que la fusion a bien un conflit ?</summary>

En cas de conflit, `git merge` renvoie un `returncode` différent de 0. Si ta fonction lève une erreur dès que `returncode` n'est pas 0, elle refuse tous les conflits. Regarde d'abord la liste des fichiers en conflit : ne lève l'erreur que si cette liste est vide.

</details>

<details>
<summary>Le test dit que la staging area contient encore les marqueurs ?</summary>

Tu as lancé `git add` avant d'écrire le fichier, ou tu as oublié `git add`. `git add` copie le fichier tel qu'il est **à ce moment-là**. Écris d'abord le texte final, puis lance `git add`.

</details>
