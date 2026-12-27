# Règles communes du chapitre 3 « Déboguer » (0.3)

Décidées par l'intégrateur le 27 décembre 2026. Essais faits ce jour avec Python 3.14.8 et pytest 9.0.3.
Chaque fait sur un outil cite la page lue (identifiant dans `fabrication/pages/`) : relis-la et recopie
toi-même la citation.

**Lis aussi** `../02-des-tests-utiles/regles-communes.md` et `../01-tester-avec-pytest/regles-communes.md` :
relevés, gestes d'Awa, rythme et ajouts valent ici, sauf ce que ce fichier change. Tout ce que les chapitres
1 et 2 enseignent est acquis (`00-fondations/03-qualite/cours/`). Lis au moins les notions dont tu te sers.

## Déjà enseigné : ne le réexplique pas, renvoie en une phrase

- Module 0.1, chapitre 14 « Les erreurs » : **lire un traceback** (de bas en haut, repères `^`), `raise`,
  `raise from`, `During handling…`. Chapitre 3 : `f"{total=}"` pour afficher un nom et sa valeur.
- Module 0.2, chapitre 8 : **`git bisect`**.
- Leçon 1.3 : lire un échec de pytest. Leçons 2.3 et 2.8 : `Captured stdout call`, corriger un bug par le test.

## Relevés et sources

1. Pages lues : VS Code, « Debug code » (01b4862531689a87), « Python debugging » (e526954160c8d875),
   « Python testing » (3c203c8c4a834ae6) ; Python 3.14, `pdb` (c074657a36600d55), « Logging guide »
   (28be9546d268a71d), `logging` (55506f2b24c5f2de) ; pytest 9.0.x, `how-to/failures.html`
   (b61be5267f100465), `how-to/logging.html` (62c2ac0669613490) ; MIT 6.031, « Reading 13: Debugging »
   (0360b191296a3d75) ; Eric Lippert, « How to debug small programs » (e3689f61dca9f3d7). Doc de Python :
   `/3.14/`, jamais `/3/`. Page du MIT : CC BY-SA 4.0 (bas de la page). Lippert : pas de licence libre relevée, cite et résume, ne traduis pas en entier.
2. Relevés avec `/private/tmp/claude-501/s/905996829603/scratchpad/v314/bin/python`, dans
   `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/<notion>/`, avec `COLUMNS=80 NO_COLOR=1
   PYTHONDONTWRITEBYTECODE=1`. Mes essais, à refaire : `…/scratchpad/ch3/ess/`. pdb se pilote par l'entrée
   standard (`printf 'p amount\nn\nq\n' | python day.py`) ; dans la leçon, remets la touche tapée après `(Pdb)`
   et dis au journal que l'affichage a été recomposé.
3. Chemins : adapte à Ubuntu (`/home/awa/…`) et dis-le, ici et au journal. Sorties datées du 27 décembre 2026.
4. **Versions** : Awa a Python 3.11 ou plus (Ubuntu 24.04 : 3.12). Tout ce qui date de 3.13 ou 3.14 le dit
   (repères `^` abrégés, question « Quit anyway? » de pdb, commandes nouvelles). Une sortie qui diffère avec
   3.12 est annoncée.
5. **Interface de VS Code : personne ici ne peut la lancer.** Décris seulement ce que dit la doc, avec le nom
   anglais du bouton entre parenthèses et la touche Windows/Linux. Aucune capture inventée ; un schéma SVG
   simple montre les zones. Écris au journal que l'interface n'a pas été essayée.

## Gestes d'Awa

6. Même bloc de préparation qu'au chapitre 2 (règle 4), dossier `~/frais-<id-de-la-notion>`.
7. Chaque leçon est autonome et redonne ses fichiers en entier ; `fees.py` est la version B, sans changement :
   « le même qu'en leçon 1.3 ». Tout bug volontaire est annoncé avant le code (« Ce fichier contient un bug »),
   sans dire où.
8. Aucun bloc `<Vocabulaire>` dans les leçons. Pas d'assistant IA (VS Code propose « Add to Chat » : n'en
   parle pas), pas de réseau, pas de `rm -r`. Nomme toujours le fichier et l'endroit d'un ajout.

## Périmètres

