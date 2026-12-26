---
id: "0.2-ex36"
titre: "Avance, retard et branche d'un collègue"
module: "0.2"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Avance, retard et branche d'un collègue

**Objectif évalué** : O6 (publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions). Ici, tu lis ce que ton dépôt sait du dépôt distant. Puis tu récupères la branche d'un collègue, avec sa branche amont.

## Contexte

À Lomé, Koffi et Aïcha construisent le site de la coopérative de karité de Kara. Leur dépôt est sur GitHub.

Un matin, `git status` dit à Koffi qu'il est à jour. Il pousse, et GitHub refuse : Aïcha avait poussé avant lui. Sa photo `origin/main` était vieille. Koffi veut une fonction qui reprend d'abord la photo, puis compte les commits de chaque côté.

Aïcha, elle, pousse souvent des branches à relire. Koffi veut une deuxième fonction qui les récupère sans erreur, avec leur branche amont.

Tu as besoin de la leçon « Les branches distantes » du chapitre 9. La notation `main..origin/main` vient de cette leçon et du chapitre 7 (« Les branches »).

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["rev-parse", "HEAD"])` renvoie le hash complet du commit actuel.

## Les commandes utiles

Tu connais déjà `git fetch` et `git switch`. Les autres formes sont nouvelles : essaie-les dans ton terrain d'essai `kara-branches-distantes`.

| Commande | Ce qu'elle fait |
| --- | --- |
| `git rev-parse --abbrev-ref @{upstream}` | affiche la branche amont de la branche courante, par exemple `origin/main` ; une erreur si elle n'en a pas, ou en detached HEAD |
| `git rev-parse --abbrev-ref page-galerie@{upstream}` | la même chose, pour la branche `page-galerie` |
| `git fetch` | reprend la photo du remote de la branche courante ; ne bouge aucune branche locale |
| `git fetch origin` | reprend la photo du remote `origin`, et de lui seul |
| `git rev-list --count main..origin/main` | affiche un nombre : combien de commits `git log --oneline main..origin/main` listerait |
| `git rev-list --count HEAD..@{upstream}` | la même chose, de la branche courante (`HEAD`) vers sa branche amont |
| `git branch --list page-galerie` | affiche le nom `page-galerie` si cette branche locale existe ; rien du tout sinon |
| `git rev-parse --verify --quiet refs/remotes/origin/page-galerie` | affiche le hash de `origin/page-galerie` ; une erreur, sans message, si cette branche de suivi à distance n'existe pas |
| `git switch --track origin/page-galerie` | crée la branche locale `page-galerie` depuis `origin/page-galerie`, avec cette branche amont, et passe dessus |

`@{upstream}` se lit « la branche amont de ». Écrit seul, il parle de la branche courante. Dans le terminal comme dans une liste Python, tu l'écris tel quel.

Pourquoi `--track origin/…` et pas `git switch page-galerie`, comme dans la leçon ? La leçon le dit : `git switch page-galerie` marche quand **un seul** remote a une branche de ce nom. Koffi a un deuxième remote, `cle-usb`, une copie du dépôt sur sa clé USB. Si `cle-usb` a aussi une branche `page-galerie`, `git switch page-galerie` refuse. Le nom complet `origin/page-galerie` lève le doute.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions. Dans les deux, `repo_dir` est le dossier du dépôt de Koffi.

### Fonction 1 : `count_ahead_behind(repo_dir)`

Elle renvoie un tuple de deux entiers, `(avance, retard)`, pour la branche courante :

- **l'avance** : le nombre de commits de la branche courante absents de sa branche amont, ceux que `git push` enverrait ;
- **le retard** : le nombre de commits de la branche amont absents de la branche courante, ceux qu'il faut récupérer.

Elle suit ces étapes, dans l'ordre :

1. **La branche amont.** Lève `ValueError` si la branche courante n'a pas de branche amont, ou en detached HEAD. Dans ces deux cas, `git rev-parse --abbrev-ref @{upstream}` échoue, et `_run_git` lève déjà `ValueError`. Tu peux aussi l'attraper avec `try` et `except ValueError`, pour lever un message plus clair.
2. **La photo.** Lance `git fetch`, sans argument.
3. **Les deux comptes.** Compte l'avance, puis le retard, avec `git rev-list --count`. Attention au sens de chaque `..`. `_run_git` renvoie du texte : convertis chaque nombre avec `int()`.

La fonction ne bouge aucune branche locale, ni `HEAD`. Elle ne lance donc ni `git pull` ni `git merge`.

La branche amont n'a pas toujours le même nom que la branche courante. Si la branche locale `recettes` suit `origin/page-recettes`, compare-la à `origin/page-recettes`. `@{upstream}` le fait pour toi.

### Fonction 2 : `track_colleague_branch(repo_dir, branch)`

`branch` est le nom d'une branche poussée par un collègue sur `origin`, par exemple `"page-galerie"`. La fonction crée la branche locale du même nom, avec sa branche amont `origin/<branch>`, et **passe dessus**, comme `git switch`. Elle renvoie le hash complet du commit sur lequel pointe la nouvelle branche.

Elle suit ces étapes, dans l'ordre :

1. **Déjà là ?** Si une branche locale nommée `branch` existe déjà, lève `ValueError`. N'y touche pas : elle a peut-être des commits pas encore poussés.
2. **La photo.** Lance `git fetch origin`.
3. **Sur origin ?** Si `origin/<branch>` n'existe pas après le fetch, lève `ValueError`. Une branche présente seulement sur un autre remote, comme `cle-usb`, ne compte pas.
4. **La branche.** Crée-la et passe dessus avec `git switch --track origin/<branch>`.
5. **Le résultat.** Renvoie le hash complet de `HEAD`.

Les autres branches locales ne bougent pas.

## Exemples

Prépare un terrain d'essai neuf, `kara-avance-retard`. Tape le bloc « Prépare ton terrain d'essai » de la leçon, en remplaçant partout `kara-branches-distantes` par `kara-avance-retard`. Puis joue Aïcha, qui pousse deux commits sur `main` et une nouvelle branche :

```bash
cd ~/kara-avance-retard/aicha
echo "Marché de Kara : samedi" > horaires.md
git add horaires.md
git commit -m "Horaires du marché"
echo "Beurre de karité : 1 500 FCFA le pot" > prix.md
git add prix.md
git commit -m "Prix du beurre"
git push
git switch -c page-galerie
echo "Photos du marché de Kara" > galerie.md
git add galerie.md
git commit -m "Galerie de photos"
git push -u origin page-galerie
```

Puis joue Koffi, qui fait un commit sans le pousser :

```bash
cd ~/kara-avance-retard/koffi
echo "Beurre, savon, huile" > catalogue.md
git add catalogue.md
git commit -m "Catalogue des produits"
git status
```

`git status` dit `Your branch is ahead of 'origin/main' by 1 commit.` : rien sur les commits d'Aïcha. Va dans le dossier `starter/` de l'exercice, lance `python3`, puis tape :

```python
>>> from pathlib import Path
>>> from exercice import count_ahead_behind, track_colleague_branch
>>> koffi = Path.home() / "kara-avance-retard" / "koffi"
>>> count_ahead_behind(koffi)
(1, 2)
>>> track_colleague_branch(koffi, "page-galerie")
'2c0006bd8029689689f88356b821ca23d4dea8b6'
>>> track_colleague_branch(koffi, "page-galerie")
ValueError: La branche page-galerie existe déjà dans ton dépôt : passe dessus avec git switch.
>>> track_colleague_branch(koffi, "page-videos")
ValueError: La branche page-videos n'existe pas sur origin : vérifie son nom avec git branch -r.
```

Sortie relevée le 26 décembre 2026, avec Git 2.54. Ton hash sera différent, et tes messages d'erreur peuvent l'être aussi. Tape ensuite `git branch -vv` dans le dossier `koffi`. Tu y lis `[origin/main: ahead 1, behind 2]` pour `main`, et `[origin/page-galerie]` pour `page-galerie`.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/36-branches-distantes
```

Les tests créent leurs propres dépôts dans un dossier temporaire, sans connexion. Un dépôt nu y joue GitHub, et un autre la clé USB de Koffi. Ils ne touchent pas à tes dépôts d'essai. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
