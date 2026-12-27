# Relecture expert : QCM du chapitre 2, module 0.3 (q19 à q36)

**Verdict : 0 bloquant, 6 importants, 1 mineur à corriger.** Les 18 questions sont exactes : codes, sorties et mauvaises réponses rejoués, aucune erreur trouvée. Chaque question n'a qu'une réponse défendable. Les défauts sont des réponses qui se devinent ou une situation déjà posée ailleurs.

## Textes de remplacement

Rien n'est modifié dans le dépôt. Les textes sont prêts dans deux fichiers :

- `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-qcm/new.yaml` : les 6 questions réécrites (q22, q29, q31, q33, q35, q36).
- `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-qcm/02-des-tests-utiles.yaml` : le QCM complet, avec ces 6 questions et la retouche de q20. Tu peux le copier tel quel sur `00-fondations/03-qualite/qcm/02-des-tests-utiles.yaml`, s'il n'a pas changé depuis ma lecture.

`qcm.py --valider` donne 0 bloquant et 0 alerte sur le fichier d'origine et sur la version corrigée. Après correction :

- place de la bonne réponse : a 4, b 5, c 5, d 4 ;
- bonne réponse la plus longue 3 fois, la plus courte 4 fois.

## Bloquant

Aucun.

## Important

- **q29 : copie de l'exercice 09.**
  - Preuve : l'ex09, étape 4, demande un bug connu, réparé plus tard par quelqu'un d'autre, avec du rouge le jour de la réparation « pour rappeler d'enlever le marqueur ». C'est l'énoncé de q29, et aussi le geste de `marqueurs-1` (n° 4) et de `marqueurs-2`.
  - De plus, q29 et q30 portent toutes deux sur `xfail`. Rien ne teste `skip` face à `-m`.
  - Remplacement : lire un bilan `4 passed, 1 skipped, 1 deselected, 1 xfailed` et dire combien de tests ont vraiment tourné. Réponse : 5. La sortie est un relevé, sans retouche.

- **q35 : la réponse est écrite dans l'exercice 10.**
  - Preuve : l'ex10, étape 3, dit « Tu dois y voir un résultat faux, ou `DID NOT RAISE` pour un refus ». La leçon 2.8 dit la même phrase, et `tdd-1` montre ce message.
  - Remplacement : l'énoncé montre le `TypeError` (0 argument accepté, 1 donné) et demande le geste suivant. Réponse : ajouter le paramètre, puis relancer.
  - Rejoué : écrire la règle tout de suite laisse le même `TypeError`. Attendre `TypeError` rend le test vert sans règle.

- **q33 : l'énoncé donne la réponse.**
  - Preuve : il dit que `split_line` est supprimée, et un seul choix appelle `split_line`. On répond sans connaître la leçon.
  - Remplacement : l'énoncé montre l'`AttributeError` et `1 failed, 3 passed`, puis demande quoi faire. Réponse : supprimer ce test, car les trois autres vérifient le résultat visible.

- **q36 : bonne réponse devinable. Ton doute est fondé.**
  - Preuve : la leçon 2.8 donne la réponse presque mot pour mot (« ton rangement a changé un résultat […] Annule »). Les choix b, c et d sont des fautes affichées.
  - Remplacement : le code juste est donné. Il faut choisir, parmi quatre lignes, celle qui ne change aucun résultat. Difficulté 3.
  - Rejoué avec 3, 5 et 8 kg : seule la ligne avec `max(0, weight - INCLUDED)` garde les tests verts. Elle est aussi identique au code de départ de 0 à 39 kg.

- **q22 : bonne réponse devinable. Ton doute est fondé.**
  - Preuve : « Quel geste protège vraiment ses clients ? » appelle la réponse vertueuse, et « sans `assert` » dénonce le choix b, déjà joué dans `couverture-1`.
  - Remplacement : Hadja ajoute seulement le test de la remise. Le total passe à 82 % et `FAIL` disparaît. Que sait-elle ? Réponse : le refus n'a toujours aucun test.
  - Rejoué : 82 %, `Missing` = `7`, code de sortie 0.

- **q31 : mémoire d'une ligne de tableau. Ton doute est fondé.**
  - Preuve : `<BLANKLINE>` est tel quel dans le tableau de la leçon 2.6, et sa forme le distingue des autres choix.
  - Remplacement : même code, mais on demande ce que le rapport montre sous `Expected`. Réponse : `Adama` seul. Cela teste le mécanisme (la ligne vide termine le texte attendu), et l'explication garde `<BLANKLINE>`.
  - Relevé : `Expected: Adama`, `Got: Adama / <BLANKLINE> / Kaya`.

## Mineur

- **q20 : « FC » n'est pas expliqué.** L'ex08 l'explique, le cours non. Remplacer `300 FC de 5 à 11 ans` par `300 francs congolais (FC) de 5 à 11 ans`. C'est déjà fait dans la copie complète.

## Ressemblances examinées, à garder

- **q19 et l'ex06** : même geste (traduire une flèche), mais autre code, et l'ex06 demande d'écrire un test. C'est le cœur de O2.
- **q21** : proche du passage « 56 % » de la leçon 2.1, mais dans l'autre sens. L'élève part du tableau et doit trouver la cause.
- **q23** : même correction que `tester-fichiers-2`, mais il faut d'abord comprendre une erreur, et les distracteurs sont nouveaux.
- **q30 et l'ex09** : l'ex09 n'utilise pas `raises`. Rien à changer.
- **q32 et l'ex09** : les nombres sont différents, et q32 fait compter une docstring sans exemple. Rien à changer.

## Autres contrôles

- Rien ne dépend du jour de lecture. Aucun prix réel ni version à dater.
- Une seule phrase dépassait 20 mots : 21 mots, dans q29. Elle disparaît avec la réécriture.
- Les sorties montrées dans q19, q21, q22, q26, q28, q35 et q36 correspondent à mes relevés, durées mises à part.

## Ce que je n'ai pas vérifié

- Le rendu du QCM sur la plateforme.
- Les sorties avec une autre version de Python ou de pytest que 3.14.8 et 9.0.3, et sous Ubuntu : tout a été rejoué sur Mac.
- Le code absent des énoncés, que j'ai reconstitué : `bricks.py`, `chairs.py`, `get_currency`, `clean_plate`, `average`, `rent.py`, `stock.py`, les trois modules de q34, `booking.py`.
- Les dossiers `solution/` et `tests/` des exercices. J'ai comparé avec les énoncés, plus `cocoa.py` et les indices de l'ex06.
- Les pages sources du cours : je l'ai pris comme référence, comme demandé.
- `journal-qcm.md` devra être mis à jour pour les 6 questions réécrites (preuves, relevés, équilibre).
