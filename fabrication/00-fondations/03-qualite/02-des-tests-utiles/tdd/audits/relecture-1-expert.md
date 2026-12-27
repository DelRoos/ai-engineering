# Relecture expert, leçon 2.8 `tdd` (27 décembre 2026)

**Verdict : aucun bloquant, 5 importants, 12 mineurs.** La leçon est juste et tous ses gestes se rejouent à l'identique. Les défauts sont surtout de cohérence : des règles que la leçon pose, puis ne suit pas.

Les numéros de ligne renvoient à `fabrication/00-fondations/03-qualite/02-des-tests-utiles/tdd/lecon.mdx`.

## Bloquant
Aucun.

## Important

**1. L.15 : « le plus simple de ceux qui restent » contredit la suite de la leçon et va plus loin que les auteurs.**
- Preuve interne : après le rang 1, les cas les plus simples sont 9 et 11, qui passent sans une ligne de code. La leçon prend pourtant 10, puis 20.
- Preuve source :
  - Fowler (`d89d160ac4ae7df4`) : « we want to pick tests that drive us quickly to the salient points in the design ».
  - Beck (`75a929339652a286`) : « Picking the next test is an important skill, & one that only comes with experience ».
  - Aucun des deux ne dit « le plus simple ».
- Texte proposé : « 1. **Choisir un cas** : tu commences par le plus simple. Ensuite, tu prends un cas qui oblige ton code à avancer. »

**2. L.180 et L.199 : l'exemple 3 contredit la justification de l'exemple 2.**
- L.178 justifie `rank == 10` par « tes tests ne demandent encore rien de plus ». Avec le même argument, `or rank == 20` suffit au tour 3 : les trois tests seraient verts. Le test n'« oblige » donc pas à généraliser, contrairement au titre. Awa ne sait plus quand « juste assez » s'arrête.
- Titre proposé : « Exemple 3 : troisième tour, un deuxième exemple fait voir la règle ».
- L.199 proposée : « `or rank == 20` rendrait aussi le test vert. Mais il faudrait recommencer pour 30, 40, 50… Avec deux exemples, la règle se voit : 10 et 20 ont le même reste dans la division par 10, zéro. "Juste assez de code" veut dire suivre la règle simplement, pas ajouter un cas particulier par test. »
- Garder ensuite le rappel sur `%`.

**3. L.325 : le mini-exercice 1 ajoute un comportement sans test, sans le signaler.**
- « Avec `< 1`, les numéros négatifs sont refusés aussi » : aucun test ne le vérifie, alors que la leçon enseigne l'inverse.
- Relevé avant correction : `-10 % 10` vaut 0, donc le rang -10 est gratuit ; `-1 % 10` vaut 9, donc le rang -1 paie 220.
- Texte proposé : « Tu lis `6 passed`. Avec `< 1`, les numéros négatifs sont refusés aussi, mais aucun test ne le vérifie encore. Ajoute le cas -1 à ta liste, puis son test. Il sera vert tout de suite : casse le code pour le voir rouge. »
- Attention : si Awa écrit ce test, le `7 passed` de L.372 devient 8. Deux solutions : adapter ce nombre, ou s'arrêter à « Ajoute le cas -1 à ta liste, pour plus tard ».

**4. L.284 : la correction oublie le cas que la leçon vient de vivre.**
- Pour `ModuleNotFoundError`, elle dit de corriger « les noms ou le test ». Dans l'exemple 1, il fallait créer le module et une fonction vide.
- Texte proposé : « Si tu y vois `ModuleNotFoundError` ou `ImportError`, crée d'abord le fichier ou la fonction vide, ou corrige son nom. Pour `NameError` ou `SyntaxError`, corrige la faute. Relance jusqu'à voir un résultat faux. »

**5. Longueur : 1 933 mots, contre 1 900 au plus pour le chapitre.**
- Mesuré avec `nb_mots` et le nettoyage de `outils/contenu.py`. La limite bloquante de 2 000 est respectée, mais les corrections ci-dessus ajoutent du texte.
- Coupes possibles sans perte :
  - L.257-259, déjà traité par le mini-exercice 2 : garder deux phrases et le renvoi.
  - L.131 : « C'est normal, aucun test ne l'exige », répété à L.178.
  - L.226 : « Les tests étaient verts avant le rangement, et ils le sont après ».

## Mineur

6. **L.270, phrase trop forte.** « Un cas oublié dans la liste reste oublié dans le code » est faux en général. Le rang 30 n'est ni dans la liste ni dans les tests, et le code le traite bien (relevé : 0). Proposé : « Un cas oublié dans la liste peut rester faux dans le code, sans qu'aucun test ne te prévienne. »

7. **L.178, phrase trop forte.** « Tu ne peux pas l'oublier, ni recopier 220 » : la liste est sur papier, donc rien ne l'empêche. Proposé : « Tu risques moins de l'oublier, et tu n'as pas besoin de lancer le code pour savoir quoi attendre. »

8. **L.230, cause incomplète.** « Tu viens de changer un résultat, pas seulement la forme » n'est pas toujours vrai. J'ai oublié la ligne `FREE_EVERY = 10` pendant le rangement : cinq tests rouges, `NameError`. Proposé : « Si un test devient rouge, annule avec `Ctrl+Z` et enregistre : ton rangement a changé un résultat, ou contient une faute de frappe. »

