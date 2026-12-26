---
id: "0.2-ex28"
titre: "Résoudre un conflit de fusion"
module: "0.2"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-25
---

# Résoudre un conflit de fusion

**Objectif évalué** : O5 — travailler sur une branche, fusionner et résoudre un conflit.

## Contexte

Koffi et Aïcha travaillent à Lomé sur le site de la coopérative de karité de Kara. Aïcha a changé le prix du beurre dans `catalogue.md`, sur `main`. Koffi a réécrit la même ligne sur sa branche `ajout-pot`. Quand Aïcha fusionne `ajout-pot`, Git s'arrête sur un merge conflict.

Aïcha veut un petit outil en Python pour ces moments-là. Il lance la fusion et liste les fichiers en conflit. Il enregistre ensuite le texte final de chaque fichier, puis termine ou abandonne la fusion. L'outil refuse les erreurs vues dans la leçon « Résoudre un conflit » : un marqueur oublié, un `git add` manquant, un commit trop tôt.

## Ce que tu dois faire

Ouvre `starter/exercice.py`. Deux fonctions d'aide sont déjà écrites, tu peux t'en servir :

- `_run_git(repo_dir, args)` lance `git` avec la liste `args` dans le dossier `repo_dir`. Elle ne lève jamais d'erreur. Elle renvoie un résultat : `returncode` vaut 0 si Git a réussi, `stdout` contient ce que Git affiche, `stderr` ses messages d'erreur.
- `_merge_in_progress(repo_dir)` renvoie `True` si une fusion est en pause. Pendant cette pause, Git garde le repère `MERGE_HEAD` dans le fichier `.git/MERGE_HEAD`.

Complète ensuite les quatre fonctions suivantes. Chaque refus se fait avec `raise ValueError("…")`, avec un message en français.

### 1. `merge_and_list_conflicts(repo_dir, branch)`

- Fusionne `branch` dans la branche courante (dans les tests, c'est toujours `main`). Ajoute `--no-edit` à `git merge` : Git garde son message de fusion tout prêt et n'ouvre pas d'éditeur.
- Renvoie la liste **triée** des fichiers en conflit. Ce sont les lignes de `git status -s` qui commencent par `UU`. Le nom du fichier commence au quatrième caractère de la ligne.
- Si la fusion passe sans conflit, renvoie une liste vide `[]`.
- Si `git merge` échoue sans laisser aucun fichier en conflit, lève une `ValueError`. C'est le cas d'une branche qui n'existe pas.

Attention : en cas de conflit, `git merge` ne réussit pas (son `returncode` n'est pas 0). C'est normal : ce n'est pas une erreur pour ta fonction.

### 2. `resolve_file(repo_dir, path, final_text)`

- Si `path` n'est pas un fichier en conflit, lève une `ValueError` sans rien modifier.
- Si une ligne de `final_text` **commence** par `<<<<<<<`, `=======` ou `>>>>>>>`, lève une `ValueError` : un marqueur de conflit est resté. Vérifie toutes les lignes, pas seulement la première.
- Sinon, écris `final_text` dans le fichier, puis lance `git add` sur ce fichier : c'est ce qui dit à Git que le conflit est résolu.

La fonction ne renvoie rien.

### 3. `finish_merge(repo_dir, message)`

- Si aucune fusion n'est en cours, lève une `ValueError`.
- S'il reste au moins un fichier en conflit, lève une `ValueError`. Ne fais surtout pas `git add` à la place de l'utilisateur : c'est à lui de résoudre chaque fichier.
- Sinon, lance `git commit -m <message>`. Pendant une fusion, ce commit est un merge commit, avec deux parents.
- Si `git commit` échoue, lève une `ValueError`. C'est le cas d'un message vide : Git refuse alors de créer le commit.
- Renvoie le hash complet du nouveau commit. `git log -1 --format=%H` l'affiche.

### 4. `abort_merge(repo_dir)`

- Si aucune fusion n'est en cours, lève une `ValueError`.
- Sinon, lance `git merge --abort`. La branche `main` revient sur son commit d'avant la fusion. Les fichiers retrouvent leur contenu d'avant.

La fonction ne renvoie rien.

## Exemple

Dans le dépôt de la leçon « Résoudre un conflit », sur `main` :

```python
>>> merge_and_list_conflicts("kara-conflits", "ajout-pot")
['catalogue.md']
>>> resolve_file(
...     "kara-conflits",
...     "catalogue.md",
...     "# Catalogue de la coopérative de Kara\n"
...     "\n"
...     "Beurre de karité brut : 2 750 FCFA le pot de 1 kg\n"
...     "Savon au karité : 500 FCFA le pain\n",
... )
>>> finish_merge("kara-conflits", "Fusion de ajout-pot : beurre en pot à 2 750 FCFA")
'bc3c513…'
>>> abort_merge("kara-conflits")
ValueError: aucune fusion n'est en cours
```

Le hash complet a 40 caractères : chez toi, il sera différent. Le dernier appel échoue, car la fusion est déjà terminée.

Les tests créent eux-mêmes des dépôts d'essai dans un dossier temporaire. Ils utilisent d'autres fichiers, d'autres prix et d'autres branches que cet exemple. Ils vérifient l'état du dépôt après chaque appel : les commits, les parents du merge commit, `git status -s` et le contenu des fichiers.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/28-resoudre-un-conflit
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu, et souvent une piste.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
