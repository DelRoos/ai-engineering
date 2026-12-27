# Tâche : le QCM d'un chapitre

<<contexte>>

## Matière disponible

Les leçons du chapitre (lis-les en entier) : <<lecons>>
Format : `templates/qcm.yaml` et `templates/qcm.schema.json`. Règles : `docs/guide-pedagogique.md` § 7.

## Fichier à écrire : `<<fichier_qcm>>`

- `module: "<<module_id>>"`, `chapitre: <<chapitre>>`, `tirage: 5`, `seuil: 0.8`.
- Une banque d'**au moins 12 questions**, au moins 2 par notion du chapitre.
- Identifiants `<<module_id>>-qNN`, à partir de `<<module_id>>-q<<premier_numero>>` (ils ne
  doivent pas reprendre ceux des autres chapitres).
- Chaque question : `objectif` et `notion` de la fiche, une mise en situation concrète du fil
  rouge, 4 choix. Elle teste la compréhension, pas la mémoire d'une phrase du cours.
- Les mauvaises réponses viennent d'**erreurs réelles et fréquentes** : plausibles pour
  quelqu'un qui a mal compris.
- Chaque choix a une explication qui commence par « Juste. » ou « Faux. », puis dit pourquoi.
- Varie la place de la bonne réponse et sa longueur : elle ne doit pas être souvent la plus longue.
- Aucun fait absent des leçons.

Défauts relevés par les relectures expert (module 0.2, décembre 2026) :

- **Sortie retouchée à la main** : une sortie montrée vient d'un relevé, tel quel. Pour changer
  un nom, rejoue le relevé. Un hash dépend du message, de l'auteur et de la date : il ne survit
  pas à une retouche.
- **Scénario copié** : ne reprends ni un exemple ni un mini-exercice des leçons, même avec
  d'autres noms ou des rôles inversés. Pose une autre question sur la même sortie, ou prends une
  autre situation.
- **Indice trop faible** : un code de sortie seul, un message coupé ou un symptôme partagé par
  plusieurs causes ne permet pas de conclure. L'énoncé donne ce qu'il faut pour une seule
  réponse défendable.
- **Choix éliminé par la forme** : un distracteur qui ne peut pas convenir à l'énoncé, par
  exemple une commande qui affiche toujours quelque chose alors qu'on demande « aucune ligne »,
  ne teste rien.
- **Longueur des choix** : la bonne réponse n'est ni la plus longue, ni nettement la plus courte.
- **Explication déduite** : une explication qui ne vient pas d'une leçon s'appuie sur une règle
  du cours que tu cites, ou elle se reformule avec les faits des leçons.
- **Bonne réponse trop courte** : compte-la sur toute la banque. Au chapitre 10, elle était la plus
  courte dans 10 questions sur 20.
- **Distracteur contredit par l'énoncé** : « a un conflit » quand l'énoncé dit « sans conflit ».
- **Leçon corrigée après le QCM** : recherche chaque citation du tableau des preuves dans la
  version finale des leçons.

- **Exemple du cours avec d'autres noms** : même suite de gestes et même conclusion, c'est une copie.
  Change la situation ou la question.
- **Choix juste à la lettre** : relis l'énoncé avec chaque distracteur. S'il remplit la condition
  écrite, ajoute à l'énoncé la condition qui l'exclut.
- **Bilan identique à celui du cours** : change les nombres, sinon on reconnaît la réponse.
- **Écart et rapport confondus** : dans une explication chiffrée, refais le calcul. Un écart en
  secondes peut grandir pendant que le rapport se réduit.
- **Outil absent des cours** : cherche chaque méthode dans les cours (`grep`). Si elle n'y est pas,
  explique-la dans l'énoncé, ou dis qu'il n'est pas nécessaire de la comprendre.

## Après toi

Le pilote valide le fichier (`python outils/qcm.py <<fichier_qcm>> --valider`). Ajoute la partie « QCM chapitre <<chapitre>> » à `<<journal>>`.
