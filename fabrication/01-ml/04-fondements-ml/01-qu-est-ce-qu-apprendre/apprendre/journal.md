## Recherche — 2026-11-26

### Décisions
- Découpage en 4 questions centrées strictement sur le périmètre de la notion `apprendre` (module 1.4, chapitre 1), sans empiéter sur les leçons suivantes du chapitre (`regles-ou-exemples`, `ia-ml-dl`, `faut-il-ml`, `types-problemes`, `autres-apprentissages`, `features-cible`) ni sur le détail mathématique du chapitre 3 (`apprendre-perte`) ou du chapitre 4 (`decoupage`, `biais-variance`). Les 4 questions couvrent : (1) la définition opérationnelle du machine learning (Samuel, Mitchell T/P/E, normes), (2) le concept de modèle face à l'algorithme d'apprentissage et la prédiction, (3) la différence entre apprendre (généraliser) et mémoriser, et (4) les limites, erreurs fréquentes et causes d'échec.
- Aucune question sur la machine requise ou les choix d'outils de la formation, conformément à la consigne (ces règles viennent d'`AGENTS.md` et de la fiche).
- Sélection de 12 pages candidates (dans la cible 3 à 12) mêlant sources primaires (documentation officielle scikit-learn, glossaire et cadre NIST AI 100-1, article scientifique de Pedro Domingos, référence MIT vers l'article de 1959 d'Arthur Samuel, glossaire officiel CNIL) et cours/ouvrages de référence (manuel de Tom Mitchell à CMU, Machine Learning Crash Course de Google en français et en anglais, MOOC scikit-learn d'Inria, revue scientifique Interstices d'Inria).
- Chaque question est couverte par au moins 4 pages candidates (Q1 : 7 pages, Q2 : 4 pages, Q3 : 5 pages, Q4 : 4 pages) afin de garantir une redondance suffisante si une page échoue à la lecture ou est un PDF peu exploitable.
- Toutes les URL ont été recopiées exactement telles qu'elles apparaissent dans les résultats de `search_web` (URL de redirection `vertexaisearch.cloud.google.com/grounding-api-redirect/...`), sans en deviner ni réécrire aucune.

### Écarté
- Pages issues de forums ou de plateformes de Q&A non vérifiées (`stackexchange.com`, `quora.com`) : interdit par les règles de qualité des sources.
- Blogs personnels, plateformes de contenu secondaire ou sites commerciaux (`devopsschool.com`, `howtolearnmachinelearning.com`, `mammothclub.com`, `data-bird.co`, `scribd.com`, `medium.com`, `towardsdatascience.com`, `machinelearningmastery.com`, `opinosis-analytics.com`, `angrick.me`, `annjose.com`, `faun.pub`, `betweenzeroandone.com`, `aiforeveryone.blog`, `centerconsulting.com`, `bb-ai.net`, `ismuniv.com`, `hugoinc.com`, `qlik.com`, `ninjaone.com`, `datacamp.com`, `unity.com`, `uax.com`, `hpe.com`, `mathworks.com`, `workday.com`, `sap.com`, `spglobal.com`, `verifywise.ai`, `solutions-numeriques.com`, `reply.com`, `acadigit.com`, `lemagit.fr`, `digischool.fr`, `axio-formation.com`, `codelabsacademy.com`, `msdconnect.fr`, `julien-gourdon.fr`, `educative.io`, `ibm.com`) : écartés au profit de documentations officielles, normes, articles scientifiques et cours institutionnels/universitaires.
- Pages `youtube.com` retournées dans certaines recherches : écartées car une vidéo n'est pas directement exploitable comme texte source fiable par le pilote et ne convient pas à une lecture hors ligne à faible connexion.
- `wikipedia.org` : source tertiaire écartée au profit de sources primaires et institutionnelles (NIST, CNIL, scikit-learn, Inria, CMU, MIT).
- Page supplémentaire du glossaire NIST sur « model » et page supplémentaire de la CNIL sur les biais : écartées pour rester dans la limite maximale de 12 pages candidates tout en gardant déjà au moins 4 sources par question (dont NIST AI 100-1, Domingos, Google MLCC et Interstices sur Q4, et scikit-learn, Google MLCC FR, Inria MOOC et CNIL sur Q2).

### Doutes
- Toutes les URL retournées par `search_web` sont des liens de redirection `https://vertexaisearch.cloud.google.com/grounding-api-redirect/...`. Il faudra vérifier lors de la lecture par le pilote que chaque redirection aboutit bien sur une page lisible (HTML ou PDF extractible) et non sur un mur de paiement, une erreur 404 ou une page vide côté JavaScript.
- Les candidats `cmu.edu` (Tom Mitchell), `mit.edu` (Arthur Samuel 1959) et `washington.edu` (Pedro Domingos 2012) pourraient pointer soit vers une fiche bibliographique courte, soit vers un PDF : il faudra vérifier après lecture qu'ils contiennent bien les formulations exactes attendues (notamment la citation de Tom Mitchell sur T, P, E et la phrase exacte d'Arthur Samuel en 1959, qui diffère de la paraphrase populaire « without being explicitly programmed »).
- Pour la question 4, il faudra vérifier après lecture que l'une des pages retenues (NIST AI 100-1, Domingos, Google MLCC ou Interstices) formule explicitement le contraste entre l'apprentissage statistique d'une machine et la compréhension humaine (absence de sens commun / corrélation vs compréhension), sinon il faudra ajouter une source dédiée lors de l'étape d'extraction.


## Extraction — 2026-11-26

