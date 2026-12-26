---
id: "0.2-ex35"
titre: "Publier son dépôt : URL SSH et premier push"
module: "0.2"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Publier son dépôt : URL SSH et premier push

**Objectif évalué** : O6 (publier son code sur GitHub) : écrire l'URL SSH d'un dépôt GitHub, relier ton dépôt au remote `origin` et faire le premier push avec `git push -u origin main`.

## Contexte

À Lomé, Aïcha et Koffi construisent le site de la coopérative de karité de Kara. Aïcha prépare aussi la boutique en ligne de la coopérative, dans son dépôt `kara-boutique`.

Elle veut la publier sur GitHub. Mais deux erreurs l'ont déjà ralentie. Une fois, elle a copié l'URL HTTPS de la page du dépôt, au lieu de l'URL SSH. Une autre fois, son `origin` visait un autre dépôt, à cause d'une faute de frappe. Elle écrit deux fonctions Python pour ne plus se tromper.

Tu as besoin de deux leçons du chapitre 9 : « Se connecter à GitHub avec une clé SSH », puis « Envoyer et récupérer ton travail : push et pull ».

## Pas de GitHub dans les tests : un dépôt nu

Les tests ne se connectent jamais à GitHub, et n'utilisent pas ta connexion. Un dépôt « nu » joue le rôle de GitHub. Un dépôt nu n'a pas de dossier de travail : il garde seulement l'historique, comme les dépôts des serveurs. `git init --bare` en crée un.

L'URL d'un dépôt nu est simplement son chemin sur le disque. Toutes les autres commandes restent celles que tu taperais avec GitHub. Tu peux essayer, sans connexion, dans ton dossier personnel :

```bash
cd ~
git init --bare -b main github-essai.git
```

Le chemin `~/github-essai.git` remplace alors une URL comme `git@github.com:ton-pseudo/kara-github.git`. Si ce dossier existe déjà, choisis un autre nom.

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["remote"])` renvoie les noms des remotes du dépôt. Le starter donne aussi trois constantes : `HTTPS_PREFIX`, `SSH_PREFIX` et `ALLOWED`. Elles sont décrites plus bas.

Quelques commandes utiles, que tu peux essayer dans ton dépôt d'essai `kara-github` :

| Commande | Ce qu'elle fait |
| --- | --- |
| `git rev-parse --verify refs/heads/main` | affiche le hash du bout de `main` ; une erreur si `main` n'existe pas encore (aucun commit) |
| `git remote` | affiche le nom de chaque remote, un par ligne ; rien du tout s'il n'y en a aucun |
| `git remote get-url origin` | affiche l'URL du remote `origin` ; une erreur s'il n'existe pas |
| `git remote add origin <url>` | crée le remote `origin` avec cette URL ; une erreur s'il existe déjà |
| `git push -u origin main` | envoie `main` vers `origin`, et retient `origin/main` comme branche amont de `main` |
| `git rev-parse --abbrev-ref main@{upstream}` | affiche la branche amont de `main`, par exemple `origin/main` ; une erreur si `main` n'en a pas |

La dernière commande ne sert pas dans ta fonction. Elle te permet de vérifier, à la main, l'effet de `-u`. Les tests l'utilisent.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions.

### 1. `https_to_ssh(url)`

Cette fonction reçoit l'URL HTTPS d'un dépôt GitHub, et renvoie son URL SSH. C'est du pur Python, sans Git.

Les formes acceptées sont :

- `https://github.com/<compte>/<depot>` ;
- la même, terminée par `.git` ;
- l'une ou l'autre, terminée par un `/`.

Chacune devient `git@github.com:<compte>/<depot>.git`. Le `.git` n'apparaît qu'une fois, à la fin.

La fonction suit ces étapes :

1. **Le début.** L'URL doit commencer exactement par `HTTPS_PREFIX`, c'est-à-dire `https://github.com/`. Sinon, lève `ValueError`. Le `/` après `github.com` compte : `https://github.com.example.org/…` est un autre site.
2. **La fin.** Dans ce qui suit `HTTPS_PREFIX`, retire un `/` final s'il y en a un. Retire ensuite un `.git` final s'il y en a un. Ne touche pas à un `.git` placé ailleurs : `kara.github.io` reste `kara.github.io`.
3. **Les deux parties.** Découpe le reste avec `.split("/")`. Tu dois obtenir exactement deux morceaux, le compte puis le dépôt, et aucun ne doit être vide. Sinon, lève `ValueError`.
4. **Les caractères.** Chaque caractère du compte et du dépôt doit se trouver dans `ALLOWED` : lettres sans accent, chiffres, `-`, `_` et `.`. Sinon, lève `ValueError`. Une espace, un `?` ou un `é` sont donc refusés.
5. **Le résultat.** Renvoie `SSH_PREFIX` (`git@github.com:`), puis le compte, un `/`, le dépôt et `.git`. Garde les majuscules telles quelles.

