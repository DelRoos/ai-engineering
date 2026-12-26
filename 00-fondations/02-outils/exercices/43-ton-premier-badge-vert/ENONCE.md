---
id: "0.2-ex43"
titre: "Exercice clé : ton premier badge vert"
module: "0.2"
objectifs: [O6]
difficulte: 3
type: exercice-cle
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Exercice clé : ton premier badge vert

**Objectif évalué** : O6 (publier son code sur GitHub et lire le résultat de GitHub Actions) : forker le dépôt de la formation, y pousser tes exercices et obtenir un premier badge vert.

## Contexte

À Lomé, Koffi montre à la présidente de la coopérative le badge vert du site de Kara. Aïcha veut la même preuve pour ses exercices de la formation. À chaque push, GitHub relancera `check.py` et affichera le résultat. Toute personne qui visite son dépôt pourra le voir.

Tu vas faire comme elle, avec ton propre travail. L'exercice a deux parties :

1. **Sur ton PC, sans connexion.** Tu écris trois fonctions Python. `check.py` les vérifie.
2. **Sur GitHub, pour de vrai.** Tu fais ton fork, tu pousses tes exercices et tu obtiens le badge.

`check.py` ne voit que la première partie. Il ne se connecte pas à GitHub : il **ne peut pas savoir** si ton badge est vert. C'est toi qui le vérifies, avec la liste à cocher de la fin.

Tu as besoin des leçons du chapitre 10 sur GitHub Actions et sur les tests à chaque push. Du chapitre 9, garde sous la main celles sur la clé SSH, le fork et `upstream`.

## Partie 1 : trois fonctions, vérifiées par `check.py`

Ouvre `starter/exercice.py`. Quatre constantes y sont prêtes : `BRANCH`, `WORKFLOW_FILE`, `WORKFLOW_PATH` et `ALLOWED`. Deux fonctions d'aide aussi, à ne pas changer :

- `_run_git(repo_path, args)` lance `git` avec la liste `args` dans ce dossier. Elle renvoie ce que Git affiche, et lève `ValueError` si Git répond par une erreur.
- `_simplify_url(url)` donne la même écriture à toutes les adresses d'un même dépôt. L'adresse SSH et l'adresse HTTPS de ton fork deviennent donc égales.

### 1. `build_workflow(exercises)`

`exercises` est une liste de chemins d'exercices, écrits depuis la racine du dépôt. La fonction renvoie le **texte** du fichier `mes-exercices.yml`. Elle n'écrit aucun fichier.

Vérifie d'abord les chemins. Lève `ValueError` dans ces cas :