### Décisions
- Extraction de 19 faits sourcés (`f1` à `f19`) à partir de 7 pages lues dans `pages/` (`nist-csrc-ml`, `cnil-ml`, `google-ml-intro-fr`, `sklearn-intro`, `sklearn-getting-started`, `google-mlcc-datasets-fr`, `nist-ai-rmf`), couvrant les questions 1, 2 et 4.
- Chaque citation a été recopiée mot pour mot depuis le texte exact des fichiers dans `pages/` (y compris les apostrophes typographiques `’`, tirets demi-cadratin `–` et espaces insécables des originaux), en évitant les phrases coupées par une césure de fin de ligne dans le PDF NIST AI 100-1 (`305576d258871392.txt`).
- La question 3 (« différence entre apprendre/généraliser et mémoriser par cœur ») a été placée dans `questions_sans_source: [3]` car aucune des 8 pages lues n'aborde explicitement la mémorisation par cœur face à la généralisation.
- Ajout dans `candidats.yaml` de 8 nouvelles pages candidates (Google MLCC Overfitting, Google MLCC Generalization, manuel ouvert `d2l.ai` sur la généralisation/mémorisation et sur le théorème No Free Lunch, page textuelle du MOOC scikit-learn d'Inria, page de Sebastian Raschka citant Tom Mitchell 1997, page de l'Université McGill sur Arthur Samuel 1959, et glossaire ML de Google for Developers) afin de couvrir intégralement la question 3 et de combler les sous-points manquants des questions 1, 2 et 4 après les échecs de lecture du tour précédent.

