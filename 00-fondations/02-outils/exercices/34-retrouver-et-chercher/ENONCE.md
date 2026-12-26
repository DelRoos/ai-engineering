---
id: "0.2-ex34"
titre: "Retrouver un commit perdu et chercher dans une version passée"
module: "0.2"
objectifs: [O4]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Retrouver un commit perdu et chercher dans une version passée

**Objectif évalué** : O4 (enregistrer l'historique d'un projet avec Git et revenir en arrière) : retrouver un commit perdu avec le reflog, et chercher un texte dans une version passée avec `git grep`.

## Contexte

À Lomé, Koffi et Aïcha construisent le site de la coopérative de karité de Kara.

- Koffi a effacé un commit par erreur, avec `git reset --hard`. Aïcha, elle, a supprimé une branche avec `git branch -D`. Dans les deux cas, plus aucune branche ne mène au commit. Il faut le retrouver dans le reflog et lui redonner un nom.
- La présidente demande où l'ancien prix apparaissait dans la version publiée, marquée `v1.0`. Aïcha veut la réponse sous forme de liste, pour la relire dans Python.

Tu écris deux fonctions Python qui pilotent Git pour eux.

Tu as besoin de deux leçons du chapitre 8 : « Récupérer un travail perdu : reflog » et « Chercher dans tout un dépôt : git grep ». L'option `--format` vient de la leçon « Fouiller l'historique ».

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_dir, args)`. Ne la change pas. Elle lance `git` avec la liste `args`, dans le dossier `repo_dir`. Elle ne lève jamais d'erreur. Elle renvoie un résultat avec trois attributs :

- `returncode` : le code de sortie de Git, `0` s'il a réussi, un autre nombre sinon ;
- `stdout` : le texte que Git affiche ;
- `stderr` : les messages d'erreur de Git.

Par exemple, `_run_git(repo_dir, ["reflog", "--format=%H %s"]).stdout` donne le texte du reflog. Dans une liste Python, pas besoin des guillemets du terminal : `"--format=%H %s"` est un seul argument.

Quelques commandes utiles, que tu peux aussi essayer dans ton terminal :

| Commande | Ce qu'elle donne |
| --- | --- |
| `git reflog --format="%H %s"` | une ligne par entrée du reflog de `HEAD`, la plus récente en haut : le hash complet (`%H`), une espace, puis le titre du commit (`%s`) |
| `git branch --list <nom>` | le nom de la branche si elle existe ; rien si elle n'existe pas |
| `git branch <nom> <hash>` | crée la branche sur ce commit, sans changer de branche ; code de sortie non nul si Git refuse |
| `git rev-parse --verify <commit>^{commit}` | le hash complet du commit (tag, hash court ou complet) ; code de sortie non nul s'il n'existe pas |
| `git grep -n <motif> <commit>` | les lignes trouvées dans cette version, sous la forme `<commit>:<fichier>:<numéro>:<texte>` |

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions.

### 1. `recover_commit(repo_dir, message, new_branch)`

Cette fonction retrouve un commit perdu grâce à son titre, puis lui redonne un nom de branche.

1. Si une branche `new_branch` existe déjà, lève `ValueError`. Ne la déplace pas, ne l'écrase pas.
2. Lis le reflog de `HEAD` avec `git reflog --format="%H %s"`.
3. Parcours ses lignes de haut en bas. Garde la première dont le titre est **exactement** `message`. Si plusieurs lignes conviennent, c'est donc la plus récente qui gagne.
4. Si aucune ligne ne convient, lève `ValueError`. Un titre qui contient seulement `message` ne compte pas.
5. Crée la branche `new_branch` sur ce commit avec `git branch <nom> <hash>`. Si Git refuse (un nom avec une espace, par exemple), lève `ValueError`.
6. Renvoie le hash complet du commit retrouvé (40 caractères).

La fonction ne doit **rien effacer** et ne rien déplacer. Pas de `git switch`, ni de `git reset`, ni de `git branch -f`. La branche active et les fichiers du disque restent tels quels.

### 2. `grep_in_version(repo_dir, pattern, commit)`

Cette fonction cherche le motif `pattern` dans les fichiers de la version `commit`. `commit` peut être un tag, un hash court ou un hash complet.

1. Vérifie d'abord que `commit` désigne bien un commit, avec `git rev-parse --verify <commit>^{commit}`. Sinon, lève `ValueError`. Sans cette vérification, un nom de fichier comme `catalogue.md` serait pris pour un chemin : Git chercherait alors dans le disque.
2. Lance `git grep -n <motif> <commit>`, puis lis son code de sortie :
   - `0` : Git a trouvé au moins une ligne ;
   - `1` : Git n'a rien trouvé. Ce n'est **pas** une erreur : renvoie une liste vide `[]` ;
   - un autre nombre : Git a refusé, par exemple un motif qu'il ne sait pas lire (`[` seul). Lève `ValueError`.
3. Chaque ligne affichée ressemble à `v1.0:catalogue.md:2:Savon au karité : 800 FCFA`. Retire le début `<commit>:`, exactement le texte `commit` reçu, suivi de deux-points.
4. Découpe le reste en trois morceaux : le fichier, le numéro de ligne et le texte. Attention, le texte peut lui-même contenir `:`. Il doit rester entier.
5. Renvoie une liste de triplets `(fichier, numéro, texte)`, dans l'ordre où Git les affiche. Le numéro est un entier.

Comme `git grep` avec une version, la fonction ne lit que les fichiers enregistrés dans ce commit. Un fichier non suivi, ou une modification pas encore dans un commit, n'y figure pas. La fonction ne change rien au dépôt.

## Exemples

Koffi a effacé « Ajout de la pommade » avec un reset, puis il a fait un autre commit :

```python
>>> recover_commit(repo_dir, "Ajout de la pommade", "recup-pommade")
'595c853…'
>>> recover_commit(repo_dir, "Ajout de la pommade", "recup-pommade")
ValueError: La branche recup-pommade existe déjà : choisis un autre nom.
>>> recover_commit(repo_dir, "Ajout de la", "recup")
ValueError: Aucune entrée du reflog n'a pour titre 'Ajout de la'.
```

Le hash est coupé ici : la fonction renvoie bien les 40 caractères. Chez toi, il sera différent. Ton message d'erreur peut changer : il doit seulement être en français et clair.

Dans le dépôt de la leçon `kara-git-grep` :

```python
>>> grep_in_version(repo_dir, "800 FCFA", "v1.0")
[('catalogue.md', 2, 'Savon au karité : 800 FCFA'), ('pages/accueil.md', 2, 'Promotion : le savon à 800 FCFA ce mois-ci.')]
>>> grep_in_version(repo_dir, "900 FCFA", "v1.0")
[]
>>> grep_in_version(repo_dir, "800 FCFA", "v2.0")
ValueError: 'v2.0' ne désigne aucun commit de ce dépôt.
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/34-retrouver-et-chercher
```

Les tests créent leurs propres petits dépôts dans un dossier temporaire. Ils y provoquent eux-mêmes les pertes, avec `git reset --hard` et `git branch -D`. Ils ne touchent pas à tes dépôts d'essai. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
