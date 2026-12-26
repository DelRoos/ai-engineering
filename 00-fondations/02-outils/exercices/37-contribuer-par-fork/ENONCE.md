---
id: "0.2-ex37"
titre: "Préparer une contribution dans le clone d'un fork"
module: "0.2"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Préparer une contribution dans le clone d'un fork

**Objectif évalué** : O6 (publier son code sur GitHub et ouvrir une pull request) : préparer une branche dans le clone d'un fork, la pousser vers le fork avec sa branche amont, et savoir quoi choisir dans le formulaire de pull request.

## Contexte

À Lomé, Koffi et Aïcha construisent le site de la coopérative de karité de Kara. Seul Koffi écrit dans son dépôt. Aïcha a donc fait un fork, puis l'a cloné sur son PC. Dans ce clone, `origin` est son fork.

Pour chaque nouvelle page, elle refait les mêmes gestes : `main` à jour, une branche, un commit, un push. Un jour, elle a créé une branche depuis une autre, et sa PR contenait un commit de trop. Une autre fois, elle a oublié `-u`. Elle écrit donc une fonction Python qui fait tout, dans le bon ordre.

Tu as besoin de la leçon « Fork et pull request » du chapitre 9. Tu as aussi besoin de `.write_text()`, vu au chapitre 13 du module 0.1 (« Les fichiers »).

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["rev-parse", "HEAD"])` renvoie le hash complet du commit actuel.

Les commandes utiles, que tu connais presque toutes :

| Commande | Ce qu'elle fait |
| --- | --- |
| `git status --porcelain` | une ligne par fichier modifié ou non suivi (`??`) ; rien du tout si le working tree est propre |
| `git branch --list <branche>` | affiche la branche si elle existe ; rien du tout sinon |
| `git switch main` | se place sur `main` |
| `git pull` | sur `main`, rapporte les nouveaux commits du `main` de `origin`, sa branche amont |
| `git switch -c <branche>` | crée la branche depuis le commit actuel et se place dessus |
| `git add <fichier>` puis `git commit -m <message>` | fait le commit du fichier |
| `git push -u origin <branche>` | envoie la branche vers `origin` et règle sa branche amont, `origin/<branche>` |

Avec `_run_git`, chaque mot de la commande est un élément de la liste. Le message du commit est un seul élément, même s'il contient des espaces.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la fonction :

```python
def prepare_contribution(
    repo_dir: Path | str,
    branch: str,
    file_name: str,
    content: str,
    message: str,
    head_fork: str,
) -> dict[str, str]:
```

- `repo_dir` est le dossier du clone du fork. Son remote `origin` est le fork.
- `branch` est le nom de la nouvelle branche.
- `file_name` est le nom d'un fichier, à la racine du dépôt. Il peut être nouveau ou exister déjà.
- `content` est le texte complet à écrire dans ce fichier.
- `message` est le message du commit.
- `head_fork` est le nom du fork sur GitHub, par exemple `aicha-kara-exemple/site-karite`.

### 1. Les refus

La fonction lève `ValueError`, **sans rien changer**, dans trois cas :

1. `branch` vaut `"main"` : une contribution vit sur sa propre branche.
2. Le working tree n'est pas propre : `git status --porcelain` affiche au moins une ligne. Un fichier non suivi compte aussi.
3. La branche `branch` existe déjà dans le clone.

Fais ces trois vérifications **avant** toute autre commande. En cas de refus, tu restes sur ta branche de départ, et `origin/main` ne bouge pas.

### 2. La contribution

Ensuite, refais les gestes de la leçon, dans cet ordre :

1. Place-toi sur `main`, puis mets-le à jour avec `git pull`. Tu peux être sur une autre branche au départ.
2. Crée la branche `branch` et place-toi dessus.
3. Écris `content` dans le fichier `file_name` du dépôt, avec `.write_text(content, encoding="utf-8")`.
4. Fais le commit de ce seul fichier, avec le message `message`.
5. Pousse la branche vers `origin` avec `-u`.

Si Git refuse une commande (par exemple le push), la fonction lève `ValueError`. `_run_git` le fait déjà : laisse cette erreur remonter, sans `except`.

Le `main` du clone et celui du fork ne reçoivent pas ce commit. Le dépôt de Koffi ne change pas. À la fin, tu restes sur `branch`.

### 3. Ce que la fonction renvoie

Elle renvoie un dictionnaire avec les trois choix du formulaire de pull request, page « compare across forks » :

| Clé | Valeur | Menu du formulaire |
| --- | --- | --- |
| `"base"` | `"main"` | « base branch », chez Koffi |
| `"head_fork"` | la valeur de `head_fork` | « head fork » |
| `"compare"` | la valeur de `branch` | « compare branch » |

## Exemple

Dans le clone du fork d'Aïcha. Les comptes sont inventés : lis cet exemple sans le taper.

```python
>>> from pathlib import Path
>>> clone = Path.home() / "site-karite"
>>> prepare_contribution(
...     clone, "page-equipe", "equipe.md",
...     "L’équipe de la coopérative de Kara\n",
...     "Ajoute la page de l’équipe", "aicha-kara-exemple/site-karite",
... )
{'base': 'main', 'head_fork': 'aicha-kara-exemple/site-karite', 'compare': 'page-equipe'}
>>> prepare_contribution(
...     clone, "main", "equipe.md", "Brouillon\n", "Essai", "aicha-kara-exemple/site-karite"
... )
ValueError: On ne prépare pas une contribution sur main : choisis un nom de branche à part.
```

Le texte de ton erreur peut être différent. Après le premier appel, `git status` dans le clone affiche `Your branch is up to date with 'origin/page-equipe'`. `git branch -vv` montre `[origin/page-equipe]` à côté de la branche.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/37-contribuer-par-fork
```

Les tests n'utilisent ni GitHub ni Internet. Dans un dossier temporaire, ils créent trois dépôts :

- un dépôt nu qui joue le dépôt de Koffi sur GitHub. Un dépôt nu (*bare repository*) n'a pas de working tree : il ne garde que l'historique, comme un dépôt sur GitHub ;
- un deuxième dépôt nu, sa copie, qui joue le fork d'Aïcha ;
- un clone du fork, qui joue le PC d'Aïcha. Son `origin` est le fork. Il a aussi un remote `upstream`, le dépôt de Koffi : ta fonction ne doit pas pousser vers lui.

Sur le fork, Aïcha a corrigé un fichier de `main` en ligne, sur GitHub : son clone n'a pas encore ce commit. Les tests ne touchent pas à tes dépôts. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
