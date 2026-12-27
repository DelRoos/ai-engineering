# Tâche : un exercice

<<contexte>>

## L'exercice à produire

- **Identifiant** : <<exercice_id>>
- **Dossier** : `<<dossier_exercice>>`
- **Ligne de la fiche** : <<exercice_ligne>>
- **Leçons qu'il entraîne** (lis-les) : <<lecons>>

Modèle à copier : `templates/exercice/`. Règles : `docs/guide-pedagogique.md` § 5 et § 6,
`AGENTS.md` § 10.

## Ordre de travail (obligatoire)

1. **`solution/`** : la solution de référence, simple, lisible, commentée<<regle_commentaires>>.
2. **`tests/`** : `conftest.py` copié du modèle, puis `test_exercice.py`. Chaque `assert` a un
   message en français qui dit ce qui était attendu, ce qui a été obtenu et une piste. Utilise
   des valeurs **différentes** de celles de l'énoncé, et teste les cas limites. Un test qui
   vérifie seulement un type, ou une valeur codée en dur dans l'énoncé, est refusé.
3. **`starter/`** : la même signature que la solution, avec un corps qui lève
   `NotImplementedError("À toi de jouer : …")`. Il doit se charger sans erreur.
4. **`ENONCE.md`** : front matter (voir `docs/format-contenu.md` § 2.2), contexte local,
   ce qu'il faut faire, exemples, commande de vérification. Il suffit, avec le cours, pour réussir.
5. **`indices.md`** : 3 indices dépliables, du plus léger au plus précis, **jamais** le code
   complet ; plus un indice pour l'erreur la plus probable.
6. Données éventuelles : petites (moins de 5 Mo), dans le dossier, avec leur source et licence.

Les tests tournent sans réseau, en moins de 30 secondes et sous 1 Go de mémoire.

## Défauts trouvés au contrôle de production (module 0.2, décembre 2026)

- **L'outil n'échoue jamais pour de vrai** : si aucun test ne fait refuser une commande à l'outil
  (Git refuse un push, un commit vide, une fusion), une solution qui avale ses erreurs passe tout.
  Prévois au moins un cas où l'outil refuse vraiment, et vérifie que la fonction lève l'erreur
  annoncée.
- **Refus sans vérification de l'état** : après chaque refus, vérifie que rien n'a bougé
  (branches, `HEAD`, fichiers, dépôt distant).
- **Texte des messages testé** : ne tue jamais un mutant en testant le texte d'un message.
  Un mutant équivalent (deux vérifications qui se couvrent) se note au journal, avec sa raison.
- **Scène refaite à chaque test** : construis la scène une fois par session (par exemple avec
  `git fast-import`), puis copie-la pour chaque test. Compte les appels à l'outil : sur la machine
  de contrôle, chacun coûte environ 0,1 s.
- **Commande absente de la leçon** : si l'exercice en demande une, l'énoncé l'explique dans un
  tableau. Tout test qui l'exige doit pouvoir réussir avec ce tableau et la leçon.
- **Durée mesurée sous forte charge** : une durée prise sur une machine chargée est fausse. Note
  la charge avec la mesure ; le contrôle de production fait foi.
- **Résultat en ligne impossible à tester** : les tests tournent sans réseau. Vérifie les fichiers
  et l'état du dépôt local, guide la partie en ligne dans l'énoncé, et dis clairement ce que les
  tests ne prouvent pas (par exemple la couleur réelle d'un badge).
- **Écriture valable refusée** : un fichier de configuration peut s'écrire de plusieurs façons
  (en YAML, `on:` accepte un mot, une liste ou des clés). Teste le sens, pas la forme.

Défauts relevés sur le module 0.3 (l'apprenante écrit elle-même des tests, jugés sur des versions fausses) :

- **Limite de temps prise pour une boucle sans fin** : sur un PC lent, un lancement de pytest dure
  plusieurs secondes. Le message donne les deux causes : PC trop chargé, ou boucle.
- **Coût caché** : chaque version fausse relance pytest (1 à 2 s). Garde le nombre utile, trois
  lancements à la fois au plus, et arrête-toi au premier problème.
- **Test vide non repéré** : chaque test demandé doit être le seul à voir au moins une version
  fausse, ou être jugé à part.

## Après toi

Tu ne peux pas lancer les tests : le pilote le fait (`python outils/check.py <<dossier_exercice>> --production`).
Il vérifie que la solution passe, que le starter échoue proprement, que les tests refusent
une réponse qui ne calcule rien et qu'ils attrapent des versions fausses de ta solution
(opérateurs inversés, constantes changées, réponses vides). S'il signale des versions
« survivantes », **renforce les tests**, ne change pas la solution pour les contourner.
Relis donc tes tests avec soin : pour chaque test, quelle erreur de l'apprenant attrape-t-il ?
Ajoute la partie « Exercice <<exercice_id>> » à `<<journal>>`.
