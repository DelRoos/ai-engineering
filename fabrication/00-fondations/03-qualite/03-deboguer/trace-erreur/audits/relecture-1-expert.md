# Relecture expert : 0.3 / 3.1 `trace-erreur`

**Verdict : 0 bloquant, 7 importants, 11 mineurs.** Le fond est juste : les deux bugs, l'enquête, le `TypeError`, 127 puis 347, et les deux mini-exercices.

Toute la leçon a été rejouée dans l'ordre (Python 3.14.8, pytest 9.0.3) dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-trace/`. Les sorties montrées sont identiques, chemins mis à part.

Fichiers :
- L = `fabrication/00-fondations/03-qualite/03-deboguer/trace-erreur/lecon.mdx`
- S = `sources.yaml`, même dossier
- J = `journal.md`, même dossier

## Bloquant

Aucun.

## Important

1. **L:288 : « tu retrouves ces lignes sous `Captured stdout call` » est faux.**
   - Preuve : pytest y affiche seulement `len(paid)=2` (rejoué ; aussi dans le relevé 22). `Total des frais : 127 FCFA` n'y est pas, car ce `print` est sous `if __name__ == "__main__"`.
   - Remplacement : « Avec pytest, tu retrouves `len(paid)=2` sous `Captured stdout call`, vu en leçon 2.3, tant que le test échoue. Le total n'y est pas : pytest ne lance pas le bloc `if __name__ == "__main__"`. »

2. **L:265 : « Trois contrôles suffisent, au lieu de huit » : le compte est faux.**
   - Preuve : huit étapes ont sept frontières entre elles. Un par un, il faut donc sept contrôles au plus. Le calcul 8, 4, 2, 1 donne bien trois.
   - Remplacement : « Trois contrôles suffisent. En contrôlant les frontières une par une, il en faudrait jusqu'à sept. »
   - Corriger aussi J (« Trois contrôles au lieu de huit », deux endroits).

