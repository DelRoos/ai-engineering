---
id: "0.2-ex27"
titre: "Une branche pour la page, puis retour dans main"
module: "0.2"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Une branche pour la page, puis retour dans main

**Objectif évalué** : O5 — travailler sur une branche, puis la fusionner dans `main`.

## Contexte

À Lomé, Koffi et Aïcha font le site de la coopérative de karité de Kara. La présidente lit la version de `main`. Aïcha prépare une page de livraison. Elle la fait sur sa propre branche, pour ne pas toucher à `main`. Quand la page est prête, elle la ramène dans `main`, puis elle supprime la branche.

Aïcha répète souvent ces trois gestes. Elle veut trois petites fonctions Python qui les font pour elle, sans erreur de sens.

## Ce que tu dois faire

Ouvre `starter/exercice.py`. La fonction d'aide `_run_git(repo_path, args)` est déjà écrite. Elle lance `git` avec la liste `args` dans le dossier `repo_path`, puis renvoie ce que Git affiche. Si Git refuse une commande, elle lève une `ValueError`. Utilise-la pour toutes tes commandes Git.

Complète les trois fonctions. Dans chacune, commence par deux vérifications :

- `repo_dir` doit être un dépôt Git : il contient un dossier `.git`. Sinon, lève une `ValueError`.
- Le nom de branche reçu ne doit être ni vide ni contenir d'espace. Sinon, lève une `ValueError`.

Écris tous tes messages d'erreur en français.

### 1. `start_feature(repo_dir, name)`

Elle ouvre une nouvelle branche pour une tâche.

- Si une branche porte déjà le nom `name`, lève une `ValueError`. Fais cette vérification **avant** toute autre commande : tu dois rester sur ta branche.
- Sinon, crée la branche sur le commit courant et bascule dessus, en une seule commande.
- Renvoie le nom de la branche courante, tel que Git le donne après le changement.

### 2. `merge_into_main(repo_dir, branch, no_ff=False)`

Elle ramène la branche `branch` dans `main`. Tu peux l'appeler depuis n'importe quelle branche.

- Lève une `ValueError` si `branch` vaut `"main"` ou si cette branche n'existe pas.
- Lève aussi une `ValueError` si `branch` n'a aucun commit absent de `main` : il n'y a rien à ramener.
- Place-toi sur `main`, la branche qui reçoit. Puis fusionne `branch`.
- Si `no_ff` vaut `True`, ajoute l'option `--no-ff`.
- Donne toujours le message `Fusion de la branche <branch>` avec `-m`. Par exemple : `Fusion de la branche page-livraison`. Ainsi, Git n'ouvre jamais d'éditeur.
- Renvoie un dictionnaire de trois clés :
  - `"merge_type"` : `"fast-forward"` ou `"merge-commit"`, selon ce que Git a fait ;
  - `"main_hash"` : le hash complet du commit au bout de `main` après la fusion ;
  - `"parent_count"` : le nombre de parents de ce commit.

Déduis `merge_type` de ce que tu observes dans le dépôt, pas de l'option `no_ff`. Un merge commit a deux parents. Après un fast-forward, le bout de `main` est un commit ordinaire, avec un seul parent.

### 3. `delete_merged_branch(repo_dir, branch)`

Elle fait le ménage après la fusion.

- Lève une `ValueError` si `branch` vaut `"main"`, si elle n'existe pas, ou si c'est la branche courante.
- Lève aussi une `ValueError` si `branch` a au moins un commit absent de `main`. Vérifie-le toi-même : Git ne compare pas toujours avec `main`.
- Sinon, supprime la branche avec `git branch -d`, **jamais** avec `-D`. Si Git refuse quand même, `_run_git` lève déjà la `ValueError` : laisse-la passer.
- Renvoie la liste triée des branches qui restent.

## Commandes utiles

Tu connais déjà `git branch`, `git switch -c`, `git switch`, `git merge`, `git branch -d` et `git log --format`. Voici quelques aides en plus :

- `git branch` affiche une branche par ligne. Chaque ligne commence par deux caractères : `* ` pour la branche courante, deux espaces pour les autres. Retire-les pour garder le nom.
- `git branch --show-current` affiche seulement le nom de la branche courante.
- `git log --oneline main..page-livraison` liste les commits de `page-livraison` absents de `main`. `git rev-list --count main..page-livraison` donne directement leur nombre.
- Dans `git log -1 --format=...`, `%H` donne le hash complet du commit, et `%P` les hashes de ses parents, séparés par des espaces.

## Exemple

Aïcha est sur `main`, dans le dépôt `site-kara`. Elle ouvre sa branche, y fait un commit, puis la ramène.

```python
>>> start_feature("site-kara", "page-livraison")
'page-livraison'
>>> # ... Aïcha crée livraison.md, puis fait un commit avec git add et git commit ...
>>> merge_into_main("site-kara", "page-livraison")
{'merge_type': 'fast-forward', 'main_hash': '6c1f…', 'parent_count': 1}
>>> delete_merged_branch("site-kara", "page-livraison")
['main']
```

Le hash `6c1f…` est raccourci ici : ta fonction renvoie le hash complet, et il sera différent chez toi. Personne n'a fait de commit sur `main` pendant ce temps, donc Git a fait un fast-forward. Avec `no_ff=True`, tu aurais obtenu `'merge-commit'` et deux parents.

Les tests préparent eux-mêmes des dépôts d'essai dans un dossier temporaire. Ils ne touchent pas à tes dépôts. Ils ne créent jamais de conflit : tu les verras dans un autre exercice.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/27-branches-et-fusion
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