9. **L.274-280, cas à lire non annoncé.** La règle du chapitre 1 demande de dire « lis ce cas sans le taper ». L'ajouter au début du symptôme.

10. **L.274, `ERROR` et non `FAILED`.** Dans ce cas, pytest affiche `ERROR test_loyalty.py` et `Interrupted: 1 error during collection`, et aucun test du fichier ne tourne. La leçon 1.3 enseigne cette différence. Proposé : « Tu écris la bonne formule, et pytest affiche toujours `ERROR`. »

11. **L.282, version de Python.** Le doute du journal n'est pas dans la leçon (défaut 4).
    - Il est levé : cette suggestion pour `from … import …` date de Python 3.12 ([What's New In Python 3.12](https://docs.python.org/3.12/whatsnew/3.12.html), extrait obtenu par recherche web le 27 décembre 2026).
    - La formation accepte Python 3.11. Proposé : « Depuis Python 3.12, le message propose même le bon nom. »
    - Cette page n'est pas dans `sources.yaml` : la lire et l'ajouter avant d'écrire la phrase.

12. **L.255, cases non barrées.** Les cas 1, 10 et 20 sont barrés, jamais 9 et 11. Or le mini-exercice 1 dit « Il reste un cas dans ta liste ». Ajouter « Barre les cas 9 et 11. »

13. **`sources.yaml`, f8 : citation trop courte.** Elle prouve l'erreur, pas « supprime la double vérification ». Ajouter la phrase suivante de Beck, présente dans la page : « That defeats double checking, which creates much of the validation value of TDD. »

14. **L.268, condition perdue.** Fowler ajoute que le travail n'est pas fini tant que les tests n'existent pas et ne passent pas : « you can't consider your work to be done until you have the tests (and they pass) ». Proposé : « L'important est de les avoir, et qu'ils réussissent, avant de dire que c'est fini. »

15. **L.22 et schéma désaccordés.** Le texte alternatif dit « pour que tous les tests réussissent », alors que la case 3 affiche seulement « juste assez de code ». Aligner le texte alternatif et le `<desc>` sur l'image, ou écrire « assez de code : tout est vert ». « Facultatif » manque aussi à l'étape 4 : « ranger si besoin, tests verts ».

16. **L.20, tournure.** « le **refactoring** (en français : on dit "refactoriser") » traduit un nom par un verbe. Proposé : « Le dernier geste s'appelle le **refactoring**. Le verbe est "refactoriser". »

17. **L.391, lien.** L'URL d'OpenClassrooms redirige vers `openclassrooms.edu` (`url_finale` de `cccaf89ac3619a45.json`). Elle fonctionne. À noter au journal.

## Vérifié et conforme

- **Rejeu complet** dans un dossier neuf, à partir des blocs extraits de la leçon (Python 3.14.8, pytest 9.0.3) : trois tours, voisins, deux casses, faute de nom, deux mini-exercices. Les lignes citées sont identiques, hors durées et hors le chemin adapté, qui est annoncé.

| Étape | Résultat |
| --- | --- |
| Tour 1 | `ModuleNotFoundError`, puis `None == 220`, puis 1 passed |
| Tour 2 | `220 == 0`, puis 2 passed |
| Tour 3 | 1 failed et 2 passed, puis 3 passed, encore 3 après rangement |
| Voisins | 5 passed |
| `>= FREE_EVERY` | le onzième seul est rouge |
| `>= 9` | le neuvième et le onzième sont rouges |
| Mini-exercice 1 | `DID NOT RAISE`, puis 6 passed |
| Mini-exercice 2 | `DID NOT RAISE`, puis 7 passed |

- **Citations** : les 14 faits sont dans les pages gardées. Fowler et Beck sont cités fidèlement, y compris leur nuance : refactoring facultatif à chaque tour (Beck), mais indispensable à la longue (Fowler).
- **`fees.py`** : identique au chapitre 1. ruff (règles par défaut et format) ne signale rien sur les fichiers finaux.
- **MDX** : `contenu.py` ne signale que l'absence de front matter et de sections de cadre, normale avant assemblage, et une alerte « 2 `<Erreur>` », seuil de chapitre. Aucun piège MDX.
- **Glossaire** : « TDD » et « refactoring » ont été ajoutés à `docs/glossaire.md` pendant ma relecture (modification non commitée), en catégorie A, comme dans la fiche.
- **Périmètre** : pas d'empiètement sur le chapitre 8. Le rangement se limite à nommer une constante.
- **Sécurité, licences, interdits** : rien à signaler. Pas de `rm`, de réseau, de dépense ni d'assistant IA.
- **Schéma** : lisible à 360 px de large.

## Non vérifié

- Aucune exécution sous Ubuntu ou WSL (tout sur macOS), ni les messages `Command 'python' not found` et `code .`.
- Rendu sur la plateforme (`visuel.py` non lancé), dont les blocs qui commencent par deux lignes vides.
- Absence de la suggestion sous Python 3.11 : non exécuté, seulement déduit de la documentation.
- Licence et date de publication de la page OpenClassrooms, indiquées « inconnue » dans `sources.yaml`.
- Pages en ligne non relues : j'ai utilisé les copies de `fabrication/pages/`.

Aucun fichier du dépôt n'a été modifié. Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-tdd/`.