- la liste est vide ;
- un chemin est vide, ou commence par `/` : le dossier `/home/awa/…` n'existe pas chez GitHub ;
- un chemin contient un caractère absent de `ALLOWED`, comme une espace, `~` ou `\`.

Le workflow ressemble à `tests.yml`, de la leçon « Lancer tes tests à chaque push ». Voici ce qu'il doit contenir :

| Élément | Valeur attendue |
| --- | --- |
| `name` | `Mes exercices` |
| event | seulement `push`, limité à la branche `mes-exercices` ; pas de `pull_request` |
| `permissions` | `contents: read`, rien d'autre |
| job | un seul, nommé par exemple `exercices`, sur `ubuntu-latest` |
| step 1 | l'action `actions/checkout@v7` |
| step 2 | l'action `actions/setup-python@v7`, avec Python `"3.14"`, entre guillemets |
| step 3 | `python -m pip install -r outils/requirements.txt` |
| steps suivants | un step par exercice, dans l'ordre de la liste |

Chaque step d'exercice lance exactement `python outils/check.py <chemin>`. Tu peux lui donner un `name`, par exemple `Tester <chemin>`.

Pourquoi `outils/requirements.txt` ? Le dépôt de la formation range là les packages de `check.py`, et non à la racine. Et pourquoi `check.py` suffit-il ? Il renvoie `0` si l'exercice est réussi, `1` s'il échoue, `2` si le chemin est mauvais. Avec `1` ou `2`, le step est rouge.

Les tests lisent ton texte avec PyYAML, une bibliothèque Python qui transforme du YAML en dictionnaires et en listes. Elle est déjà installée avec les outils de la formation. Les tests regardent donc la structure, pas tes lignes vides ni tes commentaires. Un détail : PyYAML lit la clé `on` comme `True`, à cause d'une ancienne règle de YAML. Les tests en tiennent compte. Écris bien `on:`, car c'est ce que GitHub attend.

### 2. `build_badge(account, repo)`

La fonction renvoie le badge de `mes-exercices.yml`, **pour la branche `mes-exercices`**. C'est une image Markdown, sur une seule ligne. La leçon sur GitHub Actions explique son adresse, morceau par morceau, et le `?branch=` de la fin. Le texte alternatif est libre, mais pas vide.

Lève `ValueError` si `account` ou `repo` est vide. Fais de même si `account` est `DelRoos`, le compte du dépôt d'origine. Majuscules et minuscules ne comptent pas : `delroos` est refusé aussi.

### 3. `find_missing(repo_dir, fork_url, original_url)`

La fonction regarde si un clone est prêt, sans connexion et **sans rien changer**. Elle renvoie la liste des points qui manquent, dans l'ordre de ce tableau. La liste est vide si tout est prêt.

| Point | Il manque si… |
| --- | --- |
| `"origin"` | le remote `origin` n'existe pas, ou ne désigne pas `fork_url` |
| `"upstream"` | le remote `upstream` n'existe pas, ou ne désigne pas `original_url` |
| `"branche"` | la branche locale `mes-exercices` n'existe pas |
| `"workflow"` | le dernier commit de `mes-exercices` ne contient pas `WORKFLOW_PATH` |
| `"push"` | `origin/mes-exercices` n'existe pas, ou n'est pas au même commit que `mes-exercices` |

Trois précisions :

- Compare toujours les adresses après `_simplify_url`.
- Si la branche locale n'existe pas, les points `"branche"`, `"workflow"` et `"push"` manquent tous les trois.
- Le clone peut être sur une autre branche, comme `main`. Regarde le dernier commit de `mes-exercices`, pas les fichiers du dossier.

Avant tout cela, lève `ValueError` si `repo_dir` ne contient pas `.git`. Fais de même si `fork_url` et `original_url` désignent le même dépôt. Si Git répond par une erreur, laisse remonter celle de `_run_git`.

Les commandes utiles :

| Commande | Ce qu'elle fait |
| --- | --- |
| `git remote` | affiche le nom de chaque remote, un par ligne |
| `git remote get-url origin` | affiche l'adresse d'`origin` ; une erreur s'il n'existe pas |
| `git branch --list mes-exercices` | affiche la branche si elle existe ; sinon rien, sans erreur |
| `git branch -r --list origin/mes-exercices` | pareil, pour la branche de suivi d'`origin` |
| `git ls-tree --name-only mes-exercices <fichier>` | affiche le chemin du fichier s'il est dans le dernier commit de la branche ; sinon rien, sans erreur |
| `git rev-parse mes-exercices` | affiche le hash du dernier commit de la branche ; une erreur si elle n'existe pas |

### Exemples

```python
>>> build_badge("aicha-kara-exemple", "ai-engineering")
'![Mes exercices](https://github.com/aicha-kara-exemple/ai-engineering/actions/workflows/mes-exercices.yml/badge.svg?branch=mes-exercices)'
>>> build_workflow([])
ValueError: …
>>> find_missing(
...     "/home/awa/projets/ai-engineering",
...     "git@github.com:aicha-kara-exemple/ai-engineering.git",
...     "https://github.com/DelRoos/ai-engineering.git",
... )
['origin', 'upstream', 'branche', 'workflow', 'push']
```

Le dernier résultat est celui d'un clone du module 0.0, avant la partie 2. Le texte des erreurs est à toi : écris-le en français.

### Vérifier la partie 1

Depuis la racine du dépôt, avec `.venv` activé :

```bash
python outils/check.py 00-fondations/02-outils/exercices/43-ton-premier-badge-vert
```

Les tests créent leurs dépôts dans un dossier temporaire. Ils ne touchent ni à ton clone, ni à GitHub. Passe à la partie 2 quand tout est réussi : elle se sert de tes fonctions.

## Partie 2 : ton vrai badge, sur GitHub

Il te faut un compte GitHub et ta clé SSH (chapitre 9), et une connexion. Tu n'as rien de lourd à télécharger : tu envoies seulement tes commits. L'installation et les tests se font chez GitHub, gratuitement pour un dépôt public (relevé le 26 décembre 2026).

L'interface est décrite d'après la documentation de GitHub, en décembre 2026. Un libellé peut avoir un peu changé. Remplace partout `ton-pseudo` par ton nom d'utilisateur GitHub.

Quatre règles pour toute la suite :

- Ton travail vit dans les dossiers `starter/`, sur la branche `mes-exercices`. **Jamais sur `main`.**
- `main` reste une copie du dépôt de la formation. Un push sur `main` lance un autre workflow, « Vérifier le contenu », fait pour les auteurs.
- N'ouvre **pas** de pull request vers `DelRoos/ai-engineering`. Tes réponses ne sont pas une contribution au cours.
- Ton fork est **public**. N'y mets ni mot de passe, ni clé, ni donnée personnelle.

### Étape 1 : regarder où tu en es

Travaille dans le dossier qui contient déjà tes exercices, celui du module 0.0. Ne clone rien et n'efface rien.

```bash
cd ~/projets/ai-engineering
source .venv/bin/activate
git status
git remote -v
git config user.email
```

- `git status` liste tes fichiers `starter/` modifiés : c'est ton travail, pas encore enregistré dans un commit. S'il affiche `nothing to commit`, il est déjà dans des commits, ou tu n'as rien changé.
- `git remote -v` montre l'adresse d'`origin`. Note-la pour l'étape 4.
- La dernière commande doit montrer ton adresse noreply (leçon sur le compte GitHub). Tes commits seront publics.

### Étape 2 : mettre ton travail à l'abri sur `mes-exercices`

On commence par là : une fois dans un commit, ton travail ne peut plus être écrasé par la suite.

```bash
git switch -c mes-exercices
git add 00-fondations/*/exercices/*/starter
git status
```

`git switch -c` crée la branche et garde toutes tes modifications. Tu dois lire `Switched to a new branch 'mes-exercices'`. Les jokers `*` de `git add` désignent les dossiers `starter/` de tous les exercices.

Lis la liste `Changes to be committed`. Tu dois y voir seulement des fichiers de `starter/`, sans rien de secret. Ensuite :

```bash
git commit -m "Mes exercices de l'étape 0"
```

- **Git répond `a branch named 'mes-exercices' already exists`** : place-toi dessus avec `git switch mes-exercices`, puis reprends à `git add`. Si Git refuse ce changement de branche, rien n'est perdu : il protège tes modifications. Reste où tu es et lance `git switch -c mes-exercices-2`, puis `git add` et `git commit`. Ensuite, `git switch mes-exercices` et `git merge mes-exercices-2`. Un conflit se règle comme au chapitre 7.
- **Git répond `nothing to commit`** : ton travail est déjà dans des commits. Continue.
- **Tu avais fait des commits sur `main`** : ils sont aussi dans `mes-exercices`, qui part de là. Ne pousse pas `main`. Pour le remettre propre plus tard, suis la leçon sur `upstream`, erreur « git merge --ff-only refuse ».
- **Un fichier du cours apparaît sous `Changes not staged for commit`** : laisse-le ainsi, il ne partira pas.

À partir de maintenant, si tu tapes `git switch main`, tes `starter/` redeviennent vides. C'est normal : ton travail est sur l'autre branche. `git switch mes-exercices` le fait revenir.

### Étape 3 : faire ton fork

Tu as déjà un fork de ce dépôt ? Garde-le, n'en crée pas un second, et passe à l'étape 4.

Sinon, connecte-toi à GitHub et ouvre `https://github.com/DelRoos/ai-engineering`.

