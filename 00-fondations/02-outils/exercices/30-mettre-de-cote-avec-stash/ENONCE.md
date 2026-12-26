---
id: "0.2-ex30"
titre: "Mettre son travail de côté avec git stash"
module: "0.2"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-25
---

# Mettre son travail de côté avec git stash

**Objectif évalué** : O5 (travailler sur une branche) : mettre un travail inachevé de côté avec `git stash`, lire la pile, puis le reprendre avec `pop` ou `apply`.

## Contexte

À Lomé, Koffi travaille sur la branche `page-produits` du site de la coopérative de karité de Kara. Son fichier `catalogue.md` est à moitié modifié. Aïcha l'appelle : il faut une correction urgente sur `main`.

Koffi ne veut pas faire un commit d'un travail inachevé. Il veut trois fonctions Python qui pilotent `git stash` pour lui. Tu les écris dans cet exercice.

## Avant de commencer

Relis la leçon « Mettre ton travail de côté : git stash » du chapitre 7. Tout ce dont tu as besoin y est.

Ouvre `starter/exercice.py`. La fonction d'aide `_run_git(repo_dir, args)` est déjà écrite. Elle lance `git` dans le dossier `repo_dir` et ne lève jamais d'erreur. Elle renvoie un résultat avec trois attributs :

- `returncode` : `0` si Git a réussi, un autre nombre sinon ;
- `stdout` : le texte que Git affiche ;
- `stderr` : les messages d'erreur de Git.

Par exemple, `_run_git(repo_dir, ["stash", "list"]).stdout` donne le texte de `git stash list`.

## Ce que tu dois faire

Complète les trois fonctions. Tu peux en appeler une depuis une autre.

### 1. `list_saved(repo_dir)`

Commence par celle-ci : c'est la plus courte.

- Elle renvoie la liste des messages des entrées du stash, de la plus récente à la plus ancienne.
- Une ligne de `git stash list` ressemble à `stash@{0}: On page-produits: Huile de karité en cours`. Garde seulement le message : `Huile de karité en cours`.
- Attention : un message peut lui-même contenir `: `, par exemple `Photos : marché de Kara`. Il doit rester entier.
- Si le stash est vide, elle renvoie une liste vide.

### 2. `save_work(repo_dir, message, include_untracked=False)`

- Si `message` est vide ou ne contient que des espaces, lève `ValueError`. Fais ce contrôle **avant** de toucher au dépôt.
- Si rien n'est à mettre de côté, lève `ValueError`. Regarde la sortie de `git status --porcelain` : une ligne par fichier modifié. Les fichiers non suivis commencent par `??`. Sans `include_untracked`, ils ne comptent pas, car `git stash` les laisse sur place.
- Sinon, mets le travail de côté avec `git stash push` et le message après `-m`. Si `include_untracked` vaut `True`, ajoute l'option `-u`.
- Renvoie le nombre d'entrées de la pile après la mise de côté.

### 3. `restore_work(repo_dir, index=0, keep=False)`

- Si l'entrée `stash@{index}` n'existe pas, lève `ValueError` avec un message qui contient **« n'existe pas »**. Un `index` négatif n'existe pas non plus.
- Sinon, réapplique l'entrée `stash@{index}` :
  - avec `git stash pop` si `keep` vaut `False` (l'entrée quitte la pile) ;
  - avec `git stash apply` si `keep` vaut `True` (l'entrée reste dans la pile).
- Si Git échoue (par exemple à cause d'un conflit), lève `ValueError` avec un message qui contient **« gardée »**. Ce message dit à Koffi que l'entrée est gardée dans la pile. Vérifie dans la leçon que c'est bien ce que fait Git, et ne supprime surtout pas l'entrée toi-même.
- Renvoie le nombre d'entrées qui restent dans la pile.

## Exemple

Koffi a modifié `catalogue.md` et créé `galerie.md`, un fichier non suivi.

```python
>>> save_work("kara-site", "Huile de karité en cours")
1
>>> save_work("kara-site", "Galerie photos", include_untracked=True)
2
>>> list_saved("kara-site")
['Galerie photos', 'Huile de karité en cours']
>>> restore_work("kara-site", index=1, keep=True)
2
>>> restore_work("kara-site", index=5)
ValueError: L'entrée stash@{5} n'existe pas : le stash contient 2 entrée(s).
```

Le premier appel range `catalogue.md`, mais `galerie.md` reste : il n'est pas suivi. Le second appel, avec `-u`, range `galerie.md`. Ensuite, `restore_work` réapplique l'huile (`stash@{1}`) et garde l'entrée : la pile a toujours 2 entrées.

Les tests créent eux-mêmes des dépôts dans un dossier temporaire. Tu n'as rien à préparer.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/30-mettre-de-cote-avec-stash
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
