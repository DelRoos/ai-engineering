---
id: "0.2-ex32"
titre: "Enquêter dans l'historique : qui, quand, et ce qu'il y avait avant"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Enquêter dans l'historique : qui, quand, et ce qu'il y avait avant

**Objectif évalué** : O4 (enregistrer l'historique d'un projet avec Git). Tu retrouves qui a changé une ligne. Tu trouves quand un texte est apparu. Tu relis un fichier passé.

## Contexte

À Lomé, Koffi et Aïcha font le site de la coopérative de karité de Kara. La présidente pose souvent les mêmes questions :

- « Qui a écrit ce prix, et pourquoi ? »
- « Quand ce prix est-il apparu, ou a-t-il disparu ? »
- « Que disait cette page avant le changement ? »

Koffi tape chaque fois les mêmes commandes. Il veut trois petites fonctions Python qui les lancent pour lui et rendent une réponse claire.

Tu as besoin des leçons « Qui a écrit cette ligne ? git blame » et « Fouiller l'historique : log, show et les filtres » du chapitre 8.

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["rev-parse", "HEAD"])` renvoie le hash complet du commit actuel. Mets chaque option dans un élément séparé de la liste : `["log", "--oneline", "-n", "3"]`.

Dans les trois fonctions, `repo_dir` est le dossier racine du dépôt. Un chemin de fichier part de cette racine, comme `pages/contact.md`.

## Une sortie faite pour les programmes : `--porcelain`

La sortie normale de `git blame` est faite pour tes yeux. Le nom de l'auteur y a une longueur variable, et un `^` se colle parfois au hash. Un programme la découpe mal.

L'option `--porcelain` donne une autre sortie, stable, faite pour les programmes. Tu as déjà croisé la même idée avec `git status --porcelain`. Voici la sortie de `git blame --porcelain -L 3,3 -- catalogue.md`, dans le dépôt de la leçon sur `git blame`. Relevé du 26 décembre 2026, avec Git 2.54 :

```text
07f496763c94350ce90215a094f64065c70a2015 3 3 1
author Koffi Mensah
author-mail <koffi@example.com>
author-time 1797089400
author-tz +0000
committer Aïcha Diallo
committer-mail <aicha@example.com>
committer-time 1797089400
committer-tz +0000
summary Prix de décembre : savon à 900, pommade à 1 600
previous 38fb0c574a7a33599f8dd60b99aaf73cd41c534a catalogue.md
filename catalogue.md
	- Savon au karité : 9 000 FCFA
