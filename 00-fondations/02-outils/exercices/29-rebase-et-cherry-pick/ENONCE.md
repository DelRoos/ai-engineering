---
id: "0.2-ex29"
titre: "Remettre une branche à jour et reprendre un seul commit"
module: "0.2"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-25
---

# Remettre une branche à jour et reprendre un seul commit

**Objectif évalué** : O5 (travailler sur une branche) : rejouer une branche au bout de `main` avec `git rebase`, et reprendre un seul commit avec `git cherry-pick`.

## Contexte

À Lomé, Aïcha et Koffi construisent le site de la coopérative de karité de Kara.

- Aïcha travaille sur sa branche `page-prix`. Pendant ce temps, Koffi a ajouté des commits sur `main`. Aïcha veut rejouer ses commits au bout de `main`, sans commit de fusion.
- Koffi a corrigé un prix au milieu de sa branche `catalogue`. La présidente veut ce correctif sur `main` aujourd'hui. Le reste du catalogue doit attendre.

Ils écrivent deux fonctions Python qui pilotent Git, pour faire ces deux gestes sans se tromper de sens.

Tu as besoin des leçons « Réécrire l'histoire proprement : rebase » et « Récupérer un seul commit : cherry-pick » du chapitre 7.

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["rev-parse", "HEAD"])` renvoie le hash complet du commit actuel. Pour réagir à un échec de Git, entoure l'appel d'un bloc `try` / `except ValueError`. Tu l'as vu au chapitre 14 du module 0.1.

Quelques commandes utiles, que tu peux lancer aussi dans ton terminal pour les essayer :

| Commande | Ce qu'elle donne |
| --- | --- |
| `git rev-parse HEAD` | le hash complet du commit actuel |
| `git rev-parse --verify refs/heads/<branche>` | le hash du bout de la branche ; une erreur si la branche n'existe pas |
| `git rev-parse --verify <commit>^{commit}` | le hash complet du commit (même donné en version courte) ; une erreur s'il n'existe pas |
| `git rev-list --count main..<branche>` | le nombre de commits de la branche qui ne sont pas dans `main` |
| `git status --porcelain` | une ligne par fichier modifié ; les fichiers non suivis commencent par `??` |

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions.

### 1. `rebase_on_main(repo_dir, branch)`

Cette fonction rejoue les commits de `branch` au bout de `main`.

1. Refuse le mauvais sens : si `branch` vaut `"main"`, lève `ValueError`. On ne rebase pas `main` sur une autre branche.
2. Si la branche `branch` n'existe pas, lève `ValueError`.
3. Si un fichier suivi est modifié sans être dans un commit, lève `ValueError`. Cela compte aussi un fichier ajouté avec `git add` sans commit. Un fichier non suivi (`??`) ne bloque pas.
4. Fais ces trois vérifications **avant** de changer de branche : en cas de refus, rien ne bouge.
5. Place-toi sur `branch`, note le hash de son bout, puis lance `git rebase main`.
6. En cas d'échec (un conflit, par exemple), lance `git rebase --abort`, puis lève `ValueError`. La branche revient alors comme avant.
7. Renvoie un dictionnaire avec trois clés :
   - `"old_tip"` : le hash complet du bout de la branche avant le rebase ;
   - `"new_tip"` : le hash complet du bout de la branche après le rebase ;
   - `"replayed"` : le nombre de commits de la branche au-dessus de `main`, après le rebase (un entier).

La branche `main` ne doit jamais bouger. À la fin, tu restes sur `branch`.

### 2. `pick_commit(repo_dir, commit, target_branch, trace=False)`

Cette fonction reprend le seul commit `commit` sur la branche `target_branch`.

1. Si `target_branch` n'existe pas, ou si `commit` n'existe pas, lève `ValueError`.
2. Même règle que plus haut : un fichier suivi modifié sans commit bloque, avant tout changement de branche.
3. Place-toi sur `target_branch`, puis lance `git cherry-pick` sur ce commit.
4. Si `trace` vaut `True`, ajoute l'option `-x` : le message garde la trace du commit d'origine.
5. En cas d'échec (un conflit, ou un changement déjà présent sur la branche), lance `git cherry-pick --abort`, puis lève `ValueError`. La branche cible n'a pas bougé.
6. Renvoie le hash complet du nouveau commit, celui qui est maintenant au bout de `target_branch`.

## Exemples

Dans un dépôt où `page-prix` a deux commits que `main` n'a pas :

```python
>>> info = rebase_on_main(repo_dir, "page-prix")
>>> info["replayed"]
2
>>> info["old_tip"] == info["new_tip"]
False
>>> rebase_on_main(repo_dir, "main")
ValueError: On ne rebase pas main : place-toi sur ta branche et nomme main.
```

Ton message d'erreur peut être différent : il doit seulement être en français et clair.

Koffi reprend son correctif, puis le reporte avec la trace sur une ancienne version :

```python
>>> new_hash = pick_commit(repo_dir, "bf30dec", "main")
>>> len(new_hash)
40
>>> pick_commit(repo_dir, new_hash, "version-1", trace=True)
'7a4dc52d6e364255ecaa0c8c6ec1b8ca45ad455b'
```

Les hash seront différents chez toi.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/29-rebase-et-cherry-pick
```

Les tests créent leurs propres petits dépôts dans un dossier temporaire. Ils ne touchent pas à tes dépôts d'essai. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