1. En haut à droite, clique sur « Fork ».
2. Dans « Owner », choisis ton compte. Garde le nom `ai-engineering`.
3. Coche « Copy the main branch only », puis clique sur « Create fork ».

Tu dois arriver sur `https://github.com/ton-pseudo/ai-engineering`. Le nom du dépôt d'origine est écrit sous celui de ton fork.

### Étape 4 : relier ton clone à ton fork

Tu ne clones pas ton fork : ton travail est déjà dans ton dossier. Tu changes seulement les adresses. À la fin, `origin` est ton fork, et `upstream` le dépôt de la formation.

Cherche ta ligne d'après le `git remote -v` de l'étape 1. Seules les commandes de ta ligne sont à taper.

| Ce que tu as | Ce que tu fais |
| --- | --- |
| Cas A : `origin` est `DelRoos`, pas d'`upstream` (le clone du module 0.0) | les deux commandes ci-dessous |
| Cas B : `origin` est `DelRoos`, et `upstream` aussi | `git remote set-url origin git@github.com:ton-pseudo/ai-engineering.git` |
| Cas C : `origin` est ton fork, pas d'`upstream` | `git remote add upstream https://github.com/DelRoos/ai-engineering.git` |
| Cas D : `origin` est ton fork, `upstream` est `DelRoos` | rien |