| Leçon | Contient | Ne contient pas |
| --- | --- | --- |
| 3.1 `trace-erreur` | Problème : l'erreur s'affiche dans un fichier, le bug est dans un autre. Le total du jour plante : `day_report.py` appelle `read_day` (qui oublie de convertir le montant en nombre) puis `compute_fee` : `TypeError` dans `fees.py`, qui est juste. Remonter de l'endroit où ça casse à l'endroit où la mauvaise valeur naît ; ton code contre celui d'une bibliothèque dans la pile ; le même traceback vu par pytest. Puis le bug **sans** traceback : résultat faux, `f"{x=}"` aux frontières entre fonctions, couper le trajet en deux ; retirer ces `print` | relire l'anatomie d'un traceback ; débogueur ; méthode complète (3.5) |
| 3.2 `debogueur` | Problème : ajouter dix `print`, relancer, recommencer. Total du jour faux à cause d'une ligne dans une boucle. Point d'arrêt (*breakpoint*), F5 et « Python File », la ligne surlignée n'est pas encore exécutée, pas à pas F10, F11, sortir (Maj+F11), F5 pour continuer, zones VARIABLES, WATCH, CALL STACK, Debug Console ; point d'arrêt conditionnel (`amount > 100_000`) ; déboguer un test ; l'extension Python Debugger vient avec l'extension Python ; interpréteur à choisir (module 0.0, ch. 4) ; `.vscode/launch.json` : une phrase | pdb ; débogage à distance ; points d'arrêt rares |
| 3.3 `pdb` | Problème : le programme tourne sur un serveur, sans VS Code. `breakpoint()`, `(Pdb)`, commandes `p`, `n`, `s`, `c`, `l`, `w`, `u`, `d`, `b`, `q`, Entrée répète la dernière ; variable nommée comme une commande (`p n`) ; post-mortem : `python -m pdb -c continue day.py`, `python -m pytest --pdb` ; `breakpoint()` oublié dans le code : `PYTHONBREAKPOINT=0`, chercher avec `grep` avant le commit ; quitter (3.14 demande confirmation) | VS Code ; commandes ajoutées en 3.14 ; pdb à distance |
| 3.4 `logging` | Problème : le programme tourne la nuit, personne ne lit l'écran ; `print` ne dit ni quand, ni si c'est grave. Niveaux DEBUG à CRITICAL, WARNING par défaut ; `logging.getLogger(__name__)`, `basicConfig(filename, encoding, level, format)` ; ce que chaque niveau montre ; `logger.warning("… %s", x)` ; `logger.exception` dans un `except` ; configurer une seule fois, dans le programme principal ; piège relevé : un `logging.info(…)` avant `basicConfig` rend `basicConfig` sans effet ; **ne jamais écrire** un code PIN, un mot de passe ou un numéro de téléphone complet ; fichier `.log` dans `.gitignore` | handlers multiples, `dictConfig`, rotation : une phrase ; `caplog` : une phrase |
| 3.5 `methode-debogage` | Problème : changer des lignes au hasard. Une enquête complète, jouée en vrai, sur une plainte : le deuxième bilan de la journée contient les transferts du premier (liste par défaut partagée ; vérifie où le 0.1 l'enseigne). Étapes : reproduire ; réduire ; lire les faits ; une hypothèse et sa prédiction ; une expérience qui ne change qu'une chose ; noter ; corriger la cause ; garder le test ; chercher le même bug ailleurs. Carnet d'enquête (tableau). Règle des 10 minutes (MIT), expliquer le code à voix haute (Lippert), `git bisect` en renvoi ; correction de façade contre cause | réexpliquer pdb, logging ou bisect ; assistant IA |

Noms de fichiers : `fees.py` partout ; 3.1 `day_file.py`, `day_report.py` ; 3.2 `day_total.py` ; 3.3 `cash.py` ;
3.4 `night_batch.py` ; 3.5 `day_book.py`. Personnages : Mireille, Moussa (collègue), clients variés. Pas « Awa ».

## Glossaire (proposé par une seule leçon, au journal ; regarde d'abord s'il existe)

bug, traceback, pile d'appels, log : existent. À proposer : déboguer / débogage (3.1) ; débogueur (*debugger*),
point d'arrêt (*breakpoint*), pas à pas (*step*) (3.2) ; pdb, post-mortem (3.3) ; logging, niveau de log (3.4) ;
reproduire un bug (3.5).

## Rythme

1 600 à 1 750 mots au premier jet, 1 900 au plus **mesurés par `contenu.py`** (il compte les commentaires MDX).
Relis la liste de défauts de `redaction.md`, surtout 29 à 34. Journal : Recherche, Plan, Rédaction, table des
affirmations, « Glossaire proposé ».

## Ajouts en cours de chapitre

- Noms pris : `levels.py`, `mask.py`, `refunds.py` (3.4), `find_big` (3.5).
- Une page de plus de 30 000 caractères se lit en plusieurs fois (`--debut 30000`) : la licence est souvent en bas.
- Noms pris (3.1) : `day_average.py`, `test_day_report.py`, `label.py`, `bonus.py`.
- « debug (le) » existe au glossaire en catégorie A : première apparition « debug (en français : débogage) », puis le verbe « déboguer » partout.
- **Python 3.12.16 disponible** (relevés le 27 décembre 2026) : `…/scratchpad/v312/bin/python`, avec pytest 9.0.3. Vu en 3.12 : une ligne `^^^^` en plus sous un appel placé dans une ligne (`fee = compute_fee(amount)`), que 3.13 et 3.14 n'affichent pas ; `q` dans une session `breakpoint()` affiche un long traceback `bdb.BdbQuit` ; après `breakpoint()`, 3.12 montre la ligne **suivante**, 3.13 et 3.14 la ligne `breakpoint()`.