Une URL déjà en SSH est **refusée** avec `ValueError`, comme toute URL qui ne commence pas par `https://github.com/`. Cette fonction convertit ; elle ne recopie pas.

Pour ces étapes, quelques outils de Python :

- `texte.startswith("abc")` et `texte.endswith("abc")` répondent `True` ou `False` (chapitre 3 du module 0.1) ;
- le découpage (*slicing*) du chapitre 6 marche aussi sur le texte : `texte[3:]` enlève les 3 premiers caractères, `texte[:-1]` enlève le dernier ;
- `texte.removesuffix(".git")` renvoie le texte sans `.git` à la fin, seulement s'il s'y trouvait ;
- `caractere in ALLOWED` répond `True` si ce caractère fait partie du texte `ALLOWED`.

### 2. `publish_repo(repo_dir, url)`

Cette fonction publie la branche `main` du dépôt `repo_dir` vers le remote `origin`. `url` est l'adresse du dépôt GitHub : une URL SSH, ou le chemin d'un dépôt nu.

La fonction suit ces étapes, dans l'ordre :

1. **La branche `main`.** Si `main` n'existe pas, lève `ValueError`. C'est le cas d'un dépôt sans commit (erreur `src refspec main does not match any` de la leçon). Fais ce refus en premier : rien ne bouge.
2. **Le remote `origin`.** Regarde si un remote s'appelle `origin`.
   - S'il n'existe pas, ajoute-le avec `url`. Les autres remotes, comme `upstream`, ne comptent pas.
   - S'il existe avec exactement la même URL, garde-le.
   - S'il existe avec une autre URL, lève `ValueError`, **sans rien modifier** : pas de `git remote set-url`, pas de push. C'est à toi de vérifier l'URL, puis de la changer à la main si besoin.
3. **Le push.** Lance `git push -u origin main`. Pousse `main`, et seulement `main`, même si tu es sur une autre branche. Ne change pas de branche. N'utilise jamais `--force`.
4. **Le résultat.** Renvoie l'URL d'`origin`, celle qui a servi au push.

Si Git refuse le push, `_run_git` lève déjà `ValueError` : laisse-la remonter, sans `except`. Git refuse par exemple quand le dépôt GitHub a un commit que ton dépôt n'a pas. C'est le cas d'un dépôt créé sur GitHub avec un README : la leçon conseille justement de ne rien cocher. Le remote `origin` reste alors en place. La fonction ne règle pas ce refus : c'est à toi de le faire, à la main.

Après un push réussi, le dépôt GitHub contient `main`, sur le même commit que ton `main`. Et `git rev-parse --abbrev-ref main@{upstream}` répond `origin/main`.

## Exemples

```python
>>> https_to_ssh("https://github.com/koffi-kara-exemple/site-karite")
'git@github.com:koffi-kara-exemple/site-karite.git'
>>> https_to_ssh("https://github.com/koffi-kara-exemple/site-karite.git/")
'git@github.com:koffi-kara-exemple/site-karite.git'
>>> https_to_ssh("git@github.com:koffi-kara-exemple/site-karite.git")
ValueError: 'git@github.com:koffi-kara-exemple/site-karite.git' n'est pas une URL HTTPS de GitHub : …
```

Pour essayer `publish_repo`, prends un dépôt neuf, sans remote. Ton dépôt `kara-github` a sans doute déjà son `origin` vers GitHub. Crée par exemple `kara-publier`, avec un commit (choisis un autre nom si ce dossier existe déjà) :

```bash
cd ~
git init -b main kara-publier
cd kara-publier
echo "# Boutique de la coopérative de Kara" > README.md
git add README.md
git commit -m "Accueil de la boutique"
```

Puis, en Python, avec le dépôt nu `github-essai.git` créé plus haut :

```python
>>> from pathlib import Path
>>> essai = str(Path.home() / "github-essai.git")
>>> publish_repo(Path.home() / "kara-publier", essai)
'/home/awa/github-essai.git'
>>> publish_repo(Path.home() / "kara-publier", "git@github.com:ton-pseudo/kara-publier.git")
ValueError: Le remote origin existe déjà avec l'URL '/home/awa/github-essai.git', …
```

Le chemin montre ton dossier personnel. Le second appel refuse avant tout push : il ne se connecte pas à GitHub. Ton message d'erreur peut être différent : il doit seulement être en français et clair. Ensuite, dans `kara-publier`, `git status` affiche `Your branch is up to date with 'origin/main'`.

Avec ton vrai compte GitHub, les deux fonctions s'enchaînent : `publish_repo(dossier, https_to_ssh(url_copiee))`. Le push passe alors par ta clé SSH, comme dans la leçon.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/35-publier-son-depot
```

Les tests créent leurs propres dépôts dans un dossier temporaire, dont les dépôts nus qui jouent GitHub. Ils ne touchent ni à tes dépôts d'essai, ni à GitHub. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
