# Tableau des faits — bisect

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La leçon sur peut t'aider quand tu sais déjà où se situe le problème. | `pro-git-deboguer` | f37 | Annoter un fichier peut aider si vous savez déjà où le problème se situe. | 50% |
| | |  | f62 | Recherche dichotomique Annoter un fichier peut aider si vous savez déjà où le problème se situe. | 50% |
| 2 | Sinon, il est né après. | `pro-git-deboguer` | f32 | Si c’est le cas, il a été introduit quelque part avant ce commit médian, sinon, il l’a été évidemment après. | 100% |
| | |  | f33 | Lorsque vous avez fini, vous devez exécuter git bisect reset pour réinitialiser votre HEAD où vous étiez avant de commencer, ou vous travaillerez dans un répertoire de travail non clairement défini | 50% |
| 3 | Git recommence sur la moitié qui reste, jusqu'à ce qu'il n'y ait plus qu'un commit. | `doc-git-bisect` | f3 | It continues narrowing down the range until it finds the exact commit that introduced the change. | 30% |
| | |  | f5 | Once you have specified at least one bad and one good commit, git bisect selects a commit in the middle of that range of history, checks it out, and outputs something similar to the following: | 30% |
| 4 | On appelle **bisect** la session de recherche ; la traduction française de la documentation dit « session de bissection ». | `doc-git-bisect-fr` | f60 | git-bisect - Trouver par recherche binaire la modification qui a introduit un bogue | 67% |
| | |  | f61 | Vous démarrez une session de bissection comme suit | 56% |
| 5 | La documentation de Git montre ce rythme : 675 révisions à tester, « environ 10 étapes », puis 337 après une réponse. | `doc-git-bisect` | f7 | Bisecting: 337 revisions left to test after this (roughly 9 steps) | 46% |
| | |  | f6 | Bisecting: 675 revisions left to test after this (roughly 10 steps) | 38% |
| 6 | Un historique peut contenir plusieurs commits qui cassent, réparent puis recassent : il peut y avoir plus d'un premier mauvais commit. | `git-bisect-lk2009` | f41 | Note that there could be more than one "first bad commit" in the commit space we are searching. | 43% |
| | |  | f44 | There are only 'skip'ped commits left to test. The first bad commit could be any of: | 36% |
| 7 | Dès qu'il connaît les deux, Git sort un commit du milieu et affiche une ligne . | `doc-git-bisect` | f5 | Once you have specified at least one bad and one good commit, git bisect selects a commit in the middle of that range of history, checks it out, and outputs something similar to the following: | 90% |
| | |  | f2 | You use it by first telling it a "bad" commit that is known to contain the bug, and a "good" commit that is known to be before the bug was introduced. Then git bisect picks a commit between those two endpoints and asks … | 30% |
| 8 | Quand il ne reste plus rien à tester, il décrit le premier mauvais commit. | `doc-git-bisect` | f9 | Eventually there will be no more revisions left to inspect, and the command will print out a description of the first bad commit. | 62% |
| | |  | f13 | However, if you skip a commit adjacent to the one you are looking for, Git will be unable to tell exactly which of those commits was the first bad one. | 38% |
| 9 | Tu vois son identifiant, son auteur, sa date, son message et les fichiers qu'il a modifiés. | `pro-git-deboguer` | f36 | Il vous affiche le SHA-1 du premier commit bogué, quelques informations du commit et quels fichiers ont été modifiés dans celui-ci | 38% |
| | |  | f30 | Si vous ne savez pas ce qui a cassé le code, il peut y avoir des dizaines, voire des centaines de commits depuis le dernier état où votre code fonctionnait | 0% |
| 10 | Un commit fait dans cet état avance sans toucher à aucune branche. | `doc-gitglossary` | f51 | They update the HEAD to point at the tip of the updated history without affecting any branch. | 50% |
| | |  | f50 | However, Git also allows you to check out an arbitrary commit that isn’t necessarily the tip of any particular branch. The HEAD in such a state is called "detached". | 25% |
| 11 | Git nettoie l'état de la recherche et revient sur le commit où tu étais avant . | `doc-git-bisect` | f10 | After a bisect session, to clean up the bisection state and return to the original HEAD, issue the following command: | 62% |
| | |  | f1 | git-bisect - Use binary search to find the commit that introduced a bug | 38% |
| 12 | Si tu l'oublies, tu restes dans un état mal défini : en detached HEAD, sur un ancien commit. | `pro-git-deboguer` | f33 | Lorsque vous avez fini, vous devez exécuter git bisect reset pour réinitialiser votre HEAD où vous étiez avant de commencer, ou vous travaillerez dans un répertoire de travail non clairement défini | 44% |
| | |  | f30 | Si vous ne savez pas ce qui a cassé le code, il peut y avoir des dizaines, voire des centaines de commits depuis le dernier état où votre code fonctionnait | 11% |
| 13 | ### Automatiser : git bisect run Si un script sait dire « bon » ou « mauvais », Git peut le lancer lui-même : suivi de la commande. | `doc-git-bisect` | f14 | If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command: | 67% |
| | |  | f15 | should exit with code 0 if the current source code is good/old, and exit with a code between 1 and 127 (inclusive), except 125, if the current source code is bad/new. | 40% |
| 14 | C'est le nombre qu'il renvoie au shell en finissant (leçon « Ton premier script shell ») : \| Code de sortie \| Ce que Git en conclut \| \| --- \| --- \| \| \| Le commit est bon \| \| à , sauf \| Le commit est mauvais \… | `git-bisect-lk2009` | f44 | There are only 'skip'ped commits left to test. The first bad commit could be any of: | 19% |
| | |  | f42 | Exit code between 128 and 255 are special to "git bisect run". They make it stop immediately the bisection process. | 14% |
| 15 | Les codes (script non exécutable) et (commande introuvable) comptent en principe comme « mauvais ». | `doc-git-bisect` | f18 | 126 and 127 are used by POSIX shells to signal specific error status (127 is for command not found, 126 is for command found but not executable | 40% |
| | |  | f14 | If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command: | 30% |
| 16 | Depuis Git 2.36, Git sait pourtant repérer un script cassé et s'arrêter. | `git-notes-2-36` | f70 | A user can forget to make a script file executable before giving it to "git bisect run". In such a case, all tests will exit with 126 or 127 error codes, even on revisions that are marked as good. Try to recognize this … | 38% |
| 17 | Si tu sautes un voisin du coupable, Git ne pourra plus dire exactement lequel est le premier mauvais. | `doc-git-bisect` | f13 | However, if you skip a commit adjacent to the one you are looking for, Git will be unable to tell exactly which of those commits was the first bad one. | 70% |
| | |  | f14 | If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command: | 30% |
| 18 | Il te donnera une liste de candidats à examiner. | `git-bisect-lk2009` | f44 | There are only 'skip'ped commits left to test. The first bad commit could be any of: | 25% |
| | |  | f40 | a commit (hopefully) contains a very small set of source code changes. And it’s much easier to understand and properly fix a problem when you only need to check a very small set of changes | 0% |
| 19 | La documentation le conseille, pour que la recherche et le script ne se gênent pas. | `doc-git-bisect` | f22 | check_test_case.sh should exit 0 if the test case passes, and exit 1 otherwise. | 40% |
| | |  | f1 | git-bisect - Use binary search to find the commit that introduced a bug | 20% |
| 20 | Tu peux enfin donner le mauvais commit puis le bon directement à , dans cet ordre. | `pro-git-deboguer` | f35 | Vous pouvez faire cela en une ligne en les entrant à la suite de la commande bisect start, le mauvais commit d’abord | 30% |
| | |  | f31 | La commande bisect effectue une recherche par dichotomie dans votre historique pour vous aider à identifier aussi vite que possible quel commit a vu le bogue naître. | 10% |
| 21 | Le shell renvoie alors le code 126. | `doc-git-bisect` | f17 | The special exit code 125 should be used when the current source code cannot be tested. If the script exits with this code, the current revision will be skipped | 40% |
| | |  | f14 | If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command: | 20% |
| 22 | Git, depuis la version 2.36, le relance sur le bon commit, obtient encore 126 et s'arrête. | `git-notes-2-36` | f70 | A user can forget to make a script file executable before giving it to "git bisect run". In such a case, all tests will exit with 126 or 127 error codes, even on revisions that are marked as good. Try to recognize this … | 30% |
| 23 | sait trouver le commit qui a changé n'importe quelle propriété du projet. | `doc-git-bisect` | f21 | In fact, git bisect can be used to find the commit that changed any property of your project; e.g., the commit that fixed a bug | 88% |
| | |  | f1 | git-bisect - Use binary search to find the commit that introduced a bug | 25% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
