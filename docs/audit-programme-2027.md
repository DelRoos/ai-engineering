# Audit du programme AI Engineer pour 2027

## Suivi des corrections du 16 décembre 2026

Ce rapport conserve les constats initiaux ci-dessous pour comparaison. Les modifications suivantes sont dans le dépôt.

- Le diagnostic de 0.0 sépare les contrôles du PC et les observations de l’apprenant. L’ancienne programmation du diagnostic devient l’exercice 64 de Python.
- Les premiers exercices fournissent les cadres nécessaires. Les contrôles d’entrée précèdent les calculs. Les cas de montants élevés, d’homonymes et de copies superficielles sont traités.
- Les neuf banques comprennent 38 questions de rappel, 63 d’application et 25 d’analyse. Les imports relèvent de O6. Les objectifs O4, O5 et O7 attendent leurs chapitres.
- Le terminal permet de travailler chapitre par chapitre. Les épreuves expertes figurent désormais dans les 14 fiches des étapes 4 à 6. Leur réalisation et les grilles de projet restent à produire.

## Bilan des contrôles locaux

Les 43 solutions passent leurs tests. Les 43 exercices échouent sur leur code de départ comme prévu. Les cinq tests du terminal passent. La plateforme génère 671 pages.

La validation des QCM couvre 9 chapitres Python sur 19. La validation globale reste bloquée sur O4, O5 et O7. Les deux relectures indépendantes ont été interrompues par une limite d’utilisation. Les statuts de publication restent inchangés. Le [registre par module](#vérifications-par-module-au-16-décembre-2026) recense les points à vérifier.

## Audit initial

**Avis au 15 décembre 2026 — Conserver les sept étapes et corriger l’entrée dans le parcours.** Le programme répond aux besoins techniques observés en 2026. Il devrait rester pertinent en 2027 si les projets vérifient la fiabilité et la maintenance des systèmes. Les cours disponibles ont une bonne structure. Le premier exercice obligatoire exige déjà de programmer avant le premier cours de Python. Je ne validerais pas encore l’autonomie du débutant.

## Qualité des cours réellement écrits

Les contrôles portent sur les 14 chapitres de 0.0 et 0.1. La relecture détaillée cible des passages et exercices à risque. Pour les étapes suivantes, seules la conception et les évaluations prévues peuvent être jugées. Une note globale de qualité donnerait une précision trompeuse.

| Vérification | Résultat et interprétation |
| --- | --- |
| Structure des cours | Les 88 leçons ont chacune au moins deux exemples et deux mini-exercices avec correction. Les 14 chapitres ont un encadré de vocabulaire. |
| Code et affichage | Les 14 chapitres passent la compilation MDX et les contrôles de code sous Python 3.13.4. Sur 473 blocs Python, le vérificateur en écarte explicitement 19, dont les saisies interactives et les boucles infinies volontaires. |
| Exercices | Les tests passent sur les 42 solutions et échouent sur les 42 codes de départ. Les 41 exercices Python demandent de compléter des fonctions. Les tests de réussite ne détectent pas un prérequis enseigné trop tard. |
| QCM | Les 9 banques sont valides séparément. Les 126 questions couvrent exactement deux fois chacune des 63 notions Python rédigées. Le contrôle global du module signale quatre objectifs sans question, de O4 à O7. |
| Lisibilité | Le contrôleur signale 51 phrases dépassant 20 mots. Certaines alertes portent sur des listes ou du texte technique. Les 11 mentions à vérifier dans le cours 0.0 restent visibles dans les deux premiers chapitres. |

**Ce qui fonctionne.** Les [premiers pas](../00-fondations/01-python/cours/01-premiers-pas.mdx) font écrire une affiche au marché, puis prédire le résultat d’un autre programme. La [leçon sur les boucles](../00-fondations/01-python/cours/05-repeter.mdx) passe de la lecture d’un programme à la gestion d’un stock. Ces changements de situation invitent à réutiliser une idée. Conserver cette progression dans les exercices notés.

### Trois corrections avant de recommander le parcours à un débutant

1. **0.0 — Vérifier son PC sans devoir programmer.** L’[énoncé de vérification](../00-fondations/00-preparer-son-pc/exercices/01-verification-installation/ENONCE.md) exige quatre fonctions, des ensembles, des chemins de fichiers et une exception. Fournir un diagnostic exécutable et demander de comprendre ses résultats. Déplacer l’écriture du diagnostic après le chapitre 14 de Python. Le [test d’environnement](../00-fondations/00-preparer-son-pc/exercices/01-verification-installation/tests/test_exercice.py) appelle deux fonctions écrites par le débutant. Une mauvaise réponse peut donc faire croire à une installation défectueuse. Isoler ces deux contrôles. Rendre les deux leçons de réinstallation de Windows accessibles uniquement à ceux qui en ont besoin.
2. **0.1 — Enseigner chaque outil avant de le noter.** L’[exercice 1](../00-fondations/01-python/exercices/01-affichage-etal/ENONCE.md) exige `return` et deux lignes de texte. Ses [indices](../00-fondations/01-python/exercices/01-affichage-etal/indices.md) proposent une f-string. L’[exercice 5](../00-fondations/01-python/exercices/05-bilan-premiers-pas/ENONCE.md) exige une exception et sa solution utilise des conditions. La [fiche Python](../00-fondations/01-python/fiche.md) place les f-strings au chapitre 3, les conditions au 4, `return` au 10 et `raise` au 14. Au total, 27 des 41 énoncés Python citent une erreur à lever. Commencer par des scripts avec des entrées variables fournies par les tests. Introduire les fonctions progressivement. Fournir la validation des entrées tant qu’elle n’a pas été enseignée.
3. **0.1 — Rééquilibrer les questions.** Les niveaux 1, 2 et 3 comptent respectivement 54, 70 et 2 questions. Le [guide pédagogique](guide-pedagogique.md) vise environ 30 %, 50 % et 20 %. À effectif constant, viser environ 38, 63 et 25 questions. Réécrire environ 23 questions pour faire diagnostiquer des erreurs inédites. Exemple de tâche à évaluer, une copie de liste modifie le stock d’origine, expliquer pourquoi et choisir la correction. Dans le [QCM 9](../00-fondations/01-python/qcm/09-des-collections-bien-outillees.yaml), rattacher les questions 115 et 116 sur les imports à O6. Les autres objectifs à venir restent à couvrir au fil de la rédaction.

### Cas techniques reproduits au-delà des tests

| Passage | Constat reproductible | Correction pédagogique proposée |
| --- | --- | --- |
| [Chapitre 9, ligne 22](../00-fondations/01-python/cours/09-des-collections-bien-outillees.mdx#L22) | Le cours annonce une combinaison sans copie mémoire. Avec un itérateur de trois entrées, sa consommation est complète dès la création de `product`, avant le premier résultat. | Expliquer la différence entre conserver les entrées et produire les résultats à la demande. Voir [itertools.product](https://docs.python.org/3/library/itertools.html#itertools.product). |
| [Chapitre 9, ligne 1465](../00-fondations/01-python/cours/09-des-collections-bien-outillees.mdx#L1465) | Après copie de `[[1]]`, ajouter 2 à la sous-liste de la copie donne aussi `[[1, 2]]` dans l’original. | Reprendre la nuance déjà bien expliquée au [chapitre 6](../00-fondations/01-python/cours/06-les-listes.mdx#L1188). Seule la liste extérieure est indépendante. Voir [copie superficielle](https://docs.python.org/3/library/copy.html). |
| [Exercice 8, caisse](../00-fondations/01-python/exercices/08-arrondi-monnaie/ENONCE.md) | Pour 100 000 000 et 100 000 000,01, la solution calcule un écart de 0,01 et déclare la caisse équilibrée. La [tolérance relative](https://docs.python.org/3/library/math.html#math.isclose) croît avec le montant. | Employer une mesure physique pour introduire la tolérance relative. Pour la caisse, définir la règle d’arrondi et vérifier des montants en unités monétaires entières. Ajouter un test de grand montant. |
| [Exercice 41, binômes](../00-fondations/01-python/exercices/41-combiner-itineraires-itertools/ENONCE.md) | Avec Abi, Abi et Fatou, la solution renvoie un binôme Abi–Abi et deux fois Abi–Fatou. Les [combinaisons](https://docs.python.org/3/library/itertools.html#itertools.combinations) distinguent les positions. | Préciser si deux chauffeurs peuvent avoir le même prénom. Utiliser des identifiants uniques et tester des homonymes. |

### Que faut-il ajouter au programme pour 2026 et 2027 ?

Les bases statistiques, la calibration, les tests A/B, les agents de longue durée, la supervision et le registre de modèles figurent déjà dans les fiches. Les ajouts suivants tiennent dans les modules existants.

| Emplacement | Travail à ajouter | Critère de réussite |
| --- | --- | --- |
| 1.1 et 4.1 | Confier une modification à un assistant sur un dépôt existant. Lui fournir un ticket, des contraintes et des tests indépendants. | L’apprenant repère un changement injustifié, le retire et explique la correction sans assistant. |
| 1.7, 4.2 et 4.7 | Traiter les mêmes données de marché à l’entraînement et dans l’API. Introduire une différence d’unité ou de traitement des valeurs absentes. | Un test détecte le décalage avant la livraison. Voir [Google, surveillance des pipelines ML](https://developers.google.com/machine-learning/crash-course/production-ml-systems/monitoring). |
| 3.4, 3.6 et 5.1 | Retirer l’accès à un document après une première réponse. Contrôler la recherche, les caches et la mémoire entre deux sessions. | Aucun contenu retiré ne réapparaît dans une nouvelle réponse, même en changeant d’utilisateur. |
| 3.9 et 3.10 | Fournir un petit jeu audio utilisable hors ligne, sous licence compatible et déjà annoté. Inclure des accents et des passages entre langues. | Mesurer séparément les erreurs selon les conditions. Expliquer les limites des sous-groupes peu représentés. Une personne seule peut réaliser l’exercice. |
| 4.6 à 4.8 | Remplacer une version de modèle, comparer les résultats et restaurer la précédente si la qualité baisse. | La version, les données de test et la décision sont traçables. Voir [Microsoft AI-300](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-300). |

**Vérifier la promesse de niveau expert.** Le guide pédagogique prévoit une épreuve dédiée par module dès l’étape 3. Les dix fiches de l’étape 3 comportent cette section. Aucune des quatorze fiches des étapes 4 à 6 ne la comporte. Réutiliser les incidents, audits et décisions produit des projets pour évaluer ces modules. Rendre explicites les critères de chaque épreuve et les relier à la grille du projet.

**Contrôles reproductibles.** Depuis la racine, lancer `python outils/contenu.py 00-fondations/01-python --executer --details` et répéter pour `00-fondations/00-preparer-son-pc`. Comparer `python outils/check.py 00-fondations --cible solution` et la même commande avec `--cible starter`. Vérifier chaque banque avec `python outils/qcm.py chemin-du-fichier.yaml --valider`, puis le module avec `python outils/qcm.py 00-fondations/01-python --valider`. Le passage interactif des QCM reste à implémenter dans [l’outil](../outils/qcm.py).

## Ce que les employeurs et les référentiels permettent de conclure

À Dakar, une [offre de stage Data et IA de septembre 2026](https://senjob.com/ml/jobseekers/ing%C3%A9nieur-data---ia_e_163657.html) demandait de partir d’un besoin métier, de prototyper et de présenter la solution. Les modules 1.8 et 6.1 vont dans ce sens. Dès le projet 1, je demanderais une décision à prendre, une mesure de départ et une démonstration du gain.

À Abidjan, [OLEA recherchait le 7 décembre 2026](https://www.emploi.ci/offre-emploi-cote-ivoire/senior-data-ai-engineer-abidjan-2104340) un profil senior associant Python, SQL, API, tests, Docker, données, recherche documentaire, agents et suivi en production. Les étapes 0 à 4 couvrent ces domaines. L’expérience demandée invite à distinguer les compétences démontrées par le portfolio de l’ancienneté professionnelle.

Ces deux annonces illustrent des attentes à deux niveaux. Elles ne mesurent ni les recrutements futurs ni l’ensemble du marché africain. Les référentiels [Microsoft AI-103](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103) et [Google Cloud Professional ML Engineer](https://cloud.google.com/learn/certification/machine-learning-engineer) confirment l’importance de savoir évaluer, déployer, sécuriser et surveiller les systèmes. Ces compétences peuvent se pratiquer localement.

## Ce que l’apprenant trouve dans le dépôt

La plateforme construit les [pages de modules](../plateforme/src/lib/fiches.ts) à partir des fiches. Le [lecteur de cours](../plateforme/src/lib/content.ts) utilise les fichiers MDX. Cette distinction explique pourquoi un chapitre peut avoir un titre, des objectifs et des leçons prévues sans cours rédigé.

| Étape | Modules | Chapitres prévus | Chapitres rédigés | Exercices prévus | Énoncés présents |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 · Fondations | 6 | 68 | 14 | 271 | 42 |
| 1 · Données et ML | 8 | 58 | 0 | 238 | 0 |
| 2 · Deep learning | 5 | 29 | 0 | 110 | 0 |
| 3 · LLM et agents | 10 | 83 | 0 | 335 | 0 |
| 4 · Production | 9 | 54 | 0 | 184 | 0 |
| 5 · Sécurité et gouvernance | 3 | 20 | 0 | 66 | 0 |
| 6 · Produit et carrière | 2 | 13 | 0 | 42 | 0 |
| **Total** | **43** | **325** | **14** | **1 246** | **42** |

Les 14 chapitres portent le statut `brouillon`. Cinq couvrent la préparation du PC et neuf les premiers chapitres Python. Les neuf fichiers de QCM concernent Python. La [fiche 0.0](../00-fondations/00-preparer-son-pc/fiche.md) indique que la vérification pratique suffit et que les relectures sont terminées. Il faut préciser cette exception dans la [règle de saut](../plateforme/src/content/commencer.ts).

Aucun énoncé de projet d’étape ni aucune grille de projet ne figure dans les étapes 0 à 6. Le [correcteur IA](../outils/correcteur-ia/README.md) est décrit et le script de progression annoncé reste à fournir. Les sections 7 et 8 ajoutent 14 modules. La section 9 décrit 57 projets répartis en 12 familles. Ces projets sont des sujets proposés, distincts des six livrables du parcours.

**Méthode.** Comptage des lignes des tableaux « Chapitres » des fiches, de leur colonne « Exercices » et des fichiers de cours, énoncés et QCM. Les modèles et démonstrations sont exclus. Les 14 chapitres représentent 4,3 % du nombre prévu. Ce ratio ne mesure ni la qualité ni la part du travail accomplie. Audit documentaire du dépôt local, sans test de charge, mesure matérielle ou inspection du site déployé.

## Les décisions prioritaires

### 1. Montrer précisément ce qui est accessible

La [page d’accueil](../plateforme/src/content/landing.ts) annonce que tout le parcours est dans le dépôt. Sa FAQ précise que la rédaction continue. Le [README](../README.md) indique encore que les cours et exercices restent à rédiger. Afficher dès l’accueil les chapitres disponibles, leur statut et le prochain chapitre en préparation. Calculer ces nombres depuis les fichiers pour éviter les écarts.

**Premier jalon proposé.** Un débutant installe les outils, termine les fondations, réalise le projet 0, passe les contrôles et retrouve son résultat après redémarrage. Tester aussi le saut d’un module et la reprise après un échec.

### 2. Préserver l’accès sur un PC modeste

| Point à vérifier | Risque constaté | Critère proposé |
| --- | --- | --- |
| [1.1 · Assistant de code](../01-ml/01-dev-assiste-ia/fiche.md) | Le modèle local représente déjà 4 à 6 Go selon la fiche. L’étape annonce un PC de 4 Go. | Fournir un exercice hors ligne avec des propositions de code à relire et tester. Mesurer séparément l’usage interactif. |
| [3.1 · Comparaison de modèles](../03-llm/01-comprendre-llm/fiche.md) | Les trois téléchargements représentent environ 3 à 6 Go selon les estimations. Awa dispose de 2 Go par semaine. | Exécuter un modèle local et fournir les sorties reproductibles des deux autres, avec paramètres et limites. |
| [3.7 · Fine-tuning](../03-llm/07-fine-tuning/fiche.md) | La fiche estime 4 à 8 Go et une à trois heures sur quatre cœurs. Ces chiffres restent à vérifier. | Tester une adaptation réduite sur 8 Go sans GPU. Publier la mémoire totale maximale, la durée, les téléchargements et la qualité avant et après. |
| [Projets 3 et 4](programme.md#étape-4--ingénierie-de-production-et-données) | La comparaison avec une API facultative et l’URL publique exigée peuvent bloquer la validation. | Accepter deux configurations locales, un service conteneurisé, un test de charge et un retour arrière démontré. Garder le déploiement public comme preuve supplémentaire. |

Au 15 décembre 2026, [Render](https://render.com/docs/free) suspend un service gratuit après 15 minutes d’inactivité. Les espaces CPU de base de [Hugging Face](https://huggingface.co/docs/hub/main/en/spaces-gpus) se mettent en veille après 48 heures. Une URL stable ne prouve donc pas la disponibilité immédiate du service. Mesurer aussi le premier appel après une mise en veille.

### 3. Transformer les sujets avancés en preuves de fiabilité

L’étape 3 prévoit 502 notions. Les [agents](../03-llm/06-agents/fiche.md), la [mesure de qualité](../03-llm/05-evaluation-llm/fiche.md), les langues africaines et la voix méritent leur place. Pour chaque module, indiquer ce que l’apprenant doit réaliser seul, comparer sur un petit cas ou savoir expliquer. Réserver les variantes de recherche coûteuses aux approfondissements.

| Projet | Épreuve proposée | Preuve attendue |
| --- | --- | --- |
| 3 · Assistant documentaire | Rejouer trois fois les scénarios critiques. Retirer le droit de lire un document entre deux échanges. | Taux de réussite au premier essai et aux trois essais. Aucun extrait interdit dans les réponses ou citations du jeu testé. |
| 4 · Production | Simuler une panne après une écriture, puis reprendre la tâche. Introduire une version qui dégrade les réponses. | Une seule écriture, traces sans données privées, déploiement bloqué ou retour arrière vérifié. |
| 5 · Audit | Vérifier les droits délégués à l’agent et la séparation des mémoires de deux utilisateurs fictifs. | Tests reproductibles avant et après correction, avec le risque résiduel documenté. |
| 6 · Produit | Comparer la solution avec une procédure simple sans IA sur les mêmes dossiers. | Temps, erreurs, coût par dossier réussi et décision argumentée de déployer ou de renoncer. |

Ces épreuves reprennent des idées des familles [9.1](../09-projets/01-assistants-documentaires/fiche.md), [9.2](../09-projets/02-agents-operationnels/fiche.md) et [9.9](../09-projets/09-plateformes-grande-echelle/fiche.md). Voir aussi les [évaluations répétées d’agents chez Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) et les [risques de délégation décrits par OWASP](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/).

**Appliquer la même exigence au correcteur IA.** Préparer des rendus de référence corrects, incomplets et trompeurs, avec une grille annotée. Comparer les verdicts répétés et publier les désaccords autour des seuils de 14/20 et 70 %. Demander une petite modification du code vérifiée par un test pendant l’oral. Prévoir une seconde épreuve reproductible si le verdict varie.

## Calendrier de révision

- **Avant publication du module 5.3.** Le [programme](programme.md#étape-5--sécurité-éthique-et-ia-responsable) présente le 23 juin 2026 comme date d’entrée en vigueur de la loi camerounaise. L’[article 73 de la loi n° 2024/017](https://prc.cm/files/2b/9f/21/1055fa3c2251b4c4248fd301f584daaf.pdf#page=22) accorde 18 mois à compter de la promulgation du 23 décembre 2024. Le 23 juin 2026 correspond à la fin de ce délai de mise en conformité.
- **Chaque trimestre.** Vérifier les offres cloud, les licences, les protocoles d’agents et les dépendances. Dans le [module 7.8](../07-collecte-automatisation/08-scraping-2026/fiche.md), séparer les principes durables des exemples datés. Pour le no code, conserver un scénario local avec des services simulés.
- **Avant octobre 2027.** Tester les exercices avec une version de Python prise en charge au-delà de la [fin de support prévue de Python 3.11](https://devguide.python.org/versions/). Actualiser les choix proposés aux utilisateurs de Windows 10 avant la [fin des mises à jour étendues grand public le 12 octobre 2027](https://www.microsoft.com/fr-fr/windows/extended-security-updates).
- **Avant décembre 2027.** Faire distinguer le champ d’application européen, le rôle de l’organisation et la catégorie du système. La [Commission européenne](https://digital-strategy.ec.europa.eu/en/policies/enforcement-ai-act) indique le 2 décembre 2027 pour les règles concernant les systèmes à haut risque de l’annexe III et le 2 août 2028 pour ceux intégrés aux produits réglementés de l’annexe I.

Les 43 fiches du parcours contiennent 169 occurrences de `TODO(vérifier)`, avec des répétitions. Les priorités de cet audit sont les mesures matérielles, les conditions d’hébergement, les modèles et leurs licences, le droit applicable et les coûts. Pour retrouver chaque mention avec son fichier et sa ligne depuis la racine du dépôt, utiliser `rg -n -F 'TODO(vérifier)' -g '0[0-6]-*/**/fiche.md' .`.

## Vérifications par module au 16 décembre 2026

Chaque numéro de ligne ouvre la mention dans sa fiche sur GitHub. Les deux premières mentions de 0.0 appartiennent au journal historique. Les répétitions sont conservées.

| Module | Lignes de la fiche |
| --- | --- |
| 0.0 · preparer son pc | [149](../00-fondations/00-preparer-son-pc/fiche.md#L149), [150](../00-fondations/00-preparer-son-pc/fiche.md#L150), [157](../00-fondations/00-preparer-son-pc/fiche.md#L157), [158](../00-fondations/00-preparer-son-pc/fiche.md#L158), [159](../00-fondations/00-preparer-son-pc/fiche.md#L159), [160](../00-fondations/00-preparer-son-pc/fiche.md#L160) |
| 0.1 · python | [328](../00-fondations/01-python/fiche.md#L328), [329](../00-fondations/01-python/fiche.md#L329) |
| 0.2 · outils | [217](../00-fondations/02-outils/fiche.md#L217), [218](../00-fondations/02-outils/fiche.md#L218), [219](../00-fondations/02-outils/fiche.md#L219), [220](../00-fondations/02-outils/fiche.md#L220) |
| 0.3 · qualite | [201](../00-fondations/03-qualite/fiche.md#L201), [202](../00-fondations/03-qualite/fiche.md#L202) |
| 0.4 · maths | [239](../00-fondations/04-maths/fiche.md#L239), [241](../00-fondations/04-maths/fiche.md#L241), [278](../00-fondations/04-maths/fiche.md#L278), [279](../00-fondations/04-maths/fiche.md#L279), [280](../00-fondations/04-maths/fiche.md#L280), [281](../00-fondations/04-maths/fiche.md#L281) |
| 0.5 · donnees api | [202](../00-fondations/05-donnees-api/fiche.md#L202), [203](../00-fondations/05-donnees-api/fiche.md#L203), [204](../00-fondations/05-donnees-api/fiche.md#L204) |
| 1.1 · dev assiste ia | [119](../01-ml/01-dev-assiste-ia/fiche.md#L119), [157](../01-ml/01-dev-assiste-ia/fiche.md#L157), [158](../01-ml/01-dev-assiste-ia/fiche.md#L158), [159](../01-ml/01-dev-assiste-ia/fiche.md#L159), [160](../01-ml/01-dev-assiste-ia/fiche.md#L160) |
| 1.2 · manipulation donnees | [213](../01-ml/02-manipulation-donnees/fiche.md#L213), [251](../01-ml/02-manipulation-donnees/fiche.md#L251), [252](../01-ml/02-manipulation-donnees/fiche.md#L252), [253](../01-ml/02-manipulation-donnees/fiche.md#L253), [254](../01-ml/02-manipulation-donnees/fiche.md#L254), [255](../01-ml/02-manipulation-donnees/fiche.md#L255) |
| 1.3 · donnees terrain | [128](../01-ml/03-donnees-terrain/fiche.md#L128), [131](../01-ml/03-donnees-terrain/fiche.md#L131), [169](../01-ml/03-donnees-terrain/fiche.md#L169), [170](../01-ml/03-donnees-terrain/fiche.md#L170), [171](../01-ml/03-donnees-terrain/fiche.md#L171), [172](../01-ml/03-donnees-terrain/fiche.md#L172) |
| 1.4 · fondements ml | [133](../01-ml/04-fondements-ml/fiche.md#L133), [171](../01-ml/04-fondements-ml/fiche.md#L171), [172](../01-ml/04-fondements-ml/fiche.md#L172) |
| 1.5 · algorithmes | [134](../01-ml/05-algorithmes/fiche.md#L134), [135](../01-ml/05-algorithmes/fiche.md#L135), [172](../01-ml/05-algorithmes/fiche.md#L172), [173](../01-ml/05-algorithmes/fiche.md#L173), [174](../01-ml/05-algorithmes/fiche.md#L174) |
| 1.6 · evaluation | [161](../01-ml/06-evaluation/fiche.md#L161), [198](../01-ml/06-evaluation/fiche.md#L198), [199](../01-ml/06-evaluation/fiche.md#L199), [200](../01-ml/06-evaluation/fiche.md#L200) |
| 1.7 · features pipelines | [130](../01-ml/07-features-pipelines/fiche.md#L130), [131](../01-ml/07-features-pipelines/fiche.md#L131), [132](../01-ml/07-features-pipelines/fiche.md#L132), [168](../01-ml/07-features-pipelines/fiche.md#L168), [169](../01-ml/07-features-pipelines/fiche.md#L169), [170](../01-ml/07-features-pipelines/fiche.md#L170) |
| 1.8 · communiquer | [112](../01-ml/08-communiquer/fiche.md#L112), [150](../01-ml/08-communiquer/fiche.md#L150), [151](../01-ml/08-communiquer/fiche.md#L151), [152](../01-ml/08-communiquer/fiche.md#L152) |
| 2.1 · reseaux de zero | [90](../02-deep-learning/01-reseaux-de-zero/fiche.md#L90), [107](../02-deep-learning/01-reseaux-de-zero/fiche.md#L107), [144](../02-deep-learning/01-reseaux-de-zero/fiche.md#L144), [145](../02-deep-learning/01-reseaux-de-zero/fiche.md#L145) |
| 2.2 · pytorch | [92](../02-deep-learning/02-pytorch/fiche.md#L92), [108](../02-deep-learning/02-pytorch/fiche.md#L108), [144](../02-deep-learning/02-pytorch/fiche.md#L144), [145](../02-deep-learning/02-pytorch/fiche.md#L145) |
| 2.3 · vision | [95](../02-deep-learning/03-vision/fiche.md#L95), [112](../02-deep-learning/03-vision/fiche.md#L112), [149](../02-deep-learning/03-vision/fiche.md#L149), [150](../02-deep-learning/03-vision/fiche.md#L150), [151](../02-deep-learning/03-vision/fiche.md#L151) |
| 2.4 · transformers | [119](../02-deep-learning/04-transformers/fiche.md#L119), [137](../02-deep-learning/04-transformers/fiche.md#L137), [138](../02-deep-learning/04-transformers/fiche.md#L138), [175](../02-deep-learning/04-transformers/fiche.md#L175), [176](../02-deep-learning/04-transformers/fiche.md#L176) |
| 2.5 · entrainer efficacement | [112](../02-deep-learning/05-entrainer-efficacement/fiche.md#L112), [113](../02-deep-learning/05-entrainer-efficacement/fiche.md#L113), [149](../02-deep-learning/05-entrainer-efficacement/fiche.md#L149), [150](../02-deep-learning/05-entrainer-efficacement/fiche.md#L150) |
| 3.1 · comprendre llm | [172](../03-llm/01-comprendre-llm/fiche.md#L172), [173](../03-llm/01-comprendre-llm/fiche.md#L173), [175](../03-llm/01-comprendre-llm/fiche.md#L175), [212](../03-llm/01-comprendre-llm/fiche.md#L212), [213](../03-llm/01-comprendre-llm/fiche.md#L213), [214](../03-llm/01-comprendre-llm/fiche.md#L214) |
| 3.2 · prompts sorties structurees | [177](../03-llm/02-prompts-sorties-structurees/fiche.md#L177), [216](../03-llm/02-prompts-sorties-structurees/fiche.md#L216), [217](../03-llm/02-prompts-sorties-structurees/fiche.md#L217) |
| 3.3 · embeddings | [115](../03-llm/03-embeddings/fiche.md#L115), [153](../03-llm/03-embeddings/fiche.md#L153), [154](../03-llm/03-embeddings/fiche.md#L154), [197](../03-llm/03-embeddings/fiche.md#L197), [198](../03-llm/03-embeddings/fiche.md#L198) |
| 3.4 · rag | [140](../03-llm/04-rag/fiche.md#L140), [182](../03-llm/04-rag/fiche.md#L182), [183](../03-llm/04-rag/fiche.md#L183), [226](../03-llm/04-rag/fiche.md#L226), [227](../03-llm/04-rag/fiche.md#L227), [228](../03-llm/04-rag/fiche.md#L228) |
| 3.5 · evaluation llm | [162](../03-llm/05-evaluation-llm/fiche.md#L162), [199](../03-llm/05-evaluation-llm/fiche.md#L199), [200](../03-llm/05-evaluation-llm/fiche.md#L200) |
| 3.6 · agents | [207](../03-llm/06-agents/fiche.md#L207), [208](../03-llm/06-agents/fiche.md#L208), [250](../03-llm/06-agents/fiche.md#L250), [251](../03-llm/06-agents/fiche.md#L251) |
| 3.7 · fine tuning | [170](../03-llm/07-fine-tuning/fiche.md#L170), [172](../03-llm/07-fine-tuning/fiche.md#L172), [214](../03-llm/07-fine-tuning/fiche.md#L214), [215](../03-llm/07-fine-tuning/fiche.md#L215) |
| 3.8 · ia locale | [111](../03-llm/08-ia-locale/fiche.md#L111), [149](../03-llm/08-ia-locale/fiche.md#L149), [150](../03-llm/08-ia-locale/fiche.md#L150), [190](../03-llm/08-ia-locale/fiche.md#L190), [191](../03-llm/08-ia-locale/fiche.md#L191), [192](../03-llm/08-ia-locale/fiche.md#L192) |
| 3.9 · langues africaines | [110](../03-llm/09-langues-africaines/fiche.md#L110), [149](../03-llm/09-langues-africaines/fiche.md#L149), [150](../03-llm/09-langues-africaines/fiche.md#L150), [190](../03-llm/09-langues-africaines/fiche.md#L190), [191](../03-llm/09-langues-africaines/fiche.md#L191), [192](../03-llm/09-langues-africaines/fiche.md#L192) |
| 3.10 · multimodal | [147](../03-llm/10-multimodal/fiche.md#L147), [148](../03-llm/10-multimodal/fiche.md#L148), [187](../03-llm/10-multimodal/fiche.md#L187), [188](../03-llm/10-multimodal/fiche.md#L188), [189](../03-llm/10-multimodal/fiche.md#L189) |
| 4.1 · travailler en entreprise | [164](../04-production/01-travailler-en-entreprise/fiche.md#L164), [165](../04-production/01-travailler-en-entreprise/fiche.md#L165) |
| 4.2 · api | [181](../04-production/02-api/fiche.md#L181), [182](../04-production/02-api/fiche.md#L182) |
| 4.3 · conteneurs | [126](../04-production/03-conteneurs/fiche.md#L126), [163](../04-production/03-conteneurs/fiche.md#L163), [164](../04-production/03-conteneurs/fiche.md#L164) |
| 4.4 · deploiement cloud | [129](../04-production/04-deploiement-cloud/fiche.md#L129), [163](../04-production/04-deploiement-cloud/fiche.md#L163), [164](../04-production/04-deploiement-cloud/fiche.md#L164), [165](../04-production/04-deploiement-cloud/fiche.md#L165) |
| 4.5 · pipelines donnees | [128](../04-production/05-pipelines-donnees/fiche.md#L128), [165](../04-production/05-pipelines-donnees/fiche.md#L165), [166](../04-production/05-pipelines-donnees/fiche.md#L166) |
| 4.6 · ci cd | [122](../04-production/06-ci-cd/fiche.md#L122), [158](../04-production/06-ci-cd/fiche.md#L158), [159](../04-production/06-ci-cd/fiche.md#L159) |
| 4.7 · observabilite | [127](../04-production/07-observabilite/fiche.md#L127), [165](../04-production/07-observabilite/fiche.md#L165), [166](../04-production/07-observabilite/fiche.md#L166) |
| 4.8 · performance couts | [131](../04-production/08-performance-couts/fiche.md#L131), [165](../04-production/08-performance-couts/fiche.md#L165), [166](../04-production/08-performance-couts/fiche.md#L166) |
| 4.9 · architecture | [172](../04-production/09-architecture/fiche.md#L172), [173](../04-production/09-architecture/fiche.md#L173) |
| 5.1 · securite llm | [173](../05-securite/01-securite-llm/fiche.md#L173) |
| 5.2 · biais equite | [163](../05-securite/02-biais-equite/fiche.md#L163), [164](../05-securite/02-biais-equite/fiche.md#L164) |
| 5.3 · droit gouvernance | [176](../05-securite/03-droit-gouvernance/fiche.md#L176), [177](../05-securite/03-droit-gouvernance/fiche.md#L177), [178](../05-securite/03-droit-gouvernance/fiche.md#L178), [179](../05-securite/03-droit-gouvernance/fiche.md#L179) |
| 6.1 · produit entrepreneuriat | [99](../06-capstone/02-produit-entrepreneuriat/fiche.md#L99), [170](../06-capstone/02-produit-entrepreneuriat/fiche.md#L170), [171](../06-capstone/02-produit-entrepreneuriat/fiche.md#L171) |
| 6.2 · carriere | [165](../06-capstone/03-carriere/fiche.md#L165), [166](../06-capstone/03-carriere/fiche.md#L166) |