3. **L:124 et L:188 : la différence avec Python 3.12, la version d'Awa, n'est pas annoncée (règle commune 4).** « Un peu différents » ne suffit pas.
   - Preuve : j'ai passé les mêmes erreurs dans le `traceback.py` de la branche 3.12 de CPython, exécuté par Python 3.13. Résultat : aucun `~` dans ces tracebacks, seulement des `^`. Il y a aussi une ligne de repères **en plus** sous `return total_fees(paid)` et sous `total = fsum(data)`.
   - Remplacement L:124 : « Avec Python 3.12, celui d'Ubuntu 24.04, tu vois seulement des `^`, et une ligne de repères en plus sous `return total_fees(paid)`. Le reste est identique. »
   - Ajout L:188 : « Python 3.12 ajoute aussi des `^` sous `total = fsum(data)`. »
   - La phrase de J sur 3.12 (« ni l'aspect exact… ») est à mettre à jour.

4. **L:248 : « `python day_average.py` ne plante plus » cache un résultat faux, sans verdict (défaut 5).**
   - Preuve : la commande affiche `Montant moyen : 19333.333333333332 FCFA`. La bonne moyenne est 78 000 / 4 = 19 500. Awa lit ce nombre et la leçon n'en dit rien. Après la seconde correction, on obtient `19500.0`, mais la leçon ne relance jamais ce programme.
   - Remplacement L:248 : « `python day_average.py` ne plante plus : il affiche `19333.333333333332`. Garde ce nombre, tu vas le vérifier. »
   - Ajout après L:307 : « Relance aussi `python day_average.py` : il affiche maintenant `19500.0`, soit 78 000 / 4. Une seule correction, à la source, répare les deux programmes. »
   - Cet ajout illustre aussi la règle « corrige à la source ».

5. **L:190 : la phrase du MIT est étendue à Python sans le dire (défauts 2 et 4).**
   - Preuve : la source dit « **TypeScript** library code is **probably** more trustworthy than yours ». « Sans doute » garde la nuance, mais le changement de langage n'est noté que dans J.
   - Remplacement : « Un cours du MIT le rappelle pour TypeScript : le code d'une bibliothèque est sans doute plus fiable que le tien[^mit-debugging]. L'idée vaut aussi pour Python : soupçonne d'abord ton code. »

6. **L:190 et L:435 : « la première frame de ton dossier » est ambigu.**
   - Preuve : dans l'exemple 1, trois frames sont dans `day_report.py`. « La première » peut désigner celle du haut, `<module>`, qui n'est pas la bonne. L'exemple 2 n'a qu'une frame à soi, donc il ne lève pas le doute.
   - Remplacement L:190 : « Remonte donc depuis le bas, et arrête-toi à la première frame **de ton dossier** que tu rencontres : ici, `day_average.py`, ligne 8. »
   - Remplacement L:435 : « Si ça casse dans une bibliothèque, remonte depuis le bas et arrête-toi à la première frame de ton dossier. »

7. **S : deux erreurs de trace.**
   - `f9` : la citation commence après le mot « No » et dit donc le **contraire** de la source. Texte exact : « No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified ». La phrase de la leçon est juste. `f10` est coupé aussi : il manque « If fieldnames is ».
   - `mit-debugging` : `licence: "inconnue"` et J « pas de licence libre relevée » sont faux. La page dit « This work is licensed under CC BY-SA 4.0 » (ligne 901 du texte lu), et les règles communes aussi. Pour Lippert, « inconnue » reste correct.

## Mineur

8. **L:209-226 : « Voici la fin du rapport » est inexact.** Le rapport continue avec `short test summary info`, `FAILED…` et `1 failed`. La coupe n'est pas marquée (défaut 11). Écrire : « Voici un extrait du rapport », avec `…` au début et à la fin du bloc.

9. **L:140 : « `keep_paid` trie les transferts » a un double sens (défaut 16).** Au module 0.1, « trier » veut dire ranger dans un ordre. Écrire : « `keep_paid` filtre les transferts, mais ne change aucun montant. »

10. **L:260-263 : la règle de la coupe ne donne pas ses limites.** Elle suppose un seul bug, et `len()` contrôle seulement un nombre. Après L:263, ajouter : « Un compte juste ne prouve pas que le contenu est juste : au besoin, affiche aussi un élément. S'il y a plusieurs bugs, corrige le premier, puis recommence. »

11. **L:130-136 : le lien avec `lire-erreur` (0.1, ch. 14) n'est pas dit.**
    - Cette notion enseigne déjà « La vraie faute vient souvent de la fonction du dessus », avec une image très proche (un carton abîmé, on remonte la chaîne).
    - La nouveauté est la fonction **absente** du traceback. Elle n'arrive qu'à L:156.
    - Ajouter avant L:136 : « Au module 0.1, tu remontais de frame en frame. Ici, cela ne suffira pas : la fonction fautive n'est pas dans le traceback. »
    - L:228, « L'ordre est le même : l'appel le plus récent est en bas » répète aussi 0.1. À garder si vous voulez, car le MIT dit l'inverse pour TypeScript.

12. **L:194 : les deux tests peuvent être vrais ensemble.** Un `.venv` placé dans le dossier de travail donne un chemin avec le nom du dossier **et** `site-packages`. Remplacement : « Regarde d'abord s'il contient `/lib/python3…` ou `site-packages` : c'est une bibliothèque, même dans ton `.venv`. Sinon, s'il contient le nom de ton dossier de travail, c'est ton code. »

13. **L:296-298 : la commande manque entre le code et la sortie.** Ajouter : « Relance `python day_report.py` : ».

14. **L:333 : la recette `grep` a deux trous.**
    - `*.py` ne regarde pas les sous-dossiers.
    - `git diff` ne montre plus un fichier déjà passé par `git add` (`git diff --staged` est vu au module 0.2).
    - Remplacement : « S'il n'affiche rien, aucun contrôle de cette forme ne reste dans les fichiers de ce dossier. […] relis aussi `git diff`, ou `git diff --staged` après `git add`. »

15. **L:358, 406, 416 et 422 : sorties sans date (règle commune 3).** L:358 est en plus seulement la dernière ligne du traceback, sans que ce soit dit. Ajouter « Dernière ligne du message, relevée le 27 décembre 2026 : », puis une date devant les trois autres.

16. **L:162 : « calcule une moyenne à virgule » est maladroit.** La source dit « Convert data to floats and compute the arithmetic mean ». Remplacement : « calcule une moyenne et la donne en nombre à virgule ».

17. **L:198 : 50 n'est pas expliqué.** 1 000 FCFA donneraient 11 FCFA. Ajouter : « (50 est le minimum de la grille) ».

18. **L:138-141 : le rôle de `build_total` est sauté.** C'est elle qui reçoit la liste de `read_day` et la donne à `keep_paid`, et elle figure dans le traceback mais pas dans le schéma. Ajouter après la liste : « `build_total` appelle ces fonctions et passe la liste de l'une à l'autre. »

## Vérifié et correct

- **« `read_day` a déjà fini, donc elle est absente du traceback »** : exact. Le traceback contient `<module>`, `build_total`, `total_fees` et `compute_fee`, sans `read_day` ni `keep_paid`.
- **Coupe en deux** : le milieu après `keep_paid` est cohérent (deux fonctions avant, deux après). La règle est suivie dans l'exemple 3 et dans le mini-exercice 2.
- **Faits** : `f1` à `f8` et `f11` sont fidèles à leur citation, sauf le point 5 pour `f4`.
- **Erreur 1** : rejouée, `day_report.py` donne 127 et `day_average.py` plante toujours.
- **`grep`** : trouve les oublis, puis rien (code de sortie 1).
- **Python 3.13** : mêmes tracebacks, avec la ligne 514 dans `statistics.py`, comme le dit J. Dans la branche 3.12 actuelle, l'appel est à la ligne 510.
- **Reprises** : `fees.py` est identique au chapitre 1, et le bloc de préparation à celui du chapitre 2.
- **Schéma (vu en image)** : lisible, numéros et noms accordés au texte, légende complète, sens porté aussi par le texte et les pointillés.
- **Format** : 1 632 mots avec la formule de `contenu.py`, aucune phrase de plus de 20 mots, compilation MDX sans erreur. Les 17 bloquants de `contenu.py` sur ce fichier viennent tous du front matter et des sections du cadre, absents d'une leçon seule. `sources.py` : 0 bloquant, 7 alertes.
- **Glossaire** : « debug (en français : débogage) » est conforme. L'entrée est déjà modifiée, sans commit, dans `docs/glossaire.md` pour admettre « déboguer ». Les autres termes en gras signalés par le tableau sont de l'insistance, pas des termes techniques.

## Non vérifié

- Python 3.12 réel et Ubuntu/WSL : pas installés ici. Le point 3 repose sur le formateur de tracebacks de 3.12, pas sur un vrai interpréteur 3.12. Le chemin de `statistics.py` chez Awa et l'affichage de pytest sous 3.12 n'ont pas été relevés.
- Python 3.11 : non essayé.
- Rendu dans la plateforme : schéma vu seul, fond sombre et affichage à 360 px non testés.
- Pages en ligne : citations comparées aux textes enregistrés dans `fabrication/pages/`, pas aux sites du jour.

Aucun fichier du dépôt modifié, aucun commit. `traceback.py` et `statistics.py` (branche 3.12) ont été téléchargés depuis le dépôt CPython sur GitHub dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/dl312/`.
