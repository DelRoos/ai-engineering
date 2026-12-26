---
id: "0.2-ex38"
titre: "Garder son fork à jour avec le dépôt d'origine"
module: "0.2"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Garder son fork à jour avec le dépôt d'origine

**Objectif évalué** : O6 (publier son code sur GitHub et ouvrir une pull request) : remettre un fork au niveau du dépôt d'origine avec le remote `upstream`, sans merge commit.

## Contexte

À Lomé, Koffi et Aïcha construisent le site de la coopérative de karité de Kara. Aïcha contribue par un fork du dépôt de Koffi. Chaque fois qu'elle commence une nouvelle page, elle refait les trois gestes de la leçon : récupérer, avancer `main`, publier.

Un jour, elle a oublié le push : son fork est resté en retard. Un autre jour, son `main` avait un commit à elle, et un simple `git merge` a créé un merge commit. Elle veut une fonction Python qui fait les trois gestes sans se tromper. La fonction refuse quand `main` n'est plus une copie de celui de Koffi.

Tu as besoin de la leçon « Garder ton fork à jour avec le dépôt d'origine » du chapitre 9. Tu as aussi besoin du bloc `finally`, vu au chapitre 14 du module 0.1 (« Les erreurs »).

## Trois dépôts sur ton PC

Les tests n'utilisent pas GitHub, ni le réseau. Comme dans la leçon « Les branches distantes », des dépôts nus jouent GitHub. Leur adresse est simplement leur chemin sur le disque.