Le cas A, le plus courant :

```bash
git remote rename origin upstream
git remote add origin git@github.com:ton-pseudo/ai-engineering.git
```

`git remote rename` change le nom d'un remote, et garde son adresse. `git remote set-url` fait l'inverse : il garde le nom et change l'adresse. Aucune de ces commandes ne touche à tes fichiers.

Dans les cas C et D, regarde aussi la forme de l'adresse d'`origin`. Si elle commence par `https://`, passe-la en SSH avec la commande du cas B. Si ton fork porte un autre nom, mets ce nom dans l'adresse.

Vérifie avec `git remote -v`. Dans le cas A, tu dois lire :

```text
origin	git@github.com:ton-pseudo/ai-engineering.git (fetch)
origin	git@github.com:ton-pseudo/ai-engineering.git (push)
upstream	https://github.com/DelRoos/ai-engineering.git (fetch)
upstream	https://github.com/DelRoos/ai-engineering.git (push)
```

L'adresse d'`upstream` peut rester en HTTPS : tu ne fais qu'y lire un dépôt public. Teste enfin la connexion à ton fork :

```bash
git fetch origin
```

Aucune ligne `fatal:` ou `error:` ne doit s'afficher. `Permission denied (publickey)` ? Reprends la leçon sur la clé SSH. `Repository not found` ? Relis ton pseudo et le nom du fork.

### Étape 5 : activer Actions dans ton fork

Fais-le **avant** de pousser. Dans un fork, les workflows ne tournent pas par défaut.