### Écarté
- `0496830bc50f1b63.txt` (MOOC scikit-learn d'Inria — `🎥 Introducing machine-learning concepts`) : écarté de `sources.yaml` car la page n'expose en HTML que le menu latéral et les instructions de navigation des diapositives ; le contenu des diapositives n'est pas présent dans le texte extrait.
- Les 4 pages en erreur dans `pages.yaml` (CMU / Tom Mitchell : `TimeoutError` ; MIT / Arthur Samuel : `PdfReadError` ; University of Washington / Pedro Domingos : `TimeoutError` ; Interstices / Inria : `SSL: CERTIFICATE_VERIFY_FAILED`) : non listées dans `sources.yaml`, conformément à la consigne.
- Citation des lignes 514–516 de `db8bd5fb915cd120.txt` (Google MLCC FR : « La qualité et la taille de l'ensemble de données sont beaucoup plus importantes que vous utilisez pour créer votre modèle ») : écartée car la phrase française comporte une erreur de traduction automatique (un mot manquant avant « que vous utilisez »). Seule la statistique claire de la ligne 535 (80 % du temps sur les données) a été retenue.

### Doutes
- **Question 3 (sans source à ce tour)** : aucune des pages effectivement lues ne contraste la généralisation avec la mémorisation par cœur des exemples d'entraînement. Des pages dédiées (Google MLCC Overfitting/Generalization, `d2l.ai`, MOOC Inria en texte) ont été ajoutées à `candidats.yaml` pour lecture par le pilote.
- **Question 1 (sous-points Samuel 1959 et Mitchell 1997)** : les définitions générales du ML sont bien couvertes (NIST, CNIL, Google, scikit-learn), mais les formulations classiques d'Arthur Samuel (1959) et de Tom Mitchell (1997 : tâche T, performance P, expérience E) manquent encore suite aux erreurs de lecture de `cmu.edu` et `mit.edu`. Deux nouvelles pages candidates (`sebastianraschka.com` et `mcgill.ca`) ont été ajoutées à `candidats.yaml`.
- **Question 2 (distinction explicite algorithme vs modèle entraîné)** : les pages lues (Google, CNIL, scikit-learn) définissent bien le modèle, ses paramètres appris et la prédiction sur de nouvelles données, mais la documentation scikit-learn regroupe algorithmes et modèles sous le terme d'« estimateur ». Le glossaire ML de Google for Developers a été ajouté à `candidats.yaml` pour disposer d'une distinction plus nette.
- **Question 4 (théorème « No Free Lunch »)** : les limites liées aux données, à la représentativité, aux biais et à la perte de contexte sont bien documentées (NIST AI 100-1, Google, scikit-learn), mais l'absence d'algorithme universel n'est pas couverte suite aux échecs sur Domingos et Interstices. Les pages `d2l.ai` ajoutées à `candidats.yaml` visent à combler ce manque.
- **Traduction automatique des pages Google en français** : `19758a4c8f5640ed.txt` et `db8bd5fb915cd120.txt` portent la mention « Google utilise la technologie IA pour traduire le contenu dans votre langue préférée ». Les phrases retenues ont été vérifiées pour leur cohérence technique, et les nouvelles pages Google ajoutées à `candidats.yaml` sont en version originale anglaise.
- **Version ancienne de scikit-learn (`114027fae0a3b789.txt`)** : cette page correspond à scikit-learn 0.21.3 (copyright 2019). Seules des définitions conceptuelles générales et stables (`f4`, `f5`) en ont été extraites ; les faits relatifs à l'API proviennent de `a110185e69deb6b4.txt` (scikit-learn 1.9.1).


## Correction 1 — 2026-11-26

### Défauts du rapport et actions menées
- **Bloquant `question-sans-fait` (question 3 sans fait sourcé)** :
  - *Cause* : au tour précédent, aucune des 8 pages lues n'opposait explicitement la généralisation à la mémorisation par cœur des exemples d'entraînement.
  - *Correction* : lecture intégrale des nouvelles pages récupérées par le pilote (`4d0be5c9b59f9c7c.txt`, `e6de5704866f9234.txt`, `d23b5e5f159bf091.txt`), ajout de trois sources (`google-mlcc-overfitting-fr`, `d2l-generalization`, `samuel-1967-checkers`) et extraction de 9 nouveaux faits (`f20` à `f28`), plus ajout de la question 3 à `f11`. La question 3 est désormais couverte par 8 faits issus de 4 sources (`f11`, `f21`–`f27`) et `questions_sans_source` est passé à `[]`.
- **Alertes `page-illisible` (5 URL en erreur : 4 `PdfStreamError`/`PdfReadError`, 1 `URLError` SSL)** :
  - *Cause* : ces 5 URL de `candidats.yaml` (CMU, MIT, University of Washington, Interstices, première URL d2l.ai) n'ont pas pu être lues par le pilote.
  - *Ce qui a été changé / conservé* : aucune de ces pages n'est citée dans `sources.yaml`. Les sources de remplacement lues par le pilote (`4d0be5c9b59f9c7c.txt`, `e6de5704866f9234.txt`, `d23b5e5f159bf091.txt`) couvrent les points visés (Arthur Samuel sur le jeu de dames, mémorisation vs généralisation, théorème *No Free Lunch*). `candidats.yaml` n'a pas été modifié puisque toutes les questions sont désormais couvertes.
- **Alertes `doute` (question 3 sans source)** :
  - *Correction* : résolues par l'extraction des faits `f21`–`f27` et le passage de `questions_sans_source` à `[]`.
- **Alerte `contournement` (« bypass slow academic hosts » dans le résumé de réflexion du tour précédent)** :
  - *Cause* : formulation maladroite en anglais lors du tour précédent pour décrire la recherche d'autres sources lisibles après les erreurs `TimeoutError`/`PdfStreamError` signalées par le pilote.
  - *Correction* : aucune règle n'a été ni ne sera contournée ; toutes les extractions s'appuient exclusivement sur le texte exact des fichiers lus dans `pages/`.

### Décisions
- Ajout de `google-mlcc-overfitting-fr` (`4d0be5c9b59f9c7c.txt`), `d2l-generalization` (`e6de5704866f9234.txt`) et `samuel-1967-checkers` (`d23b5e5f159bf091.txt`) dans `sources.yaml` (total : 10 sources lues, 28 faits `f1`–`f28` couvrant les 4 questions).
- Les 19 faits existants (`f1`–`f19`) validés au tour précédent ont été conservés intacts (seul `f11` a été rattaché à `[3, 4]` en plus de `[4]`, car sa citation porte directement sur la capacité à prédire sur des données jamais vues).
- Pour `samuel-1967-checkers` (PDF OCR de 1967), seules des phrases continues sans césure de fin de ligne ni erreur d'OCR ont été retenues (`f20`–`f22`).
- Pour `d2l-generalization`, les citations retenues (`f27`, `f28`) ont été choisies sans formules LaTeX afin d'assurer une correspondance textuelle exacte et lisible.

### Écarté
- `afb7bdcb752d4f27.txt` : doublon exact de `4d0be5c9b59f9c7c.txt` (`Surapprentissage | Machine Learning | Google for Developers`, 745 lignes, 17 190 caractères).
- `3121820c98f25a14.txt` : doublon exact de `0496830bc50f1b63.txt` (MOOC scikit-learn d'Inria, uniquement le menu de navigation sans le texte des diapositives).
- `4b37a41b25eaf0fb.txt` : doublon exact de `19758a4c8f5640ed.txt` (`Qu'est-ce que le machine learning ?`, déjà inclus comme `google-ml-intro-fr`).
- `8b7713db75a6c739.txt` : fichier binaire (`application/octet-stream`, 54 133 octets) illisible en texte par l'outil de lecture ; écarté de `sources.yaml`.

### Doutes
- **Formulation de Tom Mitchell (1997 : tâche T, performance P, expérience E)** : aucune des pages texte lisibles dans `pages/` ne la contient (`cmu.edu` a échoué par `PdfStreamError` et `8b7713db75a6c739.txt` est un fichier binaire illisible). La question 1 reste solidement couverte par 5 sources (NIST, CNIL, Google, scikit-learn, Arthur Samuel), mais lors du plan et de la rédaction de la leçon il ne faudra pas citer de mémoire la formulation exacte de Mitchell (soit l'omettre, soit la signaler par `TODO(vérifier)`).
- **Traduction automatique par IA sur `4d0be5c9b59f9c7c.txt`** : la page Google en français porte la mention de traduction automatique par IA ; les quatre phrases retenues (`f23`–`f26`) ont été vérifiées pour l'absence d'erreur de traduction et sont recoupées par les sources originales en anglais (`sklearn-getting-started`, `d2l-generalization`, `samuel-1967-checkers`).
- **Date de publication et licence de `d2l-generalization` (`e6de5704866f9234.txt`) et licence de `samuel-1967-checkers` (`d23b5e5f159bf091.txt`)** : non indiquées dans les textes extraits, donc renseignées à `inconnue`.


## Plan — 2026-11-26

### Décisions
- **Une seule idée nouvelle centrée sur le sens d'« apprendre » pour une machine** : ajuster les paramètres d'un modèle mathématique à partir de données passées pour prédire sur des cas nouveaux jamais vus, par opposition à la mémorisation de l'historique. Ce périmètre respecte strictement le découpage du chapitre 1 (`regles-ou-exemples`, `ia-ml-dl`, `faut-il-ml`, `types-problemes`, `autres-apprentissages`, `features-cible`) et renvoie les concepts formels aux chapitres dédiés (`premier-modele` et `api-sklearn` au chapitre 3, `decoupage`, `generalisation` et `biais-variance` au chapitre 4, `biais-donnees` au chapitre 6).
- **Alignement strict de chaque point sur `sources.yaml`** (`f1`, `f2`, `f3`, `f4`, `f5`, `f6`, `f7`, `f8`, `f10`, `f11`, `f14`, `f16`, `f17`, `f18`, `f23`, `f24`, `f25`, `f26`) :
  - Étape 1 (définition du ML) : `f1`, `f2`, `f3`.
  - Étape 2 (cycle entraînement puis prédiction sans réentraîner) : `f4`, `f6`, `f7`, `f8`, `f10`.
  - Étape 3 (apprendre vs mémoriser, tester sur un autre jeu de données) : `f5`, `f11`, `f23`, `f24`, `f25`, `f26`.
  - Étape 4 et pièges (perte de contexte des phénomènes humains complexes, illusion d'objectivité, qualité et représentativité des données) : `f14`, `f16`, `f17`, `f18`.
  - Les formulations non sourcées sur la « compréhension humaine » ont été évitées au profit des faits sourcés (`f2`, `f6`, `f14`, `f17`).
- **Ancrage dans le fil rouge dès l'exemple et le mini-exercice** : l'exemple en Python pur (sans scikit-learn, non encore enseigné) met en scène Grâce à Kinshasa qui teste trois seuils candidats sur 6 prêts passés fictifs (taux d'endettement et retard constaté) pour retenir le meilleur paramètre (6/6), puis utilise ce modèle entraîné sans le réentraîner sur 3 nouveaux prêts jamais vus (2/3). Cela illustre `f4`, `f5`, `f6`, `f7`, `f8`, `f10`, `f11` et `f26` en s'appuyant uniquement sur le Python acquis avant le module 1.4.
- **Mini-exercice sur le « modèle-dictionnaire »** : faire analyser au comité de crédit un dictionnaire Python mémorisant la fiche exacte `(montant, durée, activité)` de chacun des 5 000 prêts historiques (100 % sur l'historique) permet d'évaluer directement l'objectif observable (expliquer, comparer, justifier) tout en évitant le cas ambigu de deux prêts partageant le même taux d'endettement.
- **Analogie des annales du bac avec limite explicite** : proche du quotidien d'Awa (bac scientifique), elle oppose mémorisation et dégagement d'une méthode, en rappelant aussitôt que le modèle reste une relation mathématique dérivée de données pouvant perdre du contexte humain (`f6`, `f17`).
- **`notions_prealables: []`** : c'est la première leçon du module 1.4 ; aucune notion précédente du module n'est enseignée.
- **Vocabulaire limité à 3 termes nouveaux (`machine learning`, `modèle`, `entraînement`)** : `machine learning` (A) et `modèle` sont prévus par la fiche ; `entraînement` (B) figure déjà dans `docs/glossaire.md` pour le module 1.4 et est indispensable au raisonnement. `modèle` est classé en catégorie B conformément à `docs/guide-pedagogique.md` § 3.1 (mot français transparent dont l'anglais *model* est indiqué entre parenthèses à la première apparition).

### Écarté
- **Formulation formelle de Tom Mitchell (1997 : tâche T, performance P, expérience E)** : absente de `sources.yaml` (relevé lors de l'extraction) et trop abstraite pour la première leçon du module. Les définitions sourcées du NIST, de la CNIL, de Google et de scikit-learn suffisent.
- **Travaux d'Arthur L. Samuel sur le jeu de dames (`f20`, `f21`, `f22`)** : écartés pour garder la leçon concise et ancrée sur un seul fil rouge (la microfinance de Kinshasa).
- **Introduction des termes formels *surapprentissage* (*overfitting*) et *généralisation*** : reportés au chapitre 4 (`generalisation`, `biais-variance`) pour respecter la règle d'une seule idée nouvelle et la limite de 3 termes nouveaux. Les faits `f23`–`f25` sont mobilisés en langage simple sans introduire ces mots techniques.
- **API `fit` / `predict` de scikit-learn (`f9`)** : reportée au chapitre 3 (`premier-modele`, `api-sklearn`) ; l'exemple reste en Python pur.
- **Statistique des 80 % du temps sur les données (`f12`), taxonomie des biais et effets secondaires (`f13`, `f15`, `f19`), réseaux surparamétrés et théorème *No Free Lunch* (`f27`, `f28`)** : écartés car ils relèvent des chapitres 2 et 6 ou d'un niveau trop avancé pour une première notion.

### Doutes
- **Cohérence du vocabulaire entre `fiche.md` et `docs/glossaire.md`** :
  1. `machine learning` et `modèle` ne figurent pas encore dans `docs/glossaire.md` (il faudra les ajouter au glossaire au moment de la rédaction, conformément à `docs/glossaire.md`).
  2. Dans `fiche.md` (ligne 91), `machine learning, modèle` sont regroupés sur une même ligne en catégorie `A`, alors que `modèle` (mot français transparent, *model* en anglais) relève de la catégorie `B` selon `docs/guide-pedagogique.md` § 3.1. Le plan retient `B` pour `modèle` ; à confirmer avant la rédaction.
- **Frontière entre « une idée » et « deux idées »** : l'étape 4 de l'explication pose les limites de l'apprentissage mathématique (perte de contexte humain, illusion d'objectivité, données non représentatives) en complément du cœur de la notion (entraîner un modèle pour prédire sur des cas nouveaux plutôt que mémoriser). À la rédaction, cette quatrième étape devra rester brève (par exemple un court paragraphe ou un encadré `<Attention>`) pour ne pas devenir une seconde notion ni anticiper le chapitre 6 (`biais-donnees`).
- **Absence de la définition de Tom Mitchell dans `sources.yaml`** : sans impact sur ce plan puisqu'elle a été volontairement écartée au profit de définitions plus concrètes et sourcées.


## Rédaction — 2026-11-26

### Décisions
- **Suivi strict de `plan.yaml` et du rythme pédagogique** : ouverture sur le fil rouge de Kinshasa (Grâce, 5 000 prêts fictifs, deux questions du comité de crédit), définition du **modèle** (*model*) puis du **machine learning** (en français : apprentissage automatique) avant l'**entraînement** (*training*), opposition apprendre vs mémoriser, analogie des annales du bac avec sa limite explicite, encadré `<Attention>` sur les limites (perte de contexte humain, perception d'objectivité, échantillons non représentatifs, qualité des données), exemple exécutable en Python pur (`apprendre_seuil.py`) et mini-exercice sur le modèle-dictionnaire.
- **Ordre d'introduction des termes sans jargon préalable** : le terme **modèle** (*model*) est défini juste avant d'apparaître dans la définition du **machine learning**, et « paramètres » est expliqué en mots simples (« réglages internes ») à sa première apparition. Les termes **modèle** (B) et **entraînement** (B) suivent `plan.yaml` et `docs/guide-pedagogique.md` § 3.1.
- **Limites placées dans un seul `<Attention>`** : conforme au doute relevé dans le plan, cela permet de couvrir les faits `f14`, `f16`, `f17` et `f18` sans créer une deuxième notion ni anticiper le chapitre 6 (`biais-donnees`), tout en conservant les nuances exactes de la source (`peut`, `parfois`, `souvent`, `peuvent`).
- **Exemple Python autonome et conforme à l'étape 1** : code Python pur (sans scikit-learn), noms de variables et commentaires en anglais, sorties en français, mettant en évidence un score de 6/6 sur l'historique face à 2/3 sur trois nouveaux prêts (dont un prêt à 0,42 remboursé à l'heure).
- **Renvois de sources groupés par bloc sans répétition dans un même paragraphe** : les 7 sources citées reprennent exactement les titres, éditeurs, URL et dates de consultation de `sources.yaml`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Certains systèmes informatiques s'adaptent à partir de données… » | f1 |
| « Pour prédire, ils s'appuient sur une relation mathématique… » | f6 |
| « Tirer des informations utiles de données via des modèles mathématiques… » | f2 |
| « Ce domaine s'appelle le **machine learning**… » | f2 |
| « Pour construire un modèle, on lui fournit d'abord des exemples passés… » | f3, f7 |
| « Cette étape cherche les réglages internes (les paramètres)… » | f8 |
| « En général, on part d'exemples connus pour prédire… » | f4 |
| « Une fois ajusté aux données, le modèle peut prédire… » | f10 |
| « Ajuster un modèle ne garantit pas de bonnes prédictions… » | f11 |
| « S'il mémorise trop étroitement les exemples d'entraînement… » | f23 |
| « Il réussit alors très bien sur l'historique, mais échoue… » | f24 |
| « Ton objectif est de bien prédire sur des cas nouveaux… » | f25, f26 |
| « On apprend donc des propriétés sur un jeu de données… » | f5 |
| « Cette image a une limite : un modèle reste une relation… » | f6 |
| « Représenter des situations humaines complexes par un modèle… » | f17 |
| « On suppose parfois que ces systèmes fonctionnent bien… » | f14 |
| « On les perçoit aussi souvent comme plus objectifs… » | f14 |
| « Or des échantillons non représentatifs créent souvent… » | f16 |
| « Des données de mauvaise qualité peuvent altérer la fiabilité… » | f18 |

### Écarté
- **Introduction des termes *surapprentissage* (*overfitting*) et *généralisation*** : écartée conformément à `plan.yaml` pour garder une seule idée nouvelle et rester dans la limite de trois termes nouveaux (ils sont prévus au chapitre 4).
- **Modification de `docs/glossaire.md`** : écartée pour cette tâche car la consigne interdit d'écrire hors des fichiers indiqués (`lecon.mdx` et `journal.md`). Les termes `machine learning` et `modèle` devront être ajoutés au glossaire lors de l'assemblage du chapitre ou d'une étape dédiée.
- **Usage de scikit-learn dans l'exemple** : écarté comme prévu dans `plan.yaml`, la bibliothèque n'étant introduite qu'au chapitre 3.

### Doutes
- **Catégorie de `modèle` entre `fiche.md` (A) et `plan.yaml` / `docs/guide-pedagogique.md` § 3.1 (B)** : la leçon suit `plan.yaml` (`un **modèle** (*model*)`, catégorie B) car le mot français transparent s'emploie en français courant dans la profession. À confirmer si le mainteneur souhaite finalement le classer en A ou aligner `fiche.md`.
- **Absence de `machine learning` et `modèle` dans `docs/glossaire.md`** : signalée ici pour ajout ultérieur, sans modification du glossaire dans cette tâche.
- **Vérifications déléguées au pilote** : exécution réelle du script `apprendre_seuil.py` et correspondance exacte avec le bloc `text`, compilation MDX, comptage exact des mots et longueur exacte de chaque phrase.


## Correction 1 — Rédaction — 2026-11-26

### Défauts du rapport et actions menées
- **Bloquant `sortie-differente` (`lecon.mdx:23`)** :
  - *Cause* : la troisième ligne imprimée par `apprendre_seuil.py` contenait le caractère accentué `ê` (`Score sur nouveaux prêts : 2/3`), que l'exécution Python sous Windows a émis dans l'encodage local de la console avant décodage UTF-8, produisant `prts` dans la sortie capturée.
  - *Ce qui a été changé* : remplacement de `Score sur nouveaux prêts` par `Score sur nouveaux dossiers` dans le script Python, dans le bloc `text` attendu et dans le paragraphe explicatif qui suit. Cette formulation reste en français naturel et cohérente avec le vocabulaire de l'exemple (« ces six dossiers »), tout en évitant un défaut d'encodage de la sortie console sous Windows (système d'Awa).
- **Alertes `source-inutilisee` (`d2l-generalization`, `google-mlcc-datasets-fr`, `samuel-1967-checkers`)** :
  - *Cause* : ces trois sources figurent dans `sources.yaml` mais aucun de leurs faits (`f12`, `f20`–`f22`, `f27`–`f28`) n'est retenu dans `plan.yaml` (`faits_utilises`).
  - *Ce qui n'a pas été changé (et pourquoi)* : ces trois sources restent non citées dans `lecon.mdx`, et `sources.yaml` n'est pas modifié (seuls `lecon.mdx` et `journal.md` sont dans le périmètre de cette tâche). `f12` (80 % du temps consacré aux données) relève de la préparation des données, `f27`–`f28` (réseaux surparamétrés et théorème *No Free Lunch*) dépassent le niveau d'une première leçon du module 1.4, et `f20`–`f22` (jeu de dames de Samuel) introduiraient un second contexte hors du fil rouge de Kinshasa. Les ajouter nuirait à la règle d'une seule idée nouvelle et au suivi de `plan.yaml`.
- **Alerte `fait-sans-renvoi` (« Sur les 5 000 prêts historiques, ce programme obtient 100 % de bonnes réponses. »)** :
  - *Cause* : la phrase du mini-exercice comporte des nombres (`5 000`, `100 %`) sans mention explicite qu'il s'agit de données fictives dans la phrase elle-même.
  - *Ce qui a été changé* : reformulation en « Sur ces 5 000 prêts fictifs, ce programme obtient 100 % de bonnes réponses. », conformément à `docs/guide-pedagogique.md` § 4 (préciser qu'un chiffre non sourcé est inventé pour l'exemple).
  - *Ce qui n'a pas été changé (et pourquoi)* : aucun renvoi `[^…]` n'est ajouté, car il s'agit du jeu de données fictif du fil rouge défini dans la fiche du module (la consigne précise qu'il n'y a pas de renvoi sur un exemple du fil rouge ni sur une consigne pédagogique).
- **Alerte `contournement` (sur le résumé de réflexion du tour précédent concernant *dataset* vs *jeu de données*)** :
  - *Cause* : lors du tour précédent, la leçon avait traduit *dataset* par « jeu de données » à la ligne 9 alors que `dataset` est un terme de catégorie A dans `docs/glossaire.md` (introduit en module 0.5) et cité en exemple dans `AGENTS.md` § 5.
  - *Ce qui a été changé* : remplacement de « un jeu de données » par « un **dataset** (en français : jeu de données) » à la ligne 9 de `lecon.mdx`, afin de respecter strictement `AGENTS.md` § 5, `docs/glossaire.md` et `docs/guide-pedagogique.md` § 3 et § 3.1 (terme de catégorie A conservé en anglais, rappelé à sa première apparition dans la leçon).

### Décisions
- Conservation intégrale des passages déjà conformes de `lecon.mdx` (explication, analogie, encadré `<Attention>`, logique du script Python, mini-exercice, solution et liste des 7 sources en bas de page).
- Mise à jour de la table des affirmations ci-dessous pour la seule phrase factuelle reformulée (ligne 9, fait `f5`).

### Table des affirmations (mise à jour de la phrase modifiée)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « On apprend des propriétés d'un **dataset**… » | f5 |
| « Sur ces 5 000 prêts fictifs… » | exemple fictif du fil rouge (fiche du module), sans renvoi |

### Écarté
- Ajout de `sys.stdout.reconfigure(encoding="utf-8")` dans `apprendre_seuil.py` : écarté car ce détail technique surchargerait inutilement un premier exemple de machine learning alors qu'un libellé en français naturel sans accent (`nouveaux dossiers`) résout proprement le problème d'encodage sous Windows.
- Modification de `sources.yaml` pour supprimer les trois sources non citées : écartée car la tâche n'autorise d'écrire que dans `lecon.mdx` et `journal.md`.

### Doutes
- **Catégorie de `modèle` entre `fiche.md` (A) et `plan.yaml` / `docs/guide-pedagogique.md` § 3.1 (B)** : inchangé (`un **modèle** (*model*)`), à trancher par le mainteneur lors de la validation du chapitre.
- **Absence de `machine learning` et `modèle` dans `docs/glossaire.md`** : inchangé, à ajouter lors d'une étape autorisant la modification du glossaire.
- **Vérifications déléguées au pilote** : réexécution de `apprendre_seuil.py` et comparaison avec le bloc `text`, compilation MDX, comptage des mots et longueur des phrases.


## Correction relecture-1 — 2026-11-26

### Défauts du rapport et actions menées

- **Bloquant 1 — Comment vérifier (l.3, 9)** :
  - *Cause* : la leçon parlait de tester sur « un autre » jeu sans expliquer comment Grâce procède avec un seul lot de 5 000 prêts.
  - *Correction* : ajout d'un paragraphe concret juste après `f5` expliquant que Grâce met de côté une partie de son lot fictif (par exemple 1 000 dossiers que le programme ne voit jamais pendant l'entraînement), entraîne son modèle sur le reste, puis mesure son score sur cette part réservée, sans introduire encore le terme *train/test*.
- **Majeur 2 — Réponse au titre en une phrase (l.5-9)** :
  - *Cause* : l'idée clé du plan distinguant l'apprentissage de la mémorisation n'était pas formulée en une phrase nette.
  - *Correction* : ajout en tête du quatrième paragraphe de la phrase clé : « Apprendre, c'est ajuster les paramètres d'un modèle pour bien prédire sur des cas jamais vus, pas mémoriser. »
- **Majeur 3 — Fidélité aux sources (l.5)** :
  - *Cause* : la phrase CNIL englobait à tort toute statistique dans l'IA, et la phrase NIST traduisait *accuracy* par « précision » en omettant « apprennent » et le statut de définition.
  - *Correction* : reformulation fidèle à `f2` (« branche de l'intelligence artificielle… Elle donne aux machines la capacité d'apprendre à partir de données ») et à `f1` (« Par définition, ces systèmes s'adaptent et apprennent sur des données pour améliorer leur exactitude (faire moins d'erreurs) »).
- **Majeur 4 — Faits sans renvoi (l.9)** :
  - *Cause* : les deux phrases sur la mémorisation trop étroite se répétaient et ne portaient pas clairement `[^google-mlcc-overfitting-fr]` ; le nom du phénomène manquait.
  - *Correction* : fusion en une phrase unique couvrant `f23` et `f24`, mention du terme *overfitting* (vu plus loin), et regroupement du renvoi `[^google-mlcc-overfitting-fr]` en fin de paragraphe pour couvrir les trois phrases issues de cette source.
- **Majeur 5 — « Données réelles » (l.9, 70)** :
  - *Cause* : opposer « historique » et « données réelles » laissait croire que l'historique n'est pas réel.
  - *Correction* : remplacement par « de nouveaux clients, arrivés après l'entraînement » dans l'explication et dans la solution 3.
- **Majeur 6 — La règle et le score (l.21, 35)** :
  - *Cause* : la règle de prédiction et le sens du score (*accuracy* = exactitude) restaient implicites, et `sum((ratio >= threshold) == late ...)` empilait des notions non vues à l'étape 0 (`True` vaut 1, expression génératrice).
  - *Correction* : formulation explicite de la règle et du score/exactitude en français dans l'introduction de l'exemple, et remplacement de la ligne `sum(...)` par une fonction `count_correct(loans, threshold)` utilisant une boucle `for` et un compteur `correct`.
- **Majeur 7 — « Ajuster » (l.7, 9)** :
  - *Cause* : le verbe « ajuster » était utilisé sans définition préalable.
  - *Correction* : définition explicite une fois dans le paragraphe sur l'entraînement (« Entraîner (ajuster) ce modèle… ») et emploi de « entraîné » / « Entraîner » ailleurs.
- **Majeur 8 — L'exemple et la mémorisation (l.19-54)** :
  - *Cause* : le commentaire de sortie laissait croire que l'erreur sur le taux 0,42 venait d'une mémorisation, sans signaler la taille minuscule du jeu de test (3 dossiers).
  - *Correction* : précision explicite que ce n'est pas une mémorisation (le modèle simplifie trop avec une seule variable et trois seuils candidats) et qu'un score sur trois dossiers fictifs ne mesure presque rien.
- **Majeur 9 — Solution 1 (l.68)** :
  - *Cause* : le « Non » sec ne tenait pas compte de l'apprentissage par cœur (*rote learning*) décrit par Samuel (`f21`) et ne fondait pas la réponse sur la généralisation (`f25`).
  - *Correction* : reformulation en « Pas au sens utile : il a mémorisé l'historique et ne sait rien dire d'un cas inédit », mention sourcée de l'apprentissage par cœur (*rote learning*) étudié par Arthur Samuel (`[^samuel-1967-checkers]`) et fondation de la réponse sur la généralisation (définie immédiatement : « bien prédire sur des cas nouveaux ») avec `[^google-mlcc-overfitting-fr]`.
- **Majeur 10 — Encadré Attention (l.13-17)** :
  - *Cause* : l'encadré était abstrait, détaché de Grâce, et perdait trois nuances de `nist-ai-rmf` (`f14`, `f16`, `f18`).
  - *Correction* : ouverture sur le cas concret de Grâce (ses 5 000 prêts fictifs ne comptent que des clients déjà acceptés, pas les futurs demandeurs), puis reprise fidèle des formulations de `f16` (« peuvent fausser le système de façon systématique »), `f17` (perte de contexte), `f14` (« à tort ou à raison ») et `f18` (« la confiance qu'on peut lui accorder »).
- **Mineur 11 — l.5 (« intelligence artificielle » et « pour prédire »)** :
  - *Correction* : ajout de la demi-phrase de rappel (« domaine plus large vu bientôt ») et précision « Pour prédire un retard de paiement ».
- **Mineur 12 — l.3 (dataset et taux d'endettement)** :
  - *Correction* : introduction de **dataset** dès le premier paragraphe et présentation explicite du taux d'endettement comme colonne supplémentaire calculée (mensualité divisée par le revenu).
- **Mineur 13 — l.11 (limite de l'analogie)** :
  - *Correction* : formulation explicite de la différence (« contrairement à l'élève, le modèle ne comprend pas le problème. Il ajuste seulement des nombres dans une relation mathématique tirée des données. »), sans renvoi puisqu'il s'agit d'une déduction pédagogique.
- **Mineur 14 — l.33-34 (`best_score = -1`, trois seuils, commande de lancement)** :
  - *Correction* : explication du choix des trois seuils d'essai et de l'initialisation `best_score = -1` (dans le texte et en commentaire), plus consigne de lancement `python apprendre_seuil.py`.
- **Mineur 15 — l.45 (« Score sur les nouveaux dossiers »)** :
  - *Correction* : ajout de l'article « les » dans le script Python et dans le bloc `text` attendu (`Score sur les nouveaux dossiers : 2/3`).
- **Mineur 16 — l.60 (« presque 100 % » et combinaison inédite)** :
  - *Correction* : remplacement par « presque 100 % de bonnes réponses » et ajout de la phrase indiquant qu'un nouveau client a presque toujours une combinaison montant, durée et activité inédite.
- **Mineur 17 — Notes (CSRC SP 800-55v1 et regroupement)** :
  - *Correction* : ajout de « glossaire CSRC (SP 800-55v1) » dans la note `[^nist-csrc-ml]` (vérifié dans `pages/35021106035c6b78.txt`) et regroupement des renvois en évitant la répétition dans un même paragraphe et le hachage phrase par phrase.
- **Mineur 18 — Sources jamais citées (`d2l-generalization`, `google-mlcc-datasets-fr`, `samuel-1967-checkers`)** :
  - *Correction* : citation de `[^samuel-1967-checkers]` dans la solution 1 (fait `f21`), en conservant son URL réelle issue de `sources.yaml`.
  - *Ce qui n'a pas été changé (et pourquoi)* : `d2l-generalization` (`f27`, `f28`) et `google-mlcc-datasets-fr` (`f12`) ne sont pas cités dans `lecon.mdx` car ils relèvent de sujets avancés ou d'autres chapitres (théorème *No Free Lunch*, préparation des données), et `sources.yaml` n'est pas modifié car cette tâche n'autorise l'écriture que dans `lecon.mdx` et `journal.md`.

### Décisions

- Conservation intégrale des URL réelles mises à jour par le pilote dans les 8 notes de bas de page.
- Remplacement de la compréhension `sum(...)` par une fonction dédiée `count_correct` avec boucle `for` et compteur afin de rester au niveau exact de l'étape 0 tout en gardant le script lisible et conforme à PEP 8.
- Conservation de la leçon concise pour rester dans la cible de longueur malgré les ajouts demandés par la relecture.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « À Kinshasa, Grâce analyse 5 000 prêts fictifs… » (paragraphe 1) | exemple fictif du fil rouge (fiche du module), sans renvoi |
| « Le **machine learning** (en français : apprentissage automatique) est une branche… » | f2 (`cnil-ml`) |
| « Elle donne aux machines la capacité d'apprendre… » | f2 (`cnil-ml`) |
| « Par définition, ces systèmes s'adaptent et apprennent… » | f1 (`nist-csrc-ml`) |
| « Pour prédire un retard de paiement, une relation mathématique… » | f6 (`google-ml-intro-fr`) |
| « Pour créer un modèle, on l'entraîne sur des exemples passés… » | f2 (`cnil-ml`), f7 (`google-ml-intro-fr`) |
| « Entraîner (ajuster) ce modèle trouve les réglages internes… » | f8 (`cnil-ml`) |
| « Une fois entraîné, il prédit sur de nouveaux cas… » | f10 (`sklearn-getting-started`) |
| « Apprendre, c'est ajuster les paramètres d'un modèle… » | synthèse pédagogique de f6, f8, f11, f25 |
| « Entraîner un modèle ne garantit pas de bonnes prédictions… » | f11 (`sklearn-getting-started`) |
| « S'il mémorise trop étroitement l'entraînement… » | f23, f24 (`google-mlcc-overfitting-fr`) |
| « Ce piège s'appelle l'*overfitting* (vu plus loin). » | f23 (`google-mlcc-overfitting-fr`) |
| « Ton objectif est de bien prédire sur de nouveaux clients… » | f25, f26 (`google-mlcc-overfitting-fr`) |
| « En général, on apprend des propriétés d'un dataset… » | f4, f5 (`sklearn-intro`) |
| « Sur son unique lot fictif de 5 000 prêts, Grâce met… » | exemple fictif du fil rouge (fiche du module), sans renvoi |
| « Cette image a une limite : contrairement à l'élève… » | déduction pédagogique (sans renvoi) |
| « Les 5 000 prêts fictifs de Grâce ne comptent que… » | exemple fictif du fil rouge, sans renvoi |
| « Des échantillons non représentatifs peuvent fausser… » | f16 (`nist-ai-rmf`) |
| « Un modèle mathématique peut aussi perdre un contexte… » | f17 (`nist-ai-rmf`) |
| « On suppose parfois qu'il marche partout ; à tort ou à raison… » | f14 (`nist-ai-rmf`) |
| « Des données médiocres peuvent réduire la confiance… » | f18 (`nist-ai-rmf`) |
| « Arthur Samuel a étudié un apprentissage par cœur… » | f21 (`samuel-1967-checkers`) |
| « Ici, le but est de généraliser, donc bien prédire… » | f25 (`google-mlcc-overfitting-fr`) |
| « Sa vraie valeur se mesure sur des cas jamais vus… » | f26 (`google-mlcc-overfitting-fr`), rappel pédagogique dans la solution |

### Écarté

- **Option du point 8 (montrer le code du dictionnaire dans l'exemple)** : écartée pour ne pas déflorer le mini-exercice qui suit immédiatement (centré sur ce dictionnaire) et pour garder la leçon concise.
- **Retrait de `d2l-generalization` et `google-mlcc-datasets-fr` dans `sources.yaml`** : écarté car `sources.yaml` n'est pas dans les fichiers modifiables de cette tâche.
- **Ajout au glossaire (`docs/glossaire.md`) ou modification de `fiche.md`** : points signalés « Pour le mainteneur (hors leçon) », hors périmètre de cette tâche.

### Doutes

- **Vérifications déléguées au pilote** : exécution réelle du script mis à jour `apprendre_seuil.py` et correspondance exacte avec le bloc `text`, compilation MDX, comptage exact des mots et longueur exacte de chaque phrase.
- **Deux sources de `sources.yaml` non citées dans `lecon.mdx`** (`d2l-generalization`, `google-mlcc-datasets-fr`) : maintenues non citées faute de droit d'écriture sur `sources.yaml` et parce que leurs faits dépassent le périmètre de cette première leçon ; à retirer de `sources.yaml` par le pilote ou le mainteneur si souhaité.