- Le dépôt de Koffi est un dépôt nu. Il a pris de l'avance : plusieurs commits que le fork n'a pas.
- Le fork d'Aïcha est un autre dépôt nu. Il a été créé avec `git clone --bare`, qui copie un dépôt sous forme de dépôt nu. C'est ce que fait GitHub quand tu cliques sur « Fork ».
- Le clone d'Aïcha a été cloné depuis le fork : son remote `origin` désigne le fork.

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["remote"])` renvoie les noms des remotes, un par ligne. Tu peux le découper avec `.splitlines()`.

Les commandes utiles :

| Commande | Ce qu'elle fait |
| --- | --- |
| `git remote` | affiche le nom de chaque remote, un par ligne (`origin`, `upstream`…) |
| `git remote get-url upstream` | affiche l'URL du remote `upstream` |
| `git remote add upstream <url>` | ajoute le remote `upstream` ; une erreur s'il existe déjà |
| `git fetch upstream` | récupère les commits du dépôt d'origine dans `upstream/main` ; `main` ne bouge pas |
| `git branch --show-current` | affiche le nom de la branche courante |
| `git switch <branche>` | se place sur la branche |
| `git rev-list --count A..B` | le nombre de commits de `B` absents de `A` (comme `git log --oneline A..B`, mais compté) |
| `git merge --ff-only upstream/main` | avance la branche courante par un fast-forward ; une erreur si c'est impossible |
| `git push origin main` | envoie `main` vers le fork |

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la fonction `sync_fork(repo_dir, upstream_url)`.

- `repo_dir` est le dossier du clone d'Aïcha.
- `upstream_url` est l'URL du dépôt de Koffi, sous forme de texte. Dans les tests, c'est le chemin de son dépôt nu.

La fonction suit ces étapes, dans l'ordre :

1. **Le remote.** Si le clone n'a pas de remote `upstream`, ajoute-le avec `upstream_url`. S'il en a déjà un, compare son URL à `upstream_url`. Si elles sont différentes, lève `ValueError` : ne change pas l'URL toi-même. Si elles sont égales, ne l'ajoute pas une deuxième fois (Git refuserait).
2. **Récupérer.** Lance `git fetch upstream`, à chaque appel, même si le remote existait déjà.
3. **Se placer sur `main`.** Note le nom de la branche courante, puis place-toi sur `main`.
4. **Compter.** Compte les commits de `upstream/main` absents de `main`. C'est ce que `main` va recevoir.
5. **Avancer `main`.** Lance `git merge --ff-only upstream/main`. Si `main` et Koffi ont chacun des commits à eux, Git refuse, et `_run_git` lève `ValueError`. Laisse cette erreur remonter.
6. **Vérifier.** Il reste un cas que Git ne refuse pas. Koffi n'a rien de neuf, mais `main` a un commit à lui. Git répond alors « Already up to date », sans erreur. Compte donc les commits de `main` absents de `upstream/main`. S'il y en a au moins un, lève `ValueError`.
7. **Publier.** Pousse `main` vers `origin`, le fork. Jamais vers `upstream` : ce dépôt est celui de Koffi.
8. **Revenir.** Reviens toujours sur la branche notée à l'étape 3, que tout ait réussi ou non. Mets ce retour dans un bloc `finally`.
9. **Le résultat.** Renvoie le nombre compté à l'étape 4, un entier. Il vaut `0` si tout était déjà à jour : ce n'est pas une erreur.

Quand la fonction lève `ValueError`, rien ne doit avoir bougé : ni `main`, ni la branche courante, ni le fork. C'est pour cela que l'étape 6 vient **avant** le push. Le remote `upstream` ajouté et la branche de suivi `upstream/main` peuvent rester : ils ne changent pas ton travail.

Si `main` a des commits à lui, la fonction ne les efface pas. C'est à toi de les mettre sur une branche. Relis pour cela l'erreur « git merge --ff-only refuse » de la leçon.

Les tests partent toujours d'un working tree propre, et toujours depuis une branche (jamais en detached HEAD).

## Exemples

Pour essayer à la main, crée trois dépôts dans un dossier `~/essai-fork`. Koffi fait un commit, Aïcha fait son fork, puis Koffi fait deux commits de plus :

```bash
mkdir ~/essai-fork
cd ~/essai-fork
git init --bare -b main koffi.git
git clone koffi.git koffi
cd koffi
echo "# Coopérative de karité de Kara" > index.md
git add index.md
git commit -m "Site de la coopérative de Kara"
git push origin main
cd ..
git clone --bare koffi.git aicha.git
git clone aicha.git aicha
cd koffi
echo "Samedi : 7 h à 13 h" > horaires.md
git add horaires.md
git commit -m "Horaires du marché"
echo "Savon au karité : 1 000 FCFA" > savon.md
git add savon.md
git commit -m "Savon au catalogue"
git push origin main
cd ../aicha
git switch -c page-contact
```

Au premier `git clone`, Git prévient `You appear to have cloned an empty repository` : c'est normal, `koffi.git` est encore vide. Ensuite, dans Python :

```python
>>> from pathlib import Path
>>> essai = Path.home() / "essai-fork"
>>> sync_fork(essai / "aicha", str(essai / "koffi.git"))
2
>>> sync_fork(essai / "aicha", str(essai / "koffi.git"))
0
>>> sync_fork(essai / "aicha", str(essai / "aicha.git"))
ValueError: …
```

Le texte de l'erreur est celui que tu choisis : écris-le en français. Le premier appel ajoute `upstream` et apporte les deux commits de Koffi. Le deuxième trouve tout à jour. Le troisième refuse : l'URL donnée n'est pas celle du remote `upstream`. Donne donc toujours la même adresse, écrite de la même façon.

Après chaque appel, `git branch --show-current` dans `aicha` affiche toujours `page-contact`. Après le premier, `git log --oneline -1 main` et `git -C ../aicha.git log --oneline -1 main` montrent le même commit : « Savon au catalogue ». L'option `-C ../aicha.git` lance Git dans le dossier du fork.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/38-garder-son-fork-a-jour
```

Les tests créent leurs trois dépôts dans un dossier temporaire. Ils ne touchent pas à tes dépôts d'essai, ni à GitHub. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