```

Lis-la ainsi :

- **Première ligne** : le premier mot est le hash complet du commit, 40 caractères, toujours sans `^`. Les nombres qui suivent sont des numéros de ligne : tu n'en as pas besoin.
- **La ligne qui commence par `author `** : le nom de l'auteur suit ce mot et son espace. Ici, `Koffi Mensah`.
- **La ligne qui commence par `summary `** : après ce mot vient le titre du message du commit.
- **La dernière ligne** commence par une tabulation : c'est le contenu de la ligne du fichier.

Attention : `author` et `committer` sont deux personnes différentes. Ici, Aïcha a enregistré le commit, mais Koffi l'a écrit. C'est l'**auteur** qui t'intéresse.

Un hash fait de 40 zéros veut dire « Not Committed Yet ». La ligne est modifiée sur le disque, mais pas encore dans un commit. Tu l'as vu dans la leçon sur `git blame`.

## Quelques commandes utiles

Tu peux les lancer dans ton dépôt d'essai `kara-blame` ou `kara-git-log-avance` pour les essayer.

| Commande | Ce qu'elle donne |
| --- | --- |
| `git blame --porcelain -L 3,3 -- catalogue.md` | la ligne 3 seulement, au format décrit plus haut |
| `git blame --porcelain -w -L 3,3 -- catalogue.md` | la même chose, en ignorant les changements d'espaces |
| `git log -S "800 FCFA" --format=%H` | le hash complet de chaque commit qui ajoute ou retire ce texte, un par ligne |
| `git log -S "800 FCFA" --format=%H -- catalogue.md` | la même liste, limitée aux commits qui changent ce fichier |
| `git show 07f4967:catalogue.md` | le contenu de `catalogue.md` tel qu'il était dans ce commit |

Dans `--format`, `%H` donne le hash complet, et `%h` sa version courte. Ici, il te faut `%H`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions. Écris tous tes messages d'erreur en français.

### 1. `who_wrote_line(repo_dir, path, line_number, ignore_whitespace=False)`

Elle dit quel commit a modifié en dernier la ligne `line_number` du fichier `path`.

1. Lance `git blame --porcelain` sur cette seule ligne, avec l'option `-L`. Les lignes sont comptées à partir de 1.
2. Si `ignore_whitespace` vaut `True`, ajoute l'option `-w`. Sinon, ne l'ajoute pas.
3. Si Git refuse (fichier inconnu ou non suivi, ligne qui n'existe pas, dossier hors d'un dépôt), `_run_git` lève déjà `ValueError`. Laisse-la passer.
4. Si le hash est fait de 40 zéros, lève `ValueError` : cette ligne n'est pas encore dans un commit.
5. Renvoie un dictionnaire de trois clés :
   - `"commit"` : le hash complet du commit (40 caractères) ;
   - `"author"` : le nom de l'auteur de ce commit ;
   - `"summary"` : le titre de son message.

### 2. `commits_touching_text(repo_dir, text, path=None)`

Elle liste les commits qui ajoutent ou retirent le texte `text`.

1. Lance `git log -S` sur ce texte, avec `--format=%H`.
2. Si `path` n'est pas `None`, ajoute `--` puis `path` à la fin. Seuls les commits qui changent ce fichier comptent alors.
3. Renvoie la liste des hash complets, dans l'ordre de Git : du plus récent au plus ancien.
4. Si aucun commit ne correspond, renvoie une liste vide `[]`, sans erreur. C'est aussi le cas pour un fichier `path` inconnu.
5. Si `text` est vide, Git refuse : laisse passer la `ValueError` de `_run_git`.

Souviens-toi de la leçon : `-S` compte les apparitions du texte. Un commit qui change la ligne sans changer ce compte n'est pas gardé. C'est voulu.

### 3. `file_at_commit(repo_dir, commit, path)`

Elle renvoie le contenu du fichier `path` tel qu'il était dans le commit `commit`.

1. Si `commit` ou `path` est vide, lève `ValueError`, avant de lancer Git. Sans commit, Git lirait la staging area. Sans chemin, il listerait un dossier.
2. Lance `git show` avec le commit, deux-points et le chemin, collés, sans espace.
3. Si le commit n'existe pas, ou si le fichier n'existait pas dans ce commit, `_run_git` lève `ValueError`. Laisse-la passer.
4. Renvoie le contenu tel que `_run_git` le donne, donc sans le saut de ligne final.

Cette fonction lit seulement. Elle ne change aucun fichier de ton dossier de travail.

## Exemples

Dans un dépôt comme `kara-blame`, avec les quatre commits de la leçon sur `git blame` :

```python
>>> who_wrote_line(repo_dir, "catalogue.md", 3)
{'commit': '07f496763c94350ce90215a094f64065c70a2015', 'author': 'Koffi Mensah', 'summary': 'Prix de décembre : savon à 900, pommade à 1 600'}
>>> who_wrote_line(repo_dir, "catalogue.md", 5, ignore_whitespace=True)["author"]
'Koffi Mensah'
>>> commits_touching_text(repo_dir, "800 FCFA")
['07f496763c94350ce90215a094f64065c70a2015', '298a33be12d811aca9d55248d4ef4262592530df']
>>> commits_touching_text(repo_dir, "Atakpamé")
[]
>>> print(file_at_commit(repo_dir, "298a33b", "catalogue.md"))
# Catalogue de la coopérative de Kara
- Beurre brut : 2 500 FCFA/kg
- Savon au karité : 800 FCFA
- Pommade : 1 500 FCFA
>>> file_at_commit(repo_dir, "298a33b", "")
ValueError: Donne un commit et un chemin de fichier, tous les deux non vides.
```

Les hash seront différents chez toi. Ton message d'erreur peut être différent : il doit seulement être en français et clair.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/32-enqueter-dans-l-historique
```

Les tests créent leur propre petit dépôt dans un dossier temporaire. Ils ne touchent pas à tes dépôts d'essai. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
