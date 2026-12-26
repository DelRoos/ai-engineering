---
id: "0.2-ex33"
titre: "Trouver le commit fautif avec git bisect run"
module: "0.2"
objectifs: [O4]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Trouver le commit fautif avec git bisect run

**Objectif évalué** : O4 (enregistrer l'historique d'un projet avec Git et revenir en arrière) : trouver le premier mauvais commit avec `git bisect run`, puis revenir sur sa branche avec `git bisect reset`.

## Contexte

À Lomé, Koffi et Aïcha construisent le site de la coopérative de karité de Kara. Quand un calcul se met à mentir, ils lancent `git bisect run` avec un petit script de test.

Un soir, Koffi a oublié `git bisect reset`. Le lendemain, il a travaillé une heure en detached HEAD, sur un vieux commit. Aïcha propose une fonction Python qui mène toute l'enquête. Surtout, elle ferme toujours la session, même quand quelque chose rate.

Tu as besoin de la leçon « Trouver le commit qui a tout cassé : git bisect » du chapitre 8. Tu as aussi besoin du bloc `finally`, vu au chapitre 14 du module 0.1 (« Les erreurs »).

## L'outil déjà écrit : `_run_git`

Le fichier `starter/exercice.py` contient déjà une fonction d'aide, `_run_git(repo_path, args)`. Ne la change pas.

- Elle lance `git` avec la liste `args`, dans le dossier `repo_path`.
- Elle renvoie ce que Git affiche, sans le saut de ligne final.
- Si Git répond par une erreur, elle lève `ValueError`.

Par exemple, `_run_git(repo_path, ["rev-parse", "HEAD"])` renvoie le hash complet du commit actuel.

Quelques commandes utiles, que tu peux essayer dans ton dépôt d'essai `kara-bisect` :

| Commande | Ce qu'elle fait |
| --- | --- |
| `git rev-parse --verify <commit>^{commit}` | affiche le hash complet du commit ; une erreur s'il n'existe pas |
| `git status --porcelain` | une ligne par fichier modifié ou non suivi ; rien du tout si le working tree est propre |
| `git bisect start <mauvais> <bon>` | ouvre la session : le mauvais commit d'abord, puis le bon |
| `git bisect run <script>` | lance le script sur chaque commit à tester, jusqu'au premier mauvais commit |
| `git bisect reset` | ferme la session et revient sur la branche de départ ; sans erreur si aucune session n'est ouverte |

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la fonction `find_first_bad_commit(repo_dir, good, bad, test_script)`.

- `repo_dir` est le dossier du dépôt.
- `good` est un commit bon, et `bad` un commit mauvais. Chacun peut être un hash (complet ou court), un tag ou un nom de branche.
- `test_script` est le chemin d'un script de test exécutable, placé hors du dépôt. Comme dans la leçon, il répond par son code de sortie : `0` pour bon, `1` pour mauvais, `125` pour sauter le commit.

La fonction suit ces étapes, dans l'ordre :

1. **Le script.** Transforme `test_script` en chemin complet avec `Path(test_script).resolve()`. Git lance le script depuis le dossier du dépôt : un chemin relatif comme `verifier.sh` n'y serait pas trouvé. Si ce chemin complet n'est pas un fichier (`.is_file()`), lève `ValueError`.
2. **Les deux commits.** Si `good` ou `bad` n'existe pas, lève `ValueError`.
3. **Le working tree.** Si `git status --porcelain` affiche quelque chose, lève `ValueError`. C'est la règle de la leçon : `git status -s` ne doit rien afficher avant de commencer.
4. Fais ces trois vérifications **avant** `git bisect start` : en cas de refus, rien ne bouge.
5. **L'enquête.** Lance `git bisect start` avec le mauvais commit, puis le bon. Lance ensuite `git bisect run` avec le chemin complet du script.
6. **Le ménage.** Lance toujours `git bisect reset` à la fin, que l'enquête ait réussi ou non. Mets-le dans un bloc `finally`.
7. **Le résultat.** Dans la sortie de `git bisect run`, cherche la ligne qui se termine par `is the first bad commit`. Depuis Git 2.55, le mot est entre guillemets : `is the first 'bad' commit`. Accepte les deux formes, pour que ton code marche avec toute version de Git. Son premier mot est le hash complet du premier mauvais commit : renvoie-le. Si aucune ligne ne correspond, lève `ValueError`.

Quand Git refuse ou échoue, `_run_git` lève déjà `ValueError`. Laisse cette erreur remonter, sans l'attraper avec `except` : le bloc `finally` ferme quand même la session. Voici les cas d'échec à connaître :

- `good` et `bad` inversés : `git bisect start` refuse ;
- un script non exécutable (code 126) : Git s'arrête, depuis la version 2.36 ;
- un code de sortie de `128` à `255` : Git arrête `git bisect run`, mais la session reste ouverte ;
- trop de commits sautés avec `125` : Git donne une liste de candidats, et `git bisect run` échoue.

À la fin, quoi qu'il arrive, le dépôt est hors bisect, et `HEAD` est revenu sur la branche de départ.

## Exemples

Dans le dépôt d'essai `kara-bisect` de la leçon, avec le script `~/verifier-total.sh` :

```python
>>> from pathlib import Path
>>> home = Path.home()
>>> find_first_bad_commit(home / "kara-bisect", "v1.0", "main", home / "verifier-total.sh")
'2198cd0bc360364708e18537f2765f987cc50f73'
>>> find_first_bad_commit(home / "kara-bisect", "main", "v1.0", home / "verifier-total.sh")
ValueError: Erreur Git (bisect start v1.0 main) : Some good revs are not ancestors of the bad rev. …
```

Les hash seront différents chez toi. Le texte de l'erreur peut varier selon ta version de Git. Après chaque appel, `git status` dans `kara-bisect` affiche `On branch main`, sans `You are currently bisecting`.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/33-trouver-le-commit-fautif
```

Les tests créent leur propre petit dépôt dans un dossier temporaire. Ils écrivent aussi leurs scripts de test, hors de ce dépôt. Ils ne touchent pas à tes dépôts d'essai. Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