Sur la page de **ton** fork, clique sur l'onglet « Actions », sous le nom du dépôt. Vérifie en haut de la page que tu es bien chez `ton-pseudo`. GitHub te propose alors d'activer les workflows : accepte. (Le texte exact du bouton n'est pas dans la documentation que nous avons lue.)

GitHub ne te propose rien, et la page montre une liste de workflows ? Actions est sans doute déjà activé. L'étape 8 te le confirmera.

### Étape 6 : écrire le workflow

Choisis au moins deux exercices **finis** : celui-ci et un autre. Vérifie chacun sur ton PC :

```bash
python outils/check.py 00-fondations/02-outils/exercices/43-ton-premier-badge-vert
python outils/check.py 00-fondations/02-outils/exercices/35-publier-son-depot
```

Tu dois lire une ligne `✓` pour chacun. Un seul exercice raté rendrait le badge rouge : retire-le de ta liste, ou finis-le.

Le script `mon_badge.py`, à côté de cet énoncé, se sert de tes trois fonctions. Donne-lui ta liste, séparée par des espaces. Le `\` coupe une commande longue en deux lignes :

```bash
python 00-fondations/02-outils/exercices/43-ton-premier-badge-vert/mon_badge.py workflow \
  00-fondations/02-outils/exercices/43-ton-premier-badge-vert \
  00-fondations/02-outils/exercices/35-publier-son-depot
```

Tu dois lire `Fichier écrit : .github/workflows/mes-exercices.yml`. Ouvre ce fichier dans VS Code et relis-le. Ne touche pas à `verifier.yml`, son voisin.

Tout ce que GitHub teste doit être dans un commit, ton exercice 43 compris :

```bash
git branch --show-current
git add 00-fondations/*/exercices/*/starter .github/workflows/mes-exercices.yml
git status
git commit -m "Workflow de mes exercices"
```

La première commande doit afficher `mes-exercices`.

### Étape 7 : pousser

```bash
git push -u origin mes-exercices
```

Tu dois lire `* [new branch]`, puis `branch 'mes-exercices' set up to track 'origin/mes-exercices'`.

- **`! [rejected] … (fetch first)`** : ton fork a déjà une branche `mes-exercices`, avec des commits que tu n'as pas ici. Lance `git pull --no-rebase origin mes-exercices`, règle un conflit éventuel, puis repousse. Jamais `--force`.
- **Git te demande un nom d'utilisateur, ou GitHub refuse la permission** : lance `git remote -v`. `origin` est sans doute encore en HTTPS, ou désigne `DelRoos`. Reviens à l'étape 4.

GitHub peut afficher un bandeau « Compare & pull request ». Ne clique pas dessus.

### Étape 8 : lire le résultat

Sur la page de ton fork, ouvre l'onglet « Actions ». À gauche, clique sur « Mes exercices », puis sur l'exécution « Workflow de mes exercices ». Ouvre le job `exercices`.

Attends la fin. Chaque step doit avoir une coche verte, dont un step par exercice. Si tu vois une croix rouge, va à « Le badge est rouge », plus bas.

### Étape 9 : afficher le badge

Crée un fichier à toi, `MES-EXERCICES.md`, à la racine. Ne mets pas le badge dans le `README.md` du cours : une mise à jour de la formation créerait un conflit.

```bash
echo "# Mes exercices" > MES-EXERCICES.md
echo "" >> MES-EXERCICES.md
python 00-fondations/02-outils/exercices/43-ton-premier-badge-vert/mon_badge.py badge ton-pseudo >> MES-EXERCICES.md
cat MES-EXERCICES.md
```

Ton fork s'appelle autrement qu'`ai-engineering` ? Ajoute son nom après ton pseudo. Vérifie la dernière ligne affichée : c'est l'image Markdown du badge. Puis envoie le fichier :

```bash
git add MES-EXERCICES.md
git commit -m "Badge de mes exercices"
git push
```

Ce push relance le workflow. Attends sa fin dans l'onglet « Actions ». Va ensuite sur la page principale de ton fork. Ouvre le menu des branches, en haut de la liste des fichiers : il indique sans doute `main`. Choisis `mes-exercices`, puis clique sur `MES-EXERCICES.md`. Ton badge doit être vert.

### Étape 10 : vérifier et cocher

Cette commande vérifie ton clone avec ta fonction `find_missing`, sans connexion :

```bash
python 00-fondations/02-outils/exercices/43-ton-premier-badge-vert/mon_badge.py verifier ton-pseudo
```

Elle doit afficher `✓ Ton clone est prêt.` Sinon, chaque ligne `✗` te renvoie à une étape. Ajoute là aussi le nom de ton fork s'il est différent.

Elle ne voit pas GitHub. Coche donc toi-même :

- [ ] `check.py` réussit sur cet exercice.
- [ ] `mon_badge.py verifier` n'affiche aucune ligne `✗`.
- [ ] Dans l'onglet « Actions » de **mon** fork, la dernière exécution de « Mes exercices » est verte.
- [ ] Dans ce job, je vois un step pour chaque exercice de ma liste.
- [ ] Le badge de `MES-EXERCICES.md` est vert, sur la branche `mes-exercices`.
- [ ] Je n'ai rien poussé sur `main`, et je n'ai ouvert aucune pull request vers `DelRoos`.

Tout est coché ? L'exercice clé du module est réussi. Sois honnête avec toi-même : personne d'autre ne contrôle cette liste.

## Si le badge n'est pas vert

### Le badge est rouge

Ouvre l'exécution, puis le job `exercices`. Le step en échec est déjà déplié. Son nom te dit où chercher :

| Step en échec | Cause probable | Ce que tu fais |
| --- | --- | --- |
| `setup-python` | version mal écrite | revois `build_workflow` et les guillemets de `"3.14"` |
| installation | mauvais chemin du fichier de packages | il faut `outils/requirements.txt` |
| un exercice, avec `✗ …` | les tests échouent sur la version poussée | lance `git status` : ton code est-il dans un commit ? Puis relance `check.py` sur ton PC |
| un exercice, avec `Aucun exercice trouvé` | chemin faux (code `2`) | corrige ta liste, et recrée le fichier comme à l'étape 6 |
| aucun step n'a tourné | fichier YAML invalide | recrée le fichier avec `mon_badge.py`, sans le modifier à la main |

Corrige sur ton PC, fais un commit et pousse. Relancer l'ancienne exécution ne suffit pas : elle reprendrait le même commit.

### Aucune exécution, ou badge absent

Vérifie dans cet ordre :

1. **Actions est-il activé dans ton fork ?** Refais l'étape 5. Un push fait avant l'activation n'a rien lancé. Il en faut un nouveau : fais l'étape 9, ou ajoute une ligne à `MES-EXERCICES.md`, puis commit et push.
2. **Le workflow est-il désactivé ?** Dans « Actions », clique sur « Mes exercices » à gauche. Si tu vois « Enable workflow », clique dessus, puis pousse un commit.
3. **Le fichier est-il parti ?** Lance `mon_badge.py verifier ton-pseudo`. Lis les lignes `workflow` et `push`.
4. **L'adresse du badge est-elle juste ?** Elle contient ton pseudo, le nom de ton fork, `mes-exercices.yml` et `?branch=mes-exercices`.
5. **Regardes-tu la bonne branche ?** `MES-EXERCICES.md` n'existe pas sur `main`.

Le badge montre encore l'ancien état ? Attends la fin de l'exécution, puis recharge la page. En cas de doute, l'onglet « Actions » fait foi.

## Et ensuite

Pour chaque nouvel exercice fini, reste sur `mes-exercices`. Relance `mon_badge.py workflow` avec la liste **complète**, car il remplace le fichier. Puis `git add`, `git commit` et `git push`, comme aux étapes 6 et 7.

Pour recevoir les mises à jour de la formation, fais d'abord un commit de ton travail. Puis :

```bash
git switch main
git fetch upstream
git merge --ff-only upstream/main
git push origin main
git switch mes-exercices
git merge main
```

Le push de `main` envoie seulement les commits de la formation. Il lance « Vérifier le contenu », qui teste les solutions du cours, pas les tiennes. Ton badge n'en dépend pas.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
