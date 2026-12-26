# Indices — Mettre son travail de côté avec git stash

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Chaque fonction correspond à une commande de la leçon : `git stash push -m`, `git stash list`, et `git stash pop` ou `git stash apply`. Tape d'abord ces commandes à la main dans ton dépôt d'essai `kara-stash`. Regarde ce qu'elles affichent avant d'écrire le Python.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

- `list_saved` : découpe la sortie de `git stash list` en lignes. Dans chaque ligne, le message vient après le **deuxième** `: `. Pense au paramètre `maxsplit` de `split`.
- `save_work` : vérifie d'abord le message. Puis lis `git status --porcelain` ligne par ligne. Sans `include_untracked`, ne garde pas les lignes qui commencent par `??`. S'il ne reste aucune ligne, il n'y a rien à mettre de côté. Construis enfin la liste des arguments de `git stash push`, avec `-u` seulement si on le demande.
- `restore_work` : compte les entrées avec `list_saved`. Les numéros valides vont de `0` à « nombre d'entrées moins 1 ». Choisis `pop` ou `apply` selon `keep`. Après l'appel, regarde `returncode`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour viser une entrée, Git attend un texte comme `stash@{1}`. Dans une f-string, une accolade s'écrit en double :

```python
ref = f"stash@{{{index}}}"
command = "apply" if keep else ...
result = _run_git(repo_dir, ["stash", command, ref])
```

Il te reste à compléter `command`. Si `result.returncode` n'est pas `0`, lève une `ValueError` qui dit que l'entrée est « gardée » dans la pile. Sinon, renvoie le nombre d'entrées restantes.

</details>

<details>
<summary>Après un conflit, le test dit que l'entrée a disparu ?</summary>

Tu as sans doute lancé `git stash drop` après un `git stash pop` ou un `git stash apply` qui a échoué. Lors d'un conflit, Git garde l'entrée : c'est ta copie de secours. Lève l'erreur tout de suite, sans rien supprimer. Koffi résoudra le conflit, fera `git add`, puis `git stash drop` lui-même.

</details>
