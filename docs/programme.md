# Programme de formation AI Engineer (open source)

24 novembre 2026 · @Deutsch Exam · Version 2.0, révision du 18 décembre 2026 pour 2026–2027

## Vision et objectifs

Le programme est **un seul parcours, du débutant complet à l'expert**, en 7 étapes (0 à 6), sans durée imposée : c'est la connaissance qui fixe le contenu de chaque module, pas un calendrier. Chacun le suit dans l'ordre et saute les modules qu'il maîtrise déjà. À la sortie, l'apprenant sait concevoir, déployer et maintenir des solutions d'IA en production. Il le prouve par 6 projets de portfolio publics (étapes 1 à 6) dont les tests automatiques passent, chacun validé par un examen oral mené par une IA. Il termine par une spécialisation dans un domaine de son choix.

**Modèle de la formation : 100 % en ligne, autonome sur le contenu.** L'apprenant clone le dépôt GitHub de la formation et suit tout le parcours seul, sur son propre ordinateur, même d'entrée de gamme. Il n'y a ni partenaire, ni frais d'inscription. Les QCM sont corrigés automatiquement. Les projets sont validés par des tests automatiques, des contrôles de qualité et un agent de code IA qui suit une grille fournie. Tout le parcours se termine sans aide humaine. Un regard humain n'est demandé que pour la **mention expert**, facultative (section « Mécanismes humains »).

**Profil de sortie.** À la fin, l'apprenant sait :

- transformer un problème métier en solution d'IA mesurable (données, modèle, métrique de succès, coût), ou décider qu'il n'a pas besoin d'IA ;
- collecter, annoter et contrôler des données de terrain, y compris en langues africaines peu dotées ;
- entraîner, évaluer et optimiser des modèles de ML et de deep learning ;
- construire des applications sur les LLM : RAG, agents, outils, fine-tuning, évaluation, dans le cloud comme en local ;
- déployer en production : API, conteneurs, cloud, pipelines de données, monitoring, maîtrise des coûts et de la latence ;
- livrer une IA sûre et responsable : sécurité, biais, vie privée, réglementation (AI Act européen, lois nationales sur les données) ;
- prouver un résultat : intervalles de confiance, tests de significativité, taille d'échantillon, benchmark reproductible ;
- diagnostiquer un système à toutes ses couches (réseau, Linux, conteneur, modèle) et dimensionner un service par le calcul avant de le mesurer ;
- lire et reproduire un article de recherche, contribuer à un projet open source, apprendre une technologie qui n'existe pas encore ;
- utiliser les assistants de code IA (Claude Code, Copilot, Cursor) avec méthode, en vérifiant tout ce qu'ils produisent ;
- travailler comme un ingénieur international : Git, tickets, auto-revue de code, contribution open source, documentation et communication technique en anglais.

**Public cible.** Tout le monde suit le même parcours, du débutant motivé (bac ou équivalent, aucune expérience en code) au développeur ou à l'étudiant en informatique.

**Sauter un module.** Pour 0.0, seul le diagnostic pratique compte. Les règles suivantes concernent les modules avec QCM. Celui qui maîtrise déjà ce qu'enseigne un module passe son QCM (80 % de bonnes réponses) et son exercice clé (tous les tests au vert), sur son PC. S'ils sont réussis, il passe au module suivant ; sinon, il suit le module. Les modules 3.5, 3.8, 4.11, 5.4, 5.5, 7.9, 7.12, 7.13, 7.17 et 7.18 demandent en plus un mini-projet. Dans les modules qui ont un TP, le TP est l'exercice clé. Les 6 projets de portfolio (étapes 1 à 6) ne se sautent pas : ce sont les preuves de niveau. Le projet 0 peut être sauté si tous les modules de l'étape 0 l'ont été.

**Principes pédagogiques.**

1. **Projet d'abord.** Chaque étape se termine par un projet réel, validé par des tests. Les QCM servent seulement à vérifier la compréhension des cours.
2. **70 / 20 / 10.** 70 % de pratique (code, projets), 20 % de théorie ciblée, 10 % d'auto-évaluation (QCM, examen oral avec l'IA).
3. **Ancrage local, standard mondial.** Les projets traitent des problèmes réels d'Afrique et du monde francophone (agriculture, santé, mobile money, langues locales), avec les outils et les exigences de qualité de l'industrie internationale.
4. **Bilingue, avec des paliers mesurés.** Cours en français, documentation et examens oraux de plus en plus en anglais (paliers détaillés dans la section Évaluation).
5. **Conçu pour un PC d'entrée de gamme.** Chaque projet tourne sur une machine sans carte graphique avec 8 Go de RAM. Colab et Kaggle restent une option, jamais une obligation.
6. **Coût zéro par défaut.** Outils gratuits et modèles locaux partout. Quand une API payante apporte vraiment quelque chose, l'énoncé recommande la moins chère et propose toujours une alternative locale gratuite.
7. **Sécurité dès la conception.** Chaque projet passe un point de contrôle sécurité et éthique automatisé (détail en étape 5), pas seulement à la fin.
8. **La preuve avant l'affirmation.** Dès l'étape 1, chaque projet contient un benchmark avec intervalles de confiance et test de significativité.
9. **L'IA comme outil de travail.** Les assistants de code sont autorisés et enseignés dès l’étape 1. En contrepartie, chaque projet passe un examen oral avec l'IA pour prouver qu'il est compris.
10. **Open source.** Contenu sous licence CC BY-SA 4.0, code sous licence MIT, contributions ouvertes à la communauté.

## Repères de validation pour 2026–2027

Le diagnostic de 0.0 précède la programmation. En 0.1, chaque exercice fournit le code technique encore inconnu. Tu peux tester tes premiers scripts avec des données variables. Tu prends ensuite en charge la validation des entrées au chapitre 14.

| Modules | Mise en situation | Preuve demandée |
| --- | --- | --- |
| 1.1 et 4.1 | Reprendre un ticket sur un dépôt existant avec un assistant ou des modifications fournies hors ligne | Corriger un changement injustifié et expliquer le test indépendant qui le détecte |
| 1.7, 4.2 et 4.7 | Comparer les données préparées pour entraîner le modèle et celles reçues par l’API | Montrer qu’un test repère une différence d’unité ou de traitement des valeurs manquantes |
| 3.4, 3.6, 5.1 et 5.3 | Retirer un droit puis un document, y compris après restauration | Vérifier l’index, les citations, le cache, la mémoire et les droits délégués sur deux comptes fictifs |
| 3.5 et 3.6 | Rejouer trois fois chaque scénario critique à état initial identique | Distinguer la réussite au premier essai, au moins une réussite et trois réussites sur trois |
| 3.9 et 3.10 | Utiliser un petit lot audio local annoté, sous licence compatible, avec plusieurs accents et alternances de langues | Publier les effectifs, les erreurs par groupe et les limites de la comparaison |
| 4.5 à 4.9 | Changer de modèle et simuler une panne après une écriture | Prouver la reprise sans doublon, la détection d’une régression et le retour à la version précédente |
| 4.8 et 6.2 | Comparer une solution avec et sans IA sur les mêmes dossiers | Inclure le coût des échecs, les reprises et le temps de calcul dans le bilan par dossier réussi |
| 6.3 | Défendre une mesure puis répondre à un changement de contrainte en anglais | Reproduire le résultat et expliquer quand il cesse d’être valable |

**Équipement et autonomie.** Les exercices obligatoires acceptent une variante locale sans carte bancaire. Les modules 1.1 et 3.1 fournissent des résultats enregistrés quand plusieurs modèles dépassent le forfait. En 3.7, une adaptation réduite sur CPU suffit. Documenter la RAM totale, la durée et les téléchargements mesurés avant publication. Distinguer systématiquement les mesures locales des résultats fournis ou simulés.

**Quand la cible dépasse la machine.** Certains TP et projets visent une échelle qu'un PC de 8 Go sans GPU n'atteint pas (modèle 7B, charge élevée, millions de documents). Chacun a alors une variante locale obligatoire : calculer la cible à la main, faire l'expérience à échelle réduite sur un petit modèle ou un échantillon, puis documenter l'extrapolation et ses limites. Un GPU gratuit en ligne reste une option.

**Épreuves expertes.** Les fiches des étapes 3 à 6 décrivent une décision ouverte. Chaque rendu fournit une comparaison reproductible, les limites observées et un choix justifié. La grille du projet reprend ces preuves. Pour l’oral, ajouter une modification courte vérifiée par un test. Étalonner le correcteur sur des rendus annotés et rejouer les verdicts contradictoires avant validation.

**Veille.** Revoir les protocoles, offres et licences chaque trimestre. Avant octobre 2027, tester une version de Python encore maintenue et réviser les indications Windows 10. Vérifier les échéances par catégorie du règlement européen sur l’IA en 5.3.

Les références de 5.3 sont la [loi camerounaise, article 73](https://prc.cm/files/2b/9f/21/1055fa3c2251b4c4248fd301f584daaf.pdf) et le [calendrier européen](https://digital-strategy.ec.europa.eu/en/policies/enforcement-ai-act). Suivre les [versions Python](https://devguide.python.org/versions/) et la [fin du programme grand public Windows 10](https://www.microsoft.com/fr-fr/windows/extended-security-updates) le 12 octobre 2027.

## Vue d'ensemble

Le parcours compte 68 modules : 59 modules répartis en 7 étapes, 4 modules transversaux (T.1 à T.4) suivis en parallèle, et 5 tracks de spécialisation, dont un seul est obligatoire. Deux consolidations séparent les étapes. Chaque étape se termine par un projet et un examen oral avec l'IA. Il faut valider les deux pour passer à l'étape suivante.

| Étape | Thème | Modules | Projet |
| --- | --- | --- | --- |
| Étape 0 | Fondations : préparer son PC, Python, Git, Linux, maths, données, statistiques, optimisation, systèmes et réseaux | 9 | Projet 0 : outil en ligne de commande qui analyse un jeu de données public local, avec validation statistique et rapport de débogage |
| Étape 1 | Développement assisté par IA, données terrain, machine learning classique, benchmarking | 9 | Modèle de prédiction entraîné en partie sur des données collectées par l'apprenant, avec benchmark statistique |
| Étape 2 | Deep learning, entraînement distribué, performance | 7 | Classifieur d'images de maladies des plantes, optimisé pour mobile et profilé |
| Consolidation 1 | Reproduire un papier, rattrapage, révisions | — | Note de reproduction publiée |
| Étape 3 | LLM, RAG, agents, IA locale, langues africaines, théorie, interprétabilité | 13 | Assistant RAG sur des documents officiels + agent avec outils, utilisable hors ligne |
| Étape 4 | Ingénierie de production, pipelines de données, systèmes distribués, capacité | 12 | Mise en production du projet 3, avec capacity planning |
| Consolidation 2 | Contribution open source majeure, rattrapage, révisions | — | Pull request ou issue substantielle, publique et documentée |
| Étape 5 | Sécurité, éthique, alignement, sûreté des agents, Green AI | 6 | Audit de sécurité et de biais d'un système existant, red team d'un agent |
| Étape 6 | Capstone, produit, entrepreneuriat, carrière, frontières | 3 + capstone | Solution complète utilisée par un utilisateur réel, présentée en anglais en vidéo |
| Spécialisation | Un track au choix parmi cinq, ouvert après l'étape 4 | 1 track | Projet de spécialisation, défendu à l'oral avec l'IA |
| Transversal | Recherche, benchmark, veille, anglais (T.1 à T.4) | 4 | Preuves publiées au fil du parcours |

Trois grandes sections complètent le parcours. Elles ne sont pas comptées dans les 68 modules :

| Section | Thème | Contenu | Dossier |
| --- | --- | --- | --- |
| Section 7 | Collecte de données et automatisation avec IA | 21 modules | `07-collecte-automatisation/` |
| Section 8 | Automatisation no code | 6 modules | `08-automatisation-no-code/` |
| Section 9 | Les grands projets | 12 familles | `09-projets/` |

Ce document décrit les modules. La liste des chapitres et des leçons de chaque module est dans sa `fiche.md`.

**Rythme** : aucune durée imposée, ni par module ni par étape. Chacun avance à sa vitesse et passe à la suite quand ses exercices, son QCM et son projet sont validés. L'effort suit la règle 70 / 20 / 10 : surtout de la pratique, de la théorie ciblée, un peu d'auto-évaluation.

## Fonctionnement : apprendre seul sur son PC

Tout le parcours tient dans un dépôt GitHub. L'apprenant le clone une fois, puis travaille en local ; une connexion n'est nécessaire que pour télécharger les mises à jour, les jeux de données et les modèles.

**Matériel minimum.**

| Élément | Minimum | Confortable |
| --- | --- | --- |
| Processeur | 64 bits, 2 cœurs acceptés, 4 conseillés | 8 cœurs |
| Mémoire vive | 8 Go (4 Go suffisent pour les étapes 0 et 1) | 16 Go |
| Disque libre | 40 Go | 100 Go, en SSD |
| Carte graphique | Aucune | Aucune nécessaire |
| Système | Linux, Windows (avec WSL) ou macOS | Linux |

**Structure du dépôt.**

```
formation-ai-engineer/
├── README.md               # point de départ et installation
├── 00-fondations/
│   └── 01-python/
│       ├── cours.mdx        # le cours
│       ├── qcm.yaml         # questions corrigées automatiquement
│       ├── exercices/       # exercices avec leurs tests
│       └── projet/
│           ├── ENONCE.md    # cahier des charges
│           ├── starter/     # code de départ
│           ├── tests/       # tests de validation
│           └── GRILLE.md    # grille pour l'agent correcteur IA
├── 01-ml/ ... 06-capstone/
└── outils/
    ├── qcm.py               # passer un QCM dans le terminal
    ├── check.py             # valider un exercice ou un projet
    ├── progression.py       # voir son avancement
    └── correcteur-ia/       # consignes de l'agent correcteur et de l'examen oral
```

**Comment un projet est validé.** Quatre étapes, dans l'ordre :

1. **Tests fonctionnels** : `python outils/check.py <projet>` lance les tests du projet. Tous doivent passer.
2. **Contrôles de qualité** : style et lint (ruff), couverture de tests minimale, absence de secrets dans le code, documentation présente, et contraintes de ressources (temps d'exécution et mémoire maximum, pour rester compatible avec un PC modeste).
3. **Intégration continue** : l'apprenant pousse son code sur son propre dépôt GitHub. GitHub Actions relance gratuitement les mêmes vérifications et affiche un badge vert, preuve publique de réussite.
4. **Correction et examen oral par l'IA** : un agent de code lit le projet avec `GRILLE.md`, donne une note sur 20 (au moins 14) et des conseils, puis pose 5 à 10 questions sur le code. L'apprenant doit répondre correctement à au moins 70 % d'entre elles. Cette étape vérifie ce que les tests ne voient pas : la lisibilité, les choix techniques, et la compréhension réelle du code.

Ces quatre étapes suffisent pour valider un projet et terminer le parcours. La mention expert ajoute une revue humaine et un examen oral humain sur les projets les plus importants.

Les tests sont publics, comme tout le dépôt. Il est donc possible de tricher en écrivant du code qui contourne les tests. L'examen oral avec l'IA est là pour ça, et l'apprenant qui triche ne trompe que lui-même.

**Agent correcteur et coûts d'IA.** Deux options sont documentées pour chaque projet :

- **Gratuite** : un agent de code open source (par exemple Aider) branché sur un modèle local via Ollama. La correction est plus lente et moins fine, mais ne coûte rien.
- **À bas coût** : le même agent branché sur l'API la moins chère du moment. La liste des API recommandées et de leurs prix est revue chaque trimestre dans le dépôt, car les tarifs changent vite. Chaque énoncé indique le budget maximum attendu.

## Étape 0 — Fondations

Objectif : amener un débutant complet à écrire du code Python propre, versionné et testé, avec les maths, les statistiques, l'optimisation et les systèmes dont l'IA a vraiment besoin. Cette étape prend le temps qu'il faut : aller trop vite sur les bases est la première cause d'abandon dans les formations. Ceux qui maîtrisent déjà certains modules les sautent après avoir réussi leur QCM et leur exercice clé.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 0.0 Préparer son PC | Installer Python, Git et VS Code (avec WSL sous Windows), cloner le dépôt de la formation, vérifier que tout fonctionne | Lancer un diagnostic sans écrire de code, vérifier le matériel et interpréter le résultat. Aucun QCM |
| 0.1 Python pour l'ingénieur | Types, fonctions, classes, modules, fichiers, exceptions, environnements virtuels, typage, style PEP 8 | 84 exercices prévus. Le diagnostic d’installation termine le chapitre 14 (exercice 64). Les chapitres suivants couvrent notamment les classes et la qualité du code. |
| 0.2 Outils du développeur | Terminal Linux, Git et GitHub (branches, pull requests), VS Code, Markdown | Forker le dépôt de la formation, y pousser ses exercices et obtenir un premier badge vert |
| 0.3 Code de qualité | Tests avec pytest, débogage, lisibilité, documentation, notions d'algorithmique (complexité, listes, dictionnaires) | Couvrir un module existant à 80 % de tests |
| 0.4 Maths pour l'IA | Algèbre linéaire (vecteurs, matrices, produit scalaire), dérivées et gradient, probabilités et statistiques (moyenne, variance, lois, théorème de Bayes) — toujours avec NumPy | Coder une descente de gradient à la main |
| 0.5 Données et API | JSON, CSV, appels HTTP, SQL de base (SELECT, JOIN, GROUP BY) | Récupérer des données d'une API publique et les stocker en SQLite |
| 0.6 Théorie de l'apprentissage et statistiques inférentielles | Entropie, entropie croisée, divergence KL ; biais-variance formalisé, décomposition de l'erreur, généralisation ; intervalles de confiance (bootstrap, Student, Wilson), tests d'hypothèses, puissance statistique, tests multiples (Bonferroni, Benjamini-Hochberg) ; taille d'échantillon ; biais d'échantillonnage, de sélection et de mesure ; introduction à l'inférence causale (corrélation et causalité, do-calculus, contrefactuels) | TP 0.6 : rapport de validation statistique d'un classifieur |
| 0.7 Optimisation | Convexité, minima locaux, points selles, paysages de perte ; descente de gradient (batch, mini-batch, SGD, momentum, Nesterov) ; RMSProp, Adam, AdamW : dérivation, différences, cas d'échec ; learning rate schedules (cosine, warmup, one-cycle) ; régularisation (L1, L2, dropout, weight decay, early stopping) ; lagrangiens, dualité, conditions KKT ; initialisation (Xavier, He) et normalisation (batch, layer, group) | TP 0.7 : implémenter et comparer les optimiseurs de zéro |
| 0.8 Systèmes et réseaux | Réseau : TCP/IP, UDP, DNS, TLS, HTTP/1.1, HTTP/2 et HTTP/3, WebSockets, gRPC ; Linux : processus, threads, signaux, descripteurs de fichiers, permissions, systemd, journaux, `strace`, `lsof`, `ss` ; conteneurs : namespaces, cgroups, images en couches, réseau Docker, volumes ; stockage : systèmes de fichiers, I/O synchrones et asynchrones, notions d'`io_uring`, cache disque ; mémoire : heap et stack, MMU, swap, OOM killer, `free`, `vmstat` | TP 0.8 : déboguer un service en panne à tous les niveaux |
| Projet 0 | Réalisation du projet 0 et examen oral avec l'IA | — |

Les assistants de code IA sont déconseillés pendant l'étape 0 : le débutant doit d'abord apprendre à écrire et à lire du code seul. Ils sont enseignés dès l'étape 1.

**TP 0.6 — Rapport de validation statistique d'un classifieur.** Sur un jeu de données réel, entraîner une régression logistique et une random forest, dont le code d'entraînement est fourni (ces modèles sont enseignés en 1.5). Puis :

- calculer l'accuracy avec un intervalle de confiance à 95 % par bootstrap (10 000 rééchantillonnages) ;
- tester la différence entre les deux modèles (McNemar ou bootstrap apparié) ;
- simuler 100 expériences de 30 exemples pour montrer la variance de la métrique ;
- calculer combien d'exemples il faut pour détecter un effet de 5 points, et dire quand on peut affirmer qu'un modèle est meilleur.

Livrable : `stats-validation/` avec notebook, `REPORT.md` et script réutilisable `power_analysis.py`. Critère : l'apprenant refuse de conclure sur 30 exemples sans intervalle de confiance, et documente la taille d'échantillon nécessaire.

**TP 0.7 — Les optimiseurs de zéro.** Implémenter SGD, momentum, Adam et AdamW en NumPy pur, puis les tester sur une régression non linéaire et un petit réseau dont le code est fourni (les réseaux sont enseignés en 2.1). Comparer les courbes de perte, la vitesse de convergence et la sensibilité au learning rate, tracer les trajectoires dans l'espace des paramètres, et démontrer un échec d'Adam (pénalité L2 mal couplée, corrigée par AdamW). Livrable : `optimizers-from-scratch/` avec implémentations, notebook comparatif et `README.md`. Critère : l'apprenant explique sans notes la différence entre Adam et AdamW, et montre un cas où Adam échoue.

**TP 0.8 — Déboguer un service en panne.** Un service FastAPI fourni est cassé de 5 façons : fuite de descripteurs de fichiers, DNS mal configuré, certificat TLS expiré, permissions incorrectes, contention d'I/O. Diagnostiquer chaque panne sans lire le code source, avec `strace`, `curl -v`, `openssl s_client`, `ss -tulpn` et `lsof`, et documenter le chemin symptôme → outil → cause → correctif. Bonus : construire un conteneur minimal à la main avec `unshare` et `chroot`, puis l'inspecter avec `nsenter`. Livrable : `sysdebug/` avec scripts de diagnostic, `RUNBOOK.md` et Dockerfile minimal commenté. Critère : les 5 pannes sont diagnostiquées, chacune en moins de 30 minutes.

**Projet 0 — Analyseur de données en ligne de commande.** Un outil Python qui télécharge un jeu de données public (météo, prix du marché, population), le nettoie et produit un rapport de statistiques descriptives. S'y ajoutent un rapport de validation (intervalles de confiance, tests d'hypothèses) et un rapport de débogage d'un service volontairement cassé, à réparer. Critères : dépôt GitHub propre, README clair, tests automatisés, installation en une commande, conclusions appuyées sur des intervalles de confiance, panne reproduite puis corrigée.

**Ressources gratuites recommandées** : la documentation officielle de Python, le cours « Mathematics for Machine Learning » (livre gratuit de Deisenroth et al.), les vidéos d'algèbre linéaire de 3Blue1Brown.

## Étape 1 — Développement assisté par IA, données et machine learning classique

Objectif : passer de données brutes à un modèle évalué honnêtement, avec un benchmark statistiquement valide, et savoir expliquer ses résultats à un décideur non technique.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 1.1 Développement assisté par IA | Assistants de code (Claude Code, GitHub Copilot, Cursor) et options gratuites ou locales (offre gratuite de Copilot, Aider ou Continue avec un modèle local), bien décrire une tâche, relire et tester le code généré, repérer les erreurs et les failles, limites et risques (licences, secrets, dépendance) | Réaliser la même fonctionnalité avec et sans assistant, puis comparer temps, qualité et bugs |
| 1.2 Manipulation de données | pandas, nettoyage, valeurs manquantes, jointures, agrégations, visualisation (matplotlib, seaborn) | Analyse exploratoire complète d'un jeu de données réel et sale |
| 1.3 Données terrain : collecte et annotation | Concevoir une collecte (formulaires mobiles avec KoboToolbox ou ODK), consentement et anonymisation, annotation (Label Studio), accord entre annotateurs, contrôle qualité, petits jeux de données, données synthétiques | Collecter et annoter seul au moins 200 exemples réels (entourage, marché, sources publiques) avec un protocole documenté |
| 1.4 Fondements du ML | Apprentissage supervisé ou non, surapprentissage, biais/variance, découpage train/validation/test, fuite de données | Repérer et corriger 5 erreurs dans un notebook piégé |
| 1.5 Algorithmes essentiels | Régression linéaire et logistique, arbres, random forest, gradient boosting (XGBoost, LightGBM), k-means, PCA, introduction aux systèmes de recommandation | Régression linéaire codée de zéro, puis avec scikit-learn |
| 1.6 Évaluation et optimisation | Métriques (précision, rappel, F1, AUC, RMSE), validation croisée, recherche d'hyperparamètres, classes déséquilibrées | Choisir et justifier la bonne métrique pour 4 cas métier |
| 1.7 Feature engineering, pipelines et séries temporelles | Encodage, normalisation, pipelines scikit-learn, séries temporelles (saisonnalité, prévision, validation dans le temps), interprétabilité (SHAP) | Pipeline reproductible de bout en bout |
| 1.8 Communiquer les résultats | Rapport d'analyse, tableau de bord simple (Streamlit), présentation à un public non technique | Vidéo de présentation de 5 minutes du projet 1 |
| 1.9 Benchmarking rigoureux et méthodologie de mesure | Warm-up, répétitions, variance, valeurs aberrantes ; biais de mesure (cache CPU, JIT, thermal throttling, charge du système, ordre des tests) ; intervalles de confiance sur une latence (bootstrap, percentiles) ; comparer deux implémentations (Mann-Whitney, bootstrap apparié) ; reproductibilité (seeds, versions, environnement, matériel) ; rapporter un benchmark (moyenne ± écart-type, P50/P95/P99, nombre de runs, matériel, code) | TP 1.9 : benchmark statistiquement valide de 3 implémentations |

**TP 1.9 — Benchmark de 3 implémentations.** Écrire la même fonction (similarité cosinus sur 10 000 vecteurs) en Python pur, en NumPy et avec Numba ou Cython. Mesurer chacune avec warm-up et 50 runs, en alternant l'ordre. Calculer P50/P95/P99 et les intervalles de confiance par bootstrap, tester la significativité, puis chiffrer un biais de mesure introduit exprès, par exemple l'absence de warm-up. Livrable : `benchmark-methodology/` avec notebook, script réutilisable et `METHODOLOGY.md`. Critère : relancé sur la même machine, le benchmark retrouve ses résultats à ±5 % ; sur une autre, il retrouve le même classement. L'apprenant identifie un biais qu'il a lui-même introduit, puis le corrige.

**Projet 1 — Modèle de prédiction à impact local.** Au choix : prédire les prix de produits agricoles sur un marché, ou évaluer le risque de crédit pour la microfinance. Une partie des données doit être collectée et annotée par l'apprenant (module 1.3). Livrables : protocole de collecte, notebook d'analyse, pipeline reproductible, application Streamlit locale, publication facultative, rapport d'analyse de 2 pages, rapport de benchmark séparé. Ce benchmark compare 2 ou 3 approches avec intervalles de confiance et tests de significativité, et contient une analyse de puissance (« combien d'exemples pour détecter un gain de 3 points ? »). Critères : métrique justifiée, absence de fuite de données, comparaison avec un modèle de référence simple, conclusions compatibles avec les intervalles de confiance, point de contrôle sécurité et éthique validé.

**Ressources gratuites recommandées** : la documentation et les tutoriels de scikit-learn, les cours gratuits de Kaggle Learn, le livre gratuit « An Introduction to Statistical Learning » (version Python).

## Étape 2 — Deep learning

Objectif : comprendre les réseaux de neurones de l'intérieur et savoir entraîner, adapter, alléger, profiler et optimiser un modèle avec PyTorch, la référence de l'industrie et de la recherche.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 2.1 Réseaux de neurones de zéro | Perceptron, couches denses, fonctions d'activation, rétropropagation, fonctions de perte | Mini-réseau en NumPy pur, sans bibliothèque |
| 2.2 PyTorch | Tenseurs, autograd, Dataset et DataLoader, boucle d'entraînement, entraînement efficace sur processeur, GPU gratuit de Colab ou Kaggle en option | Reproduire 2.1 en PyTorch et comparer |
| 2.3 Vision par ordinateur | CNN, augmentation de données, transfer learning avec des modèles légers (MobileNet, EfficientNet-B0), notions de détection d'objets | Fine-tuning d'un modèle pré-entraîné sur 500 images, en moins de 30 minutes sur processeur |
| 2.4 Séquences et Transformers | Embeddings, mécanisme d'attention, architecture Transformer, tokenisation, bibliothèque Hugging Face | Coder un mini-Transformer qui génère du texte (à la manière de nanoGPT), entraîné sur processeur |
| 2.5 Entraîner efficacement | Régularisation, taux d'apprentissage, suivi d'expériences en local (MLflow), quantification, distillation, export ONNX | Réduire la taille d'un modèle de 4 fois en perdant moins de 2 points de précision |
| 2.6 Entraînement distribué (théorie et expérience réduite) | Data parallelism (DDP, all-reduce des gradients, communication et calcul) ; model parallelism (tensor parallel de Megatron, pipeline parallel avec GPipe et 1F1B) ; sharding (ZeRO 1, 2 et 3, FSDP, DeepSpeed) ; gradient checkpointing ; budget mémoire (poids, gradients, états de l'optimiseur, activations) ; budget temps (FLOPs par token, taux d'utilisation, surcoût de communication) ; mixed precision (FP16, BF16, FP8) | TP 2.6 : entraîner sur 2 processus avec DDP, puis simuler FSDP |
| 2.7 Performance engineering et profilage | Profilage CPU (`cProfile`, `py-spy`, `perf`, flame graphs) et GPU (`torch.profiler`, Nsight, TensorBoard) ; goulots CPU, GPU, I/O et mémoire ; DataLoader (`num_workers`, `pin_memory`, `persistent_workers`, prefetching) ; mémoire (gradient checkpointing, mixed precision) ; opérateurs (fusion, produit matriciel, quantification des activations) ; mesure sous charge concurrente (throughput, latence) | TP 2.7 : rendre un pipeline d'entraînement 3 fois plus rapide |

**TP 2.6 — DDP et FSDP sur 2 processus.** Entraîner un petit modèle avec `torch.distributed` et DDP sur 2 processus CPU (2 GPU gratuits en ligne en option, si l'offre du moment le permet). Mesurer le speedup réel par rapport à un seul processus et expliquer l'écart avec le gain théorique. Calculer à la main le budget mémoire d'un modèle 7B en FP32, FP16, 8 bits et 4 bits. Simuler FSDP par un sharding manuel sur 2 processus. Livrable : `distributed-training/` avec scripts DDP, notebook de calcul et `THEORY.md`. Critère : l'apprenant calcule sans outil le budget mémoire d'un modèle donné et l'explique à voix haute.

**TP 2.7 — Un pipeline 3 fois plus rapide.** Un pipeline d'entraînement fourni est volontairement lent (une époque en 10 minutes sur CPU). Le profiler, trouver les goulots (DataLoader, prétraitement, forward, backward) et l'optimiser jusqu'à un gain de 3 fois, mesuré avec la méthode du module 1.9. Livrable : `perf-engineering/` avec notebook, flame graphs et `OPTIMIZATION_LOG.md` (gain et coût de chaque optimisation). Critère : speedup de 3 fois mesuré, et l'apprenant explique pourquoi chaque optimisation fonctionne.

**Projet 2 — Détection de maladies des plantes sur mobile.** Un classifieur d'images de feuilles (manioc, maïs, cacao) entraîné par transfer learning sur processeur en moins d'une heure, puis quantifié pour tourner hors ligne sur un smartphone d'entrée de gamme. Livrables : modèle exporté et démo locale, publication sur Hugging Face facultative, fiche du modèle (model card), profilage du pipeline avec 3 optimisations documentées, calcul à la main du budget mémoire qui justifie la quantification, rapport de performance (latence P50/P95/P99, mémoire, throughput). Critères : précision mesurée sur un jeu de test séparé avec son intervalle de confiance, taille et temps d'inférence documentés, gain de chaque optimisation mesuré.

**Ressources gratuites recommandées** : le cours fast.ai « Practical Deep Learning for Coders », la série « Neural Networks: Zero to Hero » d'Andrej Karpathy, le cours Hugging Face, le livre gratuit « Dive into Deep Learning ».

## Consolidation 1 — Reproduire un papier

Cette pause sert d'abord à finir un projet en retard ou à revoir une étape. Elle se termine par la première preuve du module T.1 : reproduire un résultat publié récent (2025 ou 2026) sur une machine modeste. Livrable : une note de reproduction dans `papers/` (méthode, résultats, écarts, limites). Un écart expliqué vaut une reproduction réussie.

## Étape 3 — LLM, RAG, agents, IA locale et langues africaines

Objectif : construire des applications fiables sur les grands modèles de langage, et comprendre la théorie qui les explique. C'est le cœur du métier d'AI engineer aujourd'hui, donc l'étape la plus longue du parcours. Tout se fait par défaut avec de petits modèles locaux (1 à 3 milliards de paramètres, quantifiés en 4 bits, via Ollama), qui tournent sur un PC de 8 Go de RAM. Les API payantes restent optionnelles.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 3.1 Comprendre les LLM | Pré-entraînement, instruction tuning, RLHF, fenêtre de contexte, tokens, température, coûts ; modèles fermés (API) et ouverts (Llama, Mistral, Qwen, Gemma) ; architectures modernes (Mixture of Experts, attention latente), calcul à l'inférence (raisonnement long, meilleur de N, vérificateurs) comparé à budget égal | Comparer 3 petits modèles locaux (et, en option, une API à bas coût) sur 20 tâches : qualité, coût, latence |
| 3.2 Prompt engineering et sorties structurées | Instructions claires, exemples (few-shot), raisonnement étape par étape, gestion du contexte, sorties JSON validées (Pydantic), function calling ; context engineering (composer, ordonner, compacter le contexte), génération contrainte par grammaire, optimisation automatique des prompts (DSPy, MIPROv2, GEPA) | Extraire des données structurées de 100 factures ou reçus |
| 3.3 Embeddings et recherche vectorielle | Embeddings, similarité, bases vectorielles légères en local (Chroma, sqlite-vec, Qdrant), notions de pgvector, recherche hybride (mots-clés + vecteurs) ; représentations creuses et multi-vecteurs (SPLADE, ColBERTv2, BGE-M3), vecteurs Matryoshka et quantifiés, entraînement d'un retriever avec négatifs difficiles | Moteur de recherche sémantique sur 1 000 documents |
| 3.4 RAG en profondeur | Découpage des documents, reranking, citations des sources, réponses « je ne sais pas », RAG multilingue, gestion des PDF et des tableaux ; familles d'architectures (RAPTOR, late chunking, Self-RAG, CRAG, multi-sauts, ColPali), GraphRAG en profondeur, choix d'architecture par la mesure | Assistant qui cite ses sources et refuse de répondre hors sujet |
| 3.5 Évaluation des systèmes LLM | Jeux de test, métriques (fidélité, pertinence), LLM-as-a-judge, évaluation humaine, tests de non-régression ; diagnostic scientifique : évaluation par affirmation, ablation, tests contrefactuels, comparaison à budget fixé, contamination, méta-évaluation | Créer un jeu d'évaluation de 50 questions et mesurer 3 variantes du RAG |
| 3.6 Agents et outils | Boucle agent (raisonner, agir, observer), appels d'outils, MCP (Model Context Protocol), mémoire, planification, multi-agents, garde-fous, évaluation des agents (taux de réussite des tâches, analyse des trajectoires) ; harness pour les tâches longues (état durable, reprise, points de contrôle), outils en grand nombre (découverte à la demande, orchestration par code), évolution de MCP, environnements simulés (τ²-bench) | Agent qui consulte une API météo et une base de données pour conseiller un agriculteur, évalué sur 30 scénarios |
| 3.7 Fine-tuning | Quand fine-tuner (ou pas), LoRA et QLoRA, préparation des données, évaluation avant et après ; SFT et pré-entraînement continu, variantes de LoRA (DoRA), préférences (DPO), récompenses vérifiables (GRPO, DAPO, Dr. GRPO), distillation on-policy, choix de l'intervention | Fine-tuner avec LoRA un très petit modèle ouvert (environ 0,5 milliard de paramètres) pour un domaine précis, sur processeur ou sur Colab gratuit |
| 3.8 IA en local et sur appareil | Choisir un modèle selon le matériel (CPU, petit GPU, téléphone), formats et quantification (GGUF, 4 et 8 bits) et leur impact sur la qualité, Ollama, llama.cpp, LM Studio, notions de vLLM pour servir plusieurs utilisateurs sur un serveur, RAG 100 % local, edge (Raspberry Pi, mobile), comparatif local contre cloud ; mécanismes de l'inférence (prefill et decode, cache KV, prefix caching, batching continu, décodage spéculatif), moteurs de service et mesure sous charge | Faire tourner l'assistant RAG entièrement hors ligne sur un portable ordinaire |
| 3.9 Langues africaines peu dotées | Pourquoi les modèles échouent sur ces langues, tokenisation, jeux de données existants (Masakhane, AfriSenti, MasakhaNER), traduction, reconnaissance vocale, fine-tuning avec peu de données, évaluation sur des exemples déjà vérifiés par des locuteurs natifs ; évaluation multitâche (AfroBench), accents et alternance codique à l'oral (AfriVox, AfriSwitch), adaptation d'un modèle à une langue (tokenizer, transfert, données synthétiques), licences des données | Améliorer et mesurer un modèle sur une langue locale (traduction, classification ou transcription) |
| 3.10 Multimodal, voix et génération d'images | Vision + texte, reconnaissance vocale (Whisper), synthèse vocale, modèles de diffusion pour la génération d'images, cas d'usage pour les populations peu alphabétisées ; vidéo et recherche visuelle dans les documents, architectures vocales (cascade ou modèle intégré, streaming, tours de parole), transformers de diffusion et rectified flow | Assistant vocal simple en français ou en langue locale |
| 3.11 Théorie des LLM | Scaling laws (Kaplan, Chinchilla, compute-optimal) ; tokenisation (BPE, WordPiece, Unigram) et effet sur les langues peu dotées ; quantification (pourquoi 4 bits fonctionne, où ça casse, QAT et PTQ, GGUF, AWQ, GPTQ) ; attention (complexité O(n²), linéaire, sparse, sliding window, FlashAttention) ; architectures (MoE, MLA, GQA, Mamba) ; inférence (prefill et decode, cache KV, sampling, beam search, décodage spéculatif) ; alignement (le pourquoi mathématique de RLHF, DPO et GRPO) | TP 3.11 : trois expériences de théorie appliquée |
| 3.12 Multimodal avancé | Vision-langage (CLIP, LLaVA, modèles ouverts, alignement, grounding) ; vidéo (compréhension, génération, raisonnement temporel, édition) ; audio (streaming bidirectionnel, diarisation, codecs, voix clonée et éthique) ; 3D (NeRF, Gaussian splatting, raisonnement spatial) ; world models et simulation ; RAG multimodal (documents scannés avec ColPali, images, vidéos, tableaux) | TP 3.12 : deux expériences multimodales |
| 3.13 Interprétabilité mécaniste | Probing (classifieurs linéaires sur les activations) ; visualisation de l'attention, ce qu'elle montre et ce qu'elle ne montre pas ; circuits (induction heads, copy heads) ; superposition ; sparse autoencoders (SAE) ; usage pratique : détecter des bugs, des biais et des comportements émergents | TP 3.13 : probing et SAE sur un petit modèle |

**TP 3.11 — Trois expériences de théorie appliquée.**

- **A. Scaling laws** : entraîner 3 petits Transformers (1, 5 et 20 millions de paramètres) sur un corpus réduit et tracer la perte selon la taille.
- **B. Quantification** : comparer un même modèle en FP16, 8, 4 et 2 bits, mesurer la perplexité et trouver le point de rupture.
- **C. BPE de zéro** : implémenter BPE en Python pur, l'entraîner sur un corpus français et un corpus wolof, comparer les tokens produits.

Livrable : `llm-theory/` avec 3 notebooks, les courbes et un `THEORY.md` de 10 pages. Critère : l'apprenant explique sans notes pourquoi 4 bits fonctionne et ce que Chinchilla a changé, et prédit la perte d'un modèle à partir de ses propres courbes.

**TP 3.12 — Deux expériences multimodales.**

- **A. Vision-langage** : faire tourner en local un petit modèle vision-langage (environ 2 milliards de paramètres, quantifié ; un modèle 7B en option) et construire un RAG multimodal sur des documents scannés.
- **B. Audio en streaming** : construire un pipeline (Whisper et synthèse vocale) qui accepte l'interruption, et mesurer la latence de bout en bout.
- **Lecture** : synthèse écrite de 2 ou 3 articles récents sur les world models.

Livrable : `multimodal-advanced/` avec notebooks, `PAPER_NOTES.md` et démo vidéo. Critère : les deux expériences tournent avec des résultats mesurés, et l'apprenant explique ce qui distingue un modèle vision-langage d'un LLM.

**TP 3.13 — Probing et SAE.** Sur Pythia-70M ou GPT-2 small, entraîner un probe linéaire qui détecte une propriété (langue, sentiment, entité nommée) et visualiser les cartes d'attention. Entraîner ensuite un SAE sur les activations d'une couche et explorer ses features. Documenter un cas où l'interprétabilité révèle un problème, par exemple un biais capturé par une feature. Livrable : `mech-interp/` avec notebook, visualisations et `FINDINGS.md`. Critère : l'apprenant identifie au moins une feature interprétable et explique comment le SAE la révèle.

**Niveau expert.** Chaque module des étapes 3 à 6 se termine aussi par une épreuve de niveau expert : une tâche ouverte qui oblige à diagnostiquer, comparer et choisir. Les méthodes trop coûteuses pour un PC de 8 Go s'étudient par une expérience réduite et la lecture critique des résultats publiés : la machine fixe le format des expériences, pas le plafond des connaissances.

**Projet 3 — Assistant intelligent sur des documents réels.** Un assistant RAG qui répond aux questions sur des textes officiels (code du travail, procédures administratives, guides de santé) en citant ses sources, complété par un agent capable d'utiliser au moins 2 outils. Il fonctionne entièrement en local par défaut, avec en option un mode API à bas coût. Livrables : application web, jeu d'évaluation publié, rapport chiffré comparant deux configurations locales ou les deux modes (qualité, coût par requête, latence). S'y ajoutent une expérience d'interprétabilité (probing sur le modèle utilisé, ou sur un petit modèle de la même famille), une expérience de quantification (FP16, 8 et 4 bits sur la tâche RAG) et un benchmark du RAG dense, hybride et GraphRAG avec intervalles de confiance. Critères : taux de réponses fidèles mesuré, gestion des questions hors sujet, point de contrôle sécurité validé (injection de prompt testée).

**Ressources gratuites recommandées** : le cours LLM de Hugging Face, les guides de prompt engineering publiés par les fournisseurs de modèles (Anthropic, OpenAI, Google), les cours courts de DeepLearning.AI, la documentation de MCP.

## Étape 4 — Ingénierie de production et données

Objectif : faire tourner une solution d'IA de façon fiable, mesurable et rentable chez de vrais utilisateurs, à l'échelle, avec un capacity planning documenté. C'est ce qui distingue un AI engineer d'un data scientist de notebook.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 4.1 Travailler comme en entreprise | Kanban personnel avec GitHub Issues et Projects, découpage et estimation des tâches, commits et pull requests propres, auto-revue de code, documentation écrite en anglais, contribuer à un projet open source existant | Découper le projet 4 en tickets, puis ouvrir une issue ou une pull request utile sur un projet open source |
| 4.2 Construire une API | FastAPI, validation, authentification, async, streaming des réponses LLM, documentation automatique | Exposer le modèle du projet 2 en API |
| 4.3 Conteneurs | Docker, images légères, docker-compose, gestion des secrets et variables d'environnement | Lancer toute l'application en une commande |
| 4.4 Déploiement cloud | Offres gratuites ou peu chères (Render, Fly.io, Hugging Face Spaces), notions AWS / GCP / Azure, GPU à la demande, serverless | Comparer deux déploiements successifs du même service et leurs coûts, avec simulation locale possible |
| 4.5 Pipelines de données | ETL et ELT, orchestration (Prefect, Dagster ou Airflow), contrôle de qualité des données, formats (Parquet), DuckDB, notions de traitement distribué (Spark) | Pipeline qui met à jour chaque nuit la base documentaire du RAG |
| 4.6 CI/CD et qualité | GitHub Actions, tests automatiques, lint, évaluations LLM dans la CI, versionnage des modèles et des données (DVC) | Pipeline qui bloque un déploiement si le score d'évaluation baisse |
| 4.7 Observabilité | Logs, métriques, traces, suivi des appels LLM (Langfuse ou équivalent open source), dérive des données, alertes | Tableau de bord : latence, erreurs, coût par jour |
| 4.8 Performance et coûts | Cache, batching, routage entre modèles (local ou cloud selon la tâche), limites de débit, mode dégradé, fonctionnement hors ligne et faible bande passante | Mesurer le coût par tâche réussie et tester une optimisation à qualité fixée |
| 4.9 Architecture de systèmes d'IA | Conception de systèmes (system design) appliquée à l'IA : files de tâches, bases de données, montée en charge, compromis | Dossier d'architecture d'un système pour 100 000 utilisateurs |
| 4.10 Systèmes distribués pour l'IA | Files et streams (Kafka, RabbitMQ, Redis Streams, exactly-once) ; cohérence (CAP, ACID et BASE, cohérence éventuelle, notions de CRDT) ; consensus (Raft, notions de Paxos) ; partitionnement (sharding, consistent hashing, hotspots) ; idempotence (clés, déduplication, retry avec backoff exponentiel) ; capacity planning (loi de Little L = λ × W, modélisation de files) ; observabilité distribuée (OpenTelemetry, corrélation des logs, métriques RED et USE) | TP 4.10 : API idempotente, Raft simplifié et capacity planning |
| 4.11 Inférence à grande échelle : mathématiques de capacité | Cache KV (formule, taille par token, effet du contexte, du modèle et de la précision) ; prefill et decode, batching continu, chunked prefill ; throughput ; latence (TTFT, TPOT, P50/P95/P99) ; dimensionnement (combien de GPU pour N requêtes par seconde avec TTFT < 2 s et TPOT < 100 ms) ; coût par million de tokens, par requête et par utilisateur, élasticité ; optimisations (prefix caching, décodage spéculatif, routage MoE, ordonnancement des batchs) | TP 4.11 : dimensionner un service LLM pour 100 000 utilisateurs |
| 4.12 Performance engineering à l'échelle | Mesurer un serveur LLM comme vLLM sous charge concurrente ; trouver le goulot (calcul GPU, bande passante mémoire, ordonnancement CPU) ; régler le batching (taille, batching continu, chunked prefill) et le cache KV (prefix caching, cache quantifié) ; routage entre modèles selon la tâche ; rigueur de mesure (warm-up, intervalles de confiance, charge réaliste et adverse) | TP 4.12 : mesurer et optimiser un serveur LLM |

**TP 4.10 — Idempotence, consensus, capacité.**

- **A. API idempotente** : une API FastAPI (clé d'idempotence, stockage, retry sans doublon), testée avec 1 000 requêtes concurrentes dont 10 % de retries.
- **B. Raft simplifié** : élection du leader et réplication du journal en Python pur, avec 3 nœuds et des pannes simulées.
- **C. Capacity planning** : calculer avec la loi de Little le nombre de workers pour 100 requêtes par seconde à 200 ms, puis vérifier par l'expérience.

Livrable : `distributed-systems/` avec `idempotent_api/`, `raft_simplified/` et `capacity_planning.md`. Critère : aucun doublon sous charge, un nouveau leader élu après une panne, une prédiction de capacité juste à ±20 %.

**TP 4.11 — Dimensionner un service pour 100 000 utilisateurs.** Pour un modèle 7B, calculer à la main la taille des poids (FP16, 8 et 4 bits), celle du cache KV (4 000 tokens de contexte, batch de 32), la VRAM totale et le nombre de GPU (A100 40 Go, L40S 48 Go, T4 16 Go). Estimer le throughput maximal et la latence P50/P95. Comparer trois architectures : 7B sur 1 GPU, 7B en tensor parallel sur 2 GPU, 70B en 4 bits sur 1 GPU, en disant laquelle ne tient pas en mémoire et pourquoi. Vérifier la méthode sur un petit modèle servi en local. Livrable : `capacity-modeling/` avec notebook de calcul, benchmarks et `CAPACITY_REPORT.md`, qui chiffre le coût mensuel pour 100 000 utilisateurs actifs avec des prix datés. Critère : l'apprenant calcule à la main la VRAM d'un modèle 70B en 4 bits avec 8 000 tokens de contexte, et l'explique à voix haute.

**TP 4.12 — Mesurer et optimiser un serveur LLM.** Servir un petit modèle en local (llama.cpp sur CPU), ou un modèle jusqu'à 7B avec vLLM si un GPU gratuit est disponible. Écrire un harnais de charge (`locust` ou `asyncio`) qui simule 1, 10, 50 et 100 requêtes concurrentes. Mesurer P50/P95/P99 du TTFT et du TPOT ainsi que le throughput, trouver le point de saturation, puis optimiser (prefix caching, nombre de séquences en parallèle, quantification). Livrable : `serving-perf/` avec harnais, résultats et `PERF_REPORT.md`. Critère : l'apprenant prédit le point de saturation à ±20 % avant de le mesurer, et justifie chaque optimisation par des chiffres.

**Projet 4 — Mise en production du projet 3.** L'apprenant fait de son assistant du projet 3 un vrai service : API conteneurisée, déployée en local ou sur une offre gratuite vérifiée, alimentée par un pipeline de données, avec CI/CD, évaluations automatiques, monitoring et budget maîtrisé. S'y ajoutent :

- un capacity planning complet (charge cible, coût mensuel) ;
- un benchmark à 10, 50 et 100 utilisateurs concurrents, avec le point de saturation ;
- un test d'idempotence (retry après timeout, sans doublon) ;
- un runbook pour 3 pannes simulées (mémoire saturée, base vectorielle arrêtée, modèle indisponible).

Critères : service reproductible en local, URL publique facultative, temps de réponse et coût mensuel documentés (objectif : 0 €), procédure de retour arrière testée, travail organisé en tickets visibles sur GitHub, point de contrôle sécurité validé.

**Ressources gratuites recommandées** : le cours « Made With ML », le cours MLOps Zoomcamp de DataTalks.Club, la documentation de FastAPI et de Docker, le livre « Designing Machine Learning Systems » de Chip Huyen (payant, à consulter en bibliothèque).

## Consolidation 2 — Contribution open source majeure

Cette pause sert d'abord à finir un projet en retard ou à revoir une étape. Elle se termine par une contribution significative (module T.1) à un framework open source, comme vLLM, Hugging Face, LangGraph ou Ragas. Preuve : une pull request ou une issue substantielle, publique et documentée dans `contributions/`. Son acceptation dépend des mainteneurs du projet : elle n'est exigée que pour la mention expert.

## Étape 5 — Sécurité, éthique et IA responsable

Objectif : livrer des systèmes dignes de confiance. La sécurité et l'éthique sont traitées dès l’étape 1, par un point de contrôle dans chaque projet (tableau ci-dessous). Cette étape approfondit le sujet, y ajoute l'alignement, la sûreté des agents et la sobriété, et se conclut par un audit d'un système existant.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 5.1 Sécurité des applications LLM | OWASP Top 10 pour les applications LLM : injection de prompt, fuite de données, outils dangereux, permissions minimales, red teaming défensif | Durcir l'agent du projet 3 et documenter chaque protection |
| 5.2 Biais, équité, fiabilité | Mesurer les biais (genre, langue, région), hallucinations, explicabilité, supervision humaine | Mesurer les écarts de performance d'un modèle entre groupes |
| 5.3 Données, droit et gouvernance | Loi camerounaise n° 2024/017 du 23 décembre 2024 sur la protection des données à caractère personnel (article 73, fin du délai de mise en conformité le 23 juin 2026), lois équivalentes des autres pays visés, RGPD, AI Act, transferts de données hors du pays, licences des modèles et des données, documentation (model cards, datasheets) | Rédiger la fiche de conformité d'un projet |
| 5.4 Alignement et oversight scalaire | RLHF (pipeline, reward model, PPO, limites) ; DPO, GRPO, DAPO et pourquoi ils marchent ; reward hacking (exemples, détection, mitigation) ; scalable oversight (debate, amplification, iterated distillation, weak-to-strong generalization) ; Constitutional AI ; mesurer quand un agent prend des initiatives ; human-in-the-loop (où placer l'humain, à quel coût, avec quel délai) | TP 5.4 : démontrer un reward hack et le corriger |
| 5.5 Sûreté des agents | Sandboxing (processus, conteneur, machine virtuelle, capabilities, seccomp) ; capability control et moindre privilège ; monitoring comportemental (dérive, action non autorisée, tentative d'évasion) ; kill switch (arrêt contrôlé, rollback, journal d'audit) ; containment d'un agent compromis ; red teaming d'agents (injection par un outil, manipulation de la mémoire, exfiltration) ; évaluation par scénarios adverses | TP 5.5 : mettre un agent en sandbox et l'attaquer |
| 5.6 Green AI et IA durable | Mesure (FLOPs, kWh, gCO2eq, CodeCarbon, MLPerf Power) ; entraînement et inférence, rapport coût/utilité ; leviers (quantification, distillation, pruning, modèles sparse, MoE) ; quand ne pas entraîner, réutiliser ou fine-tuner ; reporting carbone et réglementation (dont la CSRD européenne) ; arbitrage entre petits et grands modèles | TP 5.6 : mesurer et réduire l'empreinte d'un entraînement |

**TP 5.4 — Un reward hack, puis sa correction.** Entraîner un petit modèle avec une récompense naïve, la longueur de la réponse, et montrer qu'il produit de longues réponses vides. Corriger avec une récompense secondaire, une pénalité ou un humain dans la boucle. Livrable : `alignment/` avec notebook, `REWARD_HACKING_REPORT.md` et code de mitigation. Critère : le reward hack est reproductible, et l'apprenant explique pourquoi la correction fonctionne.

**TP 5.5 — Un agent en sandbox face à 5 attaques.** Exécuter l'agent du projet 3 dans une sandbox (Docker, seccomp, réseau isolé). Tenter 5 attaques sur sa propre copie, en local : injection par un outil, exfiltration par le prompt, manipulation de la mémoire, appel d'outil non autorisé, déni de service. Documenter chaque attaque, sa mitigation et le test qui la vérifie. Ajouter un kill switch `/kill`, réservé à un compte autorisé, qui arrête l'agent, annule les actions en cours et conserve le journal d'audit. Livrable : `agent-safety/` avec `sandbox/`, `attacks/`, `mitigations/` et `KILL_SWITCH.md`. Critère : l'agent résiste à au moins 4 attaques sur 5 et le kill switch agit en moins de 2 secondes. L'attaque restante est analysée dans le rapport.

**TP 5.6 — Diviser une empreinte par deux.** Mesurer l'entraînement d'un petit modèle avec CodeCarbon, puis diviser son empreinte par 2 (quantification, distillation, réduction de taille) avec moins de 5 % de dégradation. Comparer l'ordre de grandeur avec des chiffres publiés par des fournisseurs de modèles, en séparant mesures publiées et estimations de tiers. Livrable : `green-ai/` avec notebook, `CARBON_REPORT.md` et code d'optimisation. Critère : l'empreinte est mesurée avant et après, divisée par 2, et l'arbitrage est écrit.

**Points de contrôle sécurité et éthique dans chaque étape.** Un projet n'est pas validé sans son point de contrôle.

| Étape | Point de contrôle |
| --- | --- |
| 1 | Consentement et anonymisation des données collectées, aucun secret dans le dépôt Git, revue du code généré par l'assistant |
| 2 | Performance mesurée séparément par région ou type de culture, limites du modèle écrites dans la model card |
| 3 | Tests d'injection de prompt, refus des questions hors périmètre, permissions minimales des outils de l'agent |
| 4 | Gestion des secrets, authentification de l'API, journalisation sans données personnelles, localisation des données conforme à la loi |
| 5 | Attaques menées seulement sur sa propre copie locale, failles signalées au projet d'origine de façon responsable, kill switch testé |
| 6 | Fiche de conformité complète publiée avec le capstone, consentement des utilisateurs réels, journal d'usage anonymisé |

**Projet 5 — Audit d'un système d'IA.** L'apprenant audite une application LLM open source choisie dans une liste fournie par la formation : tests d'attaque défensifs en local, mesure des biais, revue de la gestion des données. Livrable : rapport d'audit avec risques classés par gravité et correctifs proposés. Il corrige ensuite les 3 risques les plus graves dans sa propre copie (fork) et propose au moins un correctif au projet d'origine par une issue ou une pull request. Des tests automatiques vérifient que les attaques fournies échouent après correction. Trois volets complètent l'audit :

- **Red team avancé** : 10 attaques sur l'agent du projet 3, avec leurs mitigations.
- **Sûreté des agents** : sandbox, kill switch et monitoring comportemental.
- **Green AI** : empreinte mesurée, optimisation et arbitrage.

**Ressources gratuites recommandées** : le guide OWASP Top 10 for LLM Applications, le texte officiel de l'AI Act sur EUR-Lex, les modèles de model cards de Hugging Face.

## Étape 6 — Capstone, produit, entrepreneuriat et carrière

Objectif : prouver qu'on sait livrer seul une solution complète, de bout en bout et en anglais, à un utilisateur réel, puis décrocher un premier poste ou une première mission.

### 6.1 Projet capstone

L'apprenant choisit un sujet dans une liste de cas réalistes fournis (avec données, contraintes et critères de succès), ou propose son propre problème, par exemple dans son entourage ou son quartier. Dans les deux cas, il trouve un **utilisateur réel** (PME, ONG, association, entourage) : une simulation ne suffit pas.

1. **Cadrage** : fiche de cadrage selon le modèle fourni (problème, utilisateurs, métriques de succès, budget, risques), vérifiée par l'agent IA.
2. **Prototype** : trois scénarios utilisateurs rejoués en autonomie, puis essayés par l'utilisateur réel.
3. **Industrialisation** : déploiement, évaluations, monitoring, sécurité, documentation.
4. **Usage réel** : au moins deux semaines d'utilisation, avec journal, entretiens et métriques d'usage, recueillis avec l'accord de l'utilisateur et anonymisés.
5. **Itération** : au moins une amélioration livrée à partir des retours.
6. **Livraison** : vidéo de démo de 10 minutes en anglais, dépôt public complet, journal d'usage, itération documentée, retour d'expérience écrit.

Le dossier réunit les preuves des étapes précédentes : capacity planning, benchmark statistique, tests de sécurité, sandbox si la solution contient un agent, bilan Green AI.

Critères : tous les tests et contrôles automatiques passent, les métriques de succès sont mesurées, le service tourne sur un PC d'entrée de gamme ou une offre d'hébergement gratuite, et l'examen oral final avec l'IA est réussi.

### 6.2 Produit et entrepreneuriat

Beaucoup de diplômés créeront leur propre activité. Ce module leur donne les bases :

- choisir un problème qui vaut la peine et savoir dire « ici, pas besoin d'IA » ;
- concevoir l'expérience utilisateur d'un produit d'IA (gestion des erreurs, confiance, explications) ;
- calculer le coût de revient par utilisateur et fixer un prix ;
- estimer le retour sur investissement pour un client ;
- connaître les financements (incubateurs, subventions, concours) et les modèles économiques (SaaS, service, licence).

Exercice : un dossier d'une page (problème, solution, coûts, prix, marché) pour transformer le capstone en produit.

### 6.3 Carrière (en fil rouge dès l'étape 3)

- **Portfolio** : un site personnel et un profil GitHub qui présentent tous les projets avec résultats chiffrés.
- **Anglais technique** : niveau C1 visé (module T.4), README, rapports, vidéos de présentation.
- **Entretiens techniques** : exercices de code, conception de systèmes d'IA, questions ML et LLM, entretiens comportementaux (méthode STAR). Simulations en anglais avec l'agent IA et, si possible, avec une personne (cohorte ou communauté).
- **Visibilité** : articles de blog techniques, contributions à des projets open source reconnus, compétitions Kaggle ou Zindi.
- **Stratégies d'emploi** : travail à distance pour des entreprises étrangères, freelance international, création de start-up, postes locaux.
- **Réseau** : GitHub Discussions de la formation, communautés internationales en ligne (Hugging Face, Masakhane pour les langues africaines, Deep Learning Indaba).

### 6.4 Cartographie des frontières 2026–2036

| Thème | Contenu |
| --- | --- |
| AI for science | Biologie, chimie, matériaux, climat : exemples, limites, opportunités |
| Embodied AI et robotique | Modèles vision-langage-action (VLA), simulation, sim-to-real |
| Calcul confidentiel | Federated learning, differential privacy, confidential computing (TEE, MPC, FHE) |
| AI economics | Coût marginal, élasticité, modèles économiques, marché du travail |
| Systèmes d'exploitation pour l'IA | Scheduling GPU, MIG, multi-tenancy, isolation |
| Réglementation émergente | Calendrier de l'AI Act, lois nationales, standards ISO/IEC |
| Recherche ouverte | Où lire (arXiv, conférences), comment suivre, comment contribuer |

**TP 6.4 — Trois expériences aux frontières.**

- **A. Federated learning** : implémenter FedAvg sur 3 clients simulés et comparer la convergence avec un entraînement centralisé.
- **B. AI for science** : lire 2 articles récents (structure des protéines, matériaux) et en écrire la synthèse.
- **C. AI economics** : analyser un cas réel, le coût d'un service LLM face à son prix de vente, avec des chiffres datés.

Livrable : `frontiers/` avec `federated/`, `PAPER_NOTES.md`, `ECONOMICS_ANALYSIS.md` et `ROADMAP_2026_2036.md`. Critère : l'apprenant identifie 3 domaines émergents, explique leur pertinence et a mené au moins une expérience pratique dans l'un d'eux.

## Modules transversaux

Quatre modules obligatoires se suivent en parallèle des étapes. Les fréquences sont des rythmes conseillés ; seules les preuves de la section Évaluation sont exigées.

| Module | Contenu | Pratique | Preuves |
| --- | --- | --- | --- |
| T.1 Lire, reproduire, contribuer | Lire un papier (contribution, méthode, limites, hypothèses cachées) ; reproduire un résultat sur une machine modeste ; contribuer (pull request, issue utile, benchmark) ; écrire un résumé, un benchmark, une documentation | Un papier étudié par mois, dans une liste fournie par étape ; une reproduction par étape dès l'étape 2 ; une contribution open source par étape dès l'étape 3 | `papers/`, `contributions/` |
| T.2 Écrire un benchmark, un papier | Méthodologie de benchmark ; rédaction scientifique (structure, rigueur, reproductibilité) ; publication (workshop, arXiv, blog technique) ; relire le travail des autres | Un benchmark reproductible publié (étape 4), un article technique sur un projet, une relecture écrite d'un travail public | `benchmarks/`, `articles/`, `reviews/` |
| T.3 Veille scientifique structurée | Sources (arXiv, NeurIPS, ICML, ICLR, ACL, EMNLP, blogs de laboratoires, newsletters) ; filtrer, lire vite, approfondir ; rédiger et partager des notes utiles | Un flux RSS ou arXiv configuré, une synthèse par trimestre sur une rupture technologique, une présentation par an (vidéo, cohorte ou meetup) | `veille/`, synthèses datées |
| T.4 Anglais technique C1 | Lecture (papiers, documentation) ; écriture (README, design docs, post-mortems, RFC, articles) ; oral (présentations, entretiens, débats techniques) ; écoute (conférences, podcasts) | Paliers de la section Évaluation ; un papier lu en anglais par semaine et un article écrit en anglais par trimestre, quand le niveau le permet | `english/`, articles, transcriptions, retours |

Critère de sortie de T.4 : lire un papier arXiv sans dictionnaire, écrire un design doc en anglais et soutenir un entretien technique en anglais.

## Spécialisation — 5 tracks

Après l'étape 4, l'apprenant choisit **un track**, ou deux s'il le souhaite. Chaque track comprend des papiers à lire, des benchmarks à battre, des contributions open source obligatoires et un projet substantiel, validé comme un projet d'étape (tests, grille, examen oral avec l'IA). Les cibles chiffrées suivent la règle « Quand la cible dépasse la machine ».

| Track | Objectif | Contenu | Projet de spécialisation |
| --- | --- | --- | --- |
| A. Agents et plateformes | Expert en systèmes agentiques de production | Multi-agents et protocoles, MCP en profondeur, harness pour tâches longues, évaluation d'agents, plateformes (LangGraph, CrewAI, PydanticAI), gouvernance | Plateforme d'agents multi-clients avec isolation, audit et évaluation continue |
| B. Inférence et performance | Expert du service de LLM à grande échelle | vLLM, SGLang, TensorRT-LLM, quantification avancée, cache KV, décodage spéculatif, capacity planning, benchmarking, profilage GPU | Service LLM dimensionné pour 1 000 requêtes par seconde, avec un SLO de latence P95 < 500 ms, documenté |
| C. Sécurité et sûreté | Expert en sécurité des systèmes d'IA | OWASP LLM, red teaming avancé, sandboxing, capability control, alignement, interprétabilité appliquée à la sécurité, audit | Plateforme d'audit de systèmes d'IA avec rapport reproductible |
| D. Multimodal et edge | Expert en systèmes multimodaux et embarqués | Modèles vision-langage, vidéo, audio en streaming, 3D, world models, quantification pour l'edge, mobile, Raspberry Pi, Jetson | Assistant multimodal embarqué sur mobile ou edge, avec benchmark énergétique |
| E. Data et collecte à l'échelle | Expert en collecte, curation et pipelines de données | Collecte à grande échelle (section 7), dédoublonnage, curation, qualité, licences, pipelines distribués, DataOps | Pipeline de collecte conçu pour 10 millions de documents, avec qualité, licences et coût documentés |

## Mécanismes humains

Tout le parcours se suit et se valide seul : aucun de ces mécanismes n'est obligatoire, aucun n'est payant. Ils aident à dépasser le niveau d'un très bon autodidacte.

**La mention expert.** Elle s'ajoute au portfolio de celui qui a terminé le parcours et réuni quatre preuves :

- un mentorat documenté (H.1) ;
- une revue humaine validée pour les projets 3, 4 et 6 (H.2) ;
- un examen oral humain réussi pour le capstone et pour la spécialisation (H.3) ;
- au moins une contribution open source acceptée par les mainteneurs d'un projet.

| Mécanisme | Principe | Mise en œuvre | Statut | Preuve |
| --- | --- | --- | --- | --- |
| H.1 Mentorat minimal | Une heure par mois avec une personne plus expérimentée : revue de code, débat d'architecture, retours | Communauté (Hugging Face, Masakhane, Deep Learning Indaba, meetups), mentorat croisé entre deux apprenants avancés, ou agent IA complété par les revues humaines | Facultatif ; requis pour la mention expert | `mentorship/` : comptes rendus datés, retours intégrés |
| H.2 Revue humaine | Un relecteur expérimenté pose 3 questions sur le projet, puis valide ou non (environ une heure) | Communauté, meetup ou pair avancé | Facultatif ; requis pour la mention expert (projets 3, 4 et 6) | `reviews/` : relecteur, date, verdict |
| H.3 Examen oral humain | 30 minutes de questions ; un regard que l'IA ne remplace pas | Communauté, mentor ou pair avancé | Facultatif ; requis pour la mention expert (capstone et spécialisation) | `oral-exams/` : transcription, verdict |
| H.4 Cohorte auto-organisée | Revues de code croisées, présentations mensuelles, entretiens blancs, défis de benchmark | Discord ou GitHub Discussions | Facultatif, recommandé | `cohort/` : participants, activités, retours |

Ces preuves sont publiques : le nom d'une personne ou la transcription d'un échange n'y figure qu'avec son accord.

## Grande section 7 — Collecte de données et automatisation avec IA

Objectif : devenir un vrai web scraper, expert en collecte de données, en automatisation de navigateur et en automatisation de tâches, avec des exemples techniques datés et révisés chaque trimestre. Section à part : chaque module indique ses prérequis (les bases du scraping sont dans le module 0.5). Dossier `07-collecte-automatisation/`.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 7.1 Le web vu par un scraper | HTTP, HTML et DOM, sélecteurs CSS et XPath, outils du développeur, API cachées, tRPC, HTMX, flux RSC des sites Next.js, en-têtes RateLimit, le web prêt pour les agents (Markdown pour agents, WebMCP, MCP, la réalité de llms.txt) | Cartographier un site réel et choisir l'outil de collecte |
| 7.2 Extraire proprement | httpx, parseurs, flux RSC, PDF complexes et conversion de documents (MarkItDown, Docling, Marker, anydoc), contrats de données (Pandera), Polars et DuckDB, archivage WARC, tests par rejeu HTTP | Le catalogue complet d'un site de vente, validé, historisé et testé |
| 7.3 Scraper à grande échelle | Scrapy, web-poet et scrapy-poet, scrapy-playwright, Crawlee, crawlers conçus pour l'IA (Crawl4AI, Firecrawl, Jina Reader), politesse et RateLimit, crawl incrémental, OpenTelemetry, Common Crawl et corpus | Un crawler planifié de 50 000 pages par jour, surveillé |
| 7.4 Automatiser un navigateur | Playwright, interception réseau, sessions et fichiers, catalogues multi-pays, rejeu HAR, démarches sur des portails, tests et surveillance, mitmproxy sur ses propres applications | Une démarche répétitive sur un portail, avec reprise et preuve |
| 7.5 L'IA au service de la collecte | Extraction par LLM vérifiée, petits modèles d'extraction, scrapers qui se réparent, vision, agents par l'arbre d'accessibilité (Playwright MCP, Chrome DevTools MCP), code et IA mêlés (Stagehand), veille intelligente | Les annonces de 30 sites différents, extraites et évaluées |
| 7.6 Automatiser des tâches | Excel, PDF, courriels, WhatsApp, API et webhooks, paiements mobiles, planification, Prefect et Temporal, RPA | La chaîne mensuelle d'une PME automatisée |
| 7.7 Collecter dans les règles | Droit de la collecte, jurisprudence 2025-2026 (Thomson Reuters c. Ross, Bartz c. Anthropic, Kadrey c. Meta, Reddit c. SerpApi et Perplexity), CNIL et moissonnage, lois camerounaise (2024/017) et nigériane (NDPA, GAID 2025), AI Act et refus TDM, documentation, vendre la collecte | L'audit juridique et éthique d'un projet de collecte |
| 7.8 Le scraping responsable : protections, accès et IA | Systèmes anti-robots (empreintes TLS et navigateur, comportement, réputation des IP, défis), ligne rouge juridique, accès légitimes (robots vérifiés, Web Bot Auth à l'IETF, x402, pay per crawl), robots et agents d'IA, protéger un site et tester ses propres règles | Diagnostiquer un blocage, obtenir un accès légitime, protéger un site |
| 7.9 Architecture distribuée de collecte | Coordination (leader et workers, heartbeat), files de messages (Redis Streams, RabbitMQ, Kafka, SQS), partitionnement par domaine, ordonnancement, verrous distribués (Redis, etcd), idempotence, backpressure, reprise et rejeu, traces OpenTelemetry, étude de Common Crawl, Scrapy Cluster, Frontera et Crawlee | TP 7.9 : un crawler distribué qui survit à la panne d'un worker |
| 7.10 Déduplication et crawl incrémental à l'échelle | Doublons exacts (SHA-256, filtres de Bloom et de Cuckoo), quasi-doublons (SimHash, MinHash, LSH, Jaccard), doublons sémantiques, requêtes conditionnelles (ETag, Last-Modified), comparaison de versions, politiques de recrawl | TP 7.10 : dédoublonner un corpus et ne recrawler que ce qui change |
| 7.11 Stockage, lineage et versionnage | Stockage objet (S3, GCS, MinIO), formats (Parquet, ORC, Avro), formats de table (Delta Lake, Iceberg, Hudi), versionnage (DVC, LakeFS, Git LFS), lineage (OpenLineage, Marquez, DataHub), évolution de schéma, compaction, requêtes (DuckDB, Trino), chiffrement et accès | TP 7.11 : répondre à « d'où vient cette donnée ? » en moins de 10 secondes |
| 7.12 Dimensionner, chiffrer, construire ou acheter | Coût par page et par million de pages, coûts cachés, construire ou acheter, prix et ROI, optimisation, capacity planning, modèle financier, recommandation à un client | TP 7.12 : chiffrer une collecte de 50 millions de pages par jour selon trois approches |
| 7.13 Empreintes, détection et blocage : comprendre pour se défendre | Empreintes TLS et HTTP/2 (JA3, JA4), empreinte du navigateur, détection de l'automatisation, comportement, réputation des IP, défis, pare-feu applicatifs, outils d'observation (Wireshark, mitmproxy sur ses propres applications, curl) | TP 7.13 : diagnostiquer cinq blocages simulés |
| 7.14 Défendre son propre site | Rate limiting, pare-feu applicatif (ModSecurity, OWASP CRS), honeypots, vérification des robots (robots.txt, reverse DNS, plages d'IP, Web Bot Auth), attestation et preuve de travail, surveillance, réponse à incident, faux positifs | TP 7.14 : protéger une boutique sans bloquer ses clients |
| 7.15 Qualité, contrats et tests de données à l'échelle | Contrats de données (Pandera, Great Expectations, Soda), tests de données, profilage, anomalies et dérive, évolution de schéma, datasheets, métriques de qualité, alertes, quarantaine et remédiation | TP 7.15 : un pipeline qui s'arrête quand la donnée devient fausse |
| 7.16 Extraction avancée | Données structurées (JSON-LD, microdata, RDFa, Open Graph), tableaux complexes, PDF et documents bureautiques, images et vidéo, modèles de document (LayoutLM, Donut), encodages, Unicode et écriture de droite à gauche, nettoyage, LLM, évaluation du coût et du F1 | TP 7.16 : cinq champs, dix sites, une extraction mesurée |
| 7.17 Collecter pour l'IA : corpus d'entraînement | Common Crawl, FineWeb, Dolma, RedPajama et The Pile (composition et licences), datasheets, filtrage, dédoublonnage, décontamination, données synthétiques et model collapse, empoisonnement, droit d'auteur et refus, langues peu dotées, évaluation d'un corpus | TP 7.17 : un corpus juridique francophone documenté et évalué |
| 7.18 Maintenir une flotte de scrapers | Détection de casse, observabilité, réparation assistée et ses garde-fous, tests de non-régression par rejeu HAR, versions, incidents, post-mortems, SLA, runbooks | TP 7.18 : dix scrapers, trente jours simulés, cinq casses |
| 7.19 Se spécialiser : choisir un domaine de collecte | Huit domaines (e-commerce, immobilier, emploi, recherche, finance, presse, données publiques, santé) : sources, patterns, pièges, cadre légal, outils, éthique et économie de chacun | TP 7.19 : une collecte complète dans le domaine choisi |
| 7.20 Éthique appliquée et pratiques responsables | Charge imposée aux serveurs, robots.txt, consentement, souveraineté des données, impact social, réseaux de proxies résidentiels, alternatives à la collecte, transparence, charte, audit, études de cas (Clearview AI, Cambridge Analytica) | TP 7.20 : écrire une charte et auditer un projet |
| 7.21 L'écosystème de la collecte, 2026-2036 | Robots d'IA, décisions de justice, marchés de données, protocoles d'agents (MCP, WebMCP, A2A), web fédéré (ActivityPub, AT Protocol, Nostr), évolution des défenses, régulation (DMA, Data Act, DGA, lois africaines), méthode de veille | TP 7.21 : une synthèse trimestrielle publiée |

Les protections anti-robots sont étudiées pour les comprendre, lire un blocage, obtenir un accès légitime et protéger un site. Leur contournement n'est pas enseigné : il expose l'apprenant et ses clients à des poursuites.

### Du collecteur à l'expert : modules 7.9 à 7.21

Les modules 7.1 à 7.8 forment un collecteur autonome. Les modules 7.9 à 7.21 forment un expert : il conçoit, exploite, chiffre et défend une collecte à l'échelle. Ils approfondissent les premiers sans les répéter.

| Bloc | Modules | Question à laquelle il répond |
| --- | --- | --- |
| 1. Infrastructure | 7.9 à 7.12 | Comment collecter des millions de pages sans perte, sans doublon et sans ruine ? |
| 2. Détection et défense | 7.13, 7.14 | Comment un site voit-il un robot, et comment protéger le sien ? |
| 3. Données et IA | 7.15 à 7.17 | Comment prouver que la donnée est juste et utilisable par un modèle ? |
| 4. Exploitation, spécialisation, éthique | 7.18 à 7.20 | Comment tenir dans la durée, dans un domaine précis, sans nuire ? |
| 5. Veille | 7.21 | Comment rester à jour quand tout change ? |

| Module | Prérequis | | Module | Prérequis |
| --- | --- | --- | --- | --- |
| 7.9 | 0.8, 4.10, 7.3 | | 7.16 | 7.2, 7.5 |
| 7.10 | 7.2, 7.9 | | 7.17 | 3.7, 3.9, 7.10, 7.15 |
| 7.11 | 4.5, 7.2 | | 7.18 | 4.7, 7.3, 7.5 |
| 7.12 | 4.11, 4.12, 7.3 | | 7.19 | 7.3, 7.4, 7.5, 7.16, 7.17 |
| 7.13 | 0.8, 7.8 | | 7.20 | 7.7, 7.8, 7.13 |
| 7.14 | 7.13 | | 7.21 | 7.7, 7.8, 7.13, 7.14 |
| 7.15 | 7.2, 7.11 | | | |

Tous les TP tournent en local, sur un PC de 8 Go, avec des sites simulés ou des sources ouvertes. Quand la cible dépasse la machine, la règle de la variante locale s'applique : expérience réduite, calcul, puis extrapolation documentée.

**TP 7.9 — Un crawler distribué.** Un coordinateur et trois workers collectent 100 000 pages simulées, réparties sur 50 sites servis en local. La limite de débit de chaque site est partagée entre les workers (token bucket). Un worker est tué en pleine collecte. Livrable : `distributed-crawl/` avec `coordinator/`, `worker/`, `storage/`, `docker-compose.yml`, `benchmarks/`, `README.md` et `RUNBOOK.md`. Critère : aucune page perdue, aucun doublon en sortie, aucune limite dépassée ; débit mesuré avec 1, 2 et 3 workers ; choix entre Redis, RabbitMQ et Kafka justifié. L'horloge des sites simulés est accélérée : à vitesse réelle, 100 000 pages en 30 minutes sur 50 sites feraient environ 67 requêtes par minute et par site, trop pour beaucoup de sites.

**TP 7.10 — Dédoublonner et recrawler.** Un corpus simulé de 100 000 pages, dont 40 % de quasi-doublons, évolue pendant 30 jours simulés. La version à un million de pages, traitée par lots, est une option. Livrable : `dedup-incremental/` avec le code, les mesures et un `README.md`. Critère : précision supérieure à 95 %, rappel supérieur à 90 %, plus de 40 % de bande passante économisée face à un recrawl complet. La part sémantique (embeddings) se mesure sur un échantillon.

**TP 7.11 — Une collecte versionnée.** 10 000 produits sont suivis pendant 30 jours simulés, avec un changement de schéma au milieu. Livrable : `versioned-collection/` avec les versions, le lineage, la migration et la compaction. Critère : pour une ligne au choix, retrouver la page source, la date, la version du code et le lot en moins de 10 secondes ; après compaction, au moins 3 fois moins de fichiers, sans perte. Le lineage standard relie des traitements et des jeux de données : l'origine de chaque ligne est gardée dans des colonnes de provenance.

**TP 7.12 — Construire ou acheter.** Un client veut 50 millions de pages par jour. Tu compares trois approches (tout construire, tout acheter, mélanger) selon trois scénarios de volume. Livrable : `collection-economics/` avec `cost_model.py`, `scenarios/`, `comparison.md` et `RECOMMENDATION.md` (3 pages). Critère : chaque prix est daté et sourcé, les coûts cachés sont comptés, trois optimisations sont chiffrées, et la recommandation change quand une hypothèse clé change. Variante : une mise à jour toutes les heures multiplie le volume par 24.

**TP 7.13 — Lire cinq blocages.** Cinq blocages sont simulés en local : débit, empreinte TLS, automatisation du navigateur, réputation d'IP, défi. Livrable : `anti-bot-diagnosis/` avec, pour chacun, les indices, le diagnostic, la preuve et la réponse légitime. Critère : les cinq causes sont trouvées, et aucune réponse ne propose un contournement.

**TP 7.14 — Défendre une boutique.** Une boutique FastAPI de démonstration reçoit trois types de robots (un moteur de recherche vérifié, un scraper naïf, un scraper abusif) et de vrais parcours de clients simulés. Livrable : `defend-site/` avec cinq défenses, les mesures avant et après, un tableau de bord et un plan de réponse à incident. Critère : le robot vérifié passe, l'abus est contenu, et le taux de clients bloqués à tort est mesuré et inférieur à 1 %.

**TP 7.15 — La donnée sous contrat.** 100 000 produits, dont une partie est corrompue exprès, passent par le pipeline. Livrable : `data-quality/` avec le contrat, les tests, le rapport de profilage, la datasheet et les alertes. Critère : toutes les corruptions prévues sont détectées ; le pipeline s'arrête au-delà de 1 % de lignes invalides et met ces lignes en quarantaine.

**TP 7.16 — Une extraction mesurée.** Dix sites enregistrés, 10 000 pages de produits, cinq champs, 500 pages annotées à la main. Livrable : `advanced-extraction/` avec le code, le jeu annoté et le rapport qui compare règles, petit modèle et LLM local. Critère : précision supérieure à 95 % et rappel supérieur à 90 % sur le jeu annoté, avec le coût et le temps par page de chaque méthode.

**TP 7.17 — Un corpus pour un modèle.** À partir de textes officiels dont la réutilisation est permise, tu construis un corpus juridique francophone de 100 000 passages. Livrable : `dataset-for-llm/` avec le pipeline, la datasheet, l'analyse des licences et l'évaluation. Critère : licences vérifiées source par source, doublons et contamination mesurés, et perplexité d'un petit modèle comparée avant et après, avec un intervalle de confiance. L'objectif visé est un gain de 10 % ; un résultat plus faible, expliqué, est accepté.

**TP 7.18 — Tenir une flotte.** Dix scrapers tournent pendant 30 jours simulés sur des sites qui changent. Cinq casses surviennent, dont une silencieuse. Livrable : `scraper-fleet/` avec les scrapers, la surveillance, les tests de rejeu, les runbooks et un post-mortem. Critère : chaque casse est détectée en moins de 24 heures simulées et corrigée ; au moins deux réparations sont proposées automatiquement puis validées par les tests. Si un captcha apparaît, la flotte s'arrête sur ce site et cherche un accès légitime.

**TP 7.19 — Un domaine à fond.** Tu choisis un des huit domaines et tu collectes 10 000 éléments depuis des sources ouvertes ou autorisées. Livrable : `specialization-<domaine>/` avec la collecte, une analyse du domaine (10 pages) et un rapport de projet (15 pages). Critère : trois difficultés propres au domaine sont traitées et prouvées par des tests. En santé, la collecte se limite à la littérature scientifique et aux registres publics d'essais. Le projet peut servir de base au track E.

**TP 7.20 — Charte et audit.** Tu écris ta charte de collecte (huit dimensions), puis tu audites un projet : celui d'un pair volontaire ou un projet open source. Livrable : `ethics-collection/` avec `CHARTE.md`, `AUDIT.md` et les recommandations. Critère : au moins trois problèmes établis par une preuve, ou l'explication des vérifications faites si le projet est sain. Un problème grave est d'abord signalé en privé aux auteurs.

**TP 7.21 — Une veille publiée.** Tu suis huit dimensions de l'écosystème pendant un trimestre. Livrable : `ecosystem-watch/` avec une synthèse de 5 pages, publiée. Critère : chaque affirmation est datée et sourcée ; les faits, les annonces et les prévisions sont séparés ; trois prévisions sont écrites de façon à pouvoir être vérifiées plus tard.

### Les cinq preuves d'un expert en collecte

Elles complètent les modules 7.9 à 7.21 et se publient dans le portfolio.

| Preuve | Ce qu'on fait | Livrable |
| --- | --- | --- |
| M.1 Projet substantiel | Une collecte exploitée au moins 30 jours, qui réunit au moins quatre modules de 7.9 à 7.21 | `projects/collection-substantial/` |
| M.2 Contribution open source | Une contribution publique et documentée à un outil de collecte (Scrapy, Crawlee, Playwright, Docling, Pandera…) | `contributions/` |
| M.3 Benchmark reproductible | Trois approches comparées sur la même tâche, avec intervalles de confiance, données et code | `benchmarks/collection/` |
| M.4 Spécialisation | Le domaine du module 7.19, approfondi et tenu à jour | `specialization/<domaine>/` |
| M.5 Audit légal et éthique | L'audit complet de son propre projet M.1, à partir des modules 7.7 et 7.20 ; il ne remplace pas l'avis d'un juriste | `audits/` |

Un même travail peut servir de preuve à la fois ici et dans le parcours principal (contribution, benchmark, track E). La relecture par un humain est recommandée pour M.1, M.2, M.4 et M.5. Elle reste facultative et compte pour la mention expert, comme dans la section « Mécanismes humains ».

### Valider la section 7

| Élément | Règle |
| --- | --- |
| QCM de chaque module | 80 % de bonnes réponses |
| Exercices et TP | Tous les tests passent ; l'agent IA donne au moins 14/20 aux rapports |
| Module sauté | QCM et TP réussis ; mini-projet en plus pour 7.9, 7.12, 7.13, 7.17 et 7.18 |
| Examen oral avec l'IA | Au moins 70 % de réponses jugées correctes, sur M.1 et M.4 |
| Benchmark M.3 | Intervalles de confiance et test de significativité, reproductible par une seule commande |
| Contribution M.2 | Pull request ou issue publique et documentée ; son acceptation ne compte que pour la mention expert |

**À la sortie, tu sais :**

- concevoir une collecte distribuée qui résiste aux pannes et respecte les sites ;
- dédoublonner, versionner et retrouver l'origine de chaque donnée ;
- chiffrer une collecte et recommander de construire ou d'acheter ;
- lire un blocage, obtenir un accès légitime et défendre un site ;
- mettre une donnée sous contrat et mesurer une extraction ;
- construire un corpus d'entraînement documenté et licite ;
- maintenir une flotte de scrapers avec des objectifs de service ;
- travailler dans un domaine précis, avec une charte et une veille à jour.

**Ce que la section 7 ne garantit pas** : un diplôme, un emploi, ni l'expérience du terrain. Il faut encore 2 à 3 ans de pratique réelle pour devenir une référence. Aucun GPU n'est fourni ni exigé.

## Grande section 8 — Automatisation no code

Objectif : automatiser les processus d'une organisation sans tout coder, et en faire un métier. n8n (auto-hébergement, licence Sustainable Use à examiner selon l’usage) en priorité. Dossier `08-automatisation-no-code/`.

| Module | Contenu | Exercice clé |
| --- | --- | --- |
| 8.1 Penser une automatisation | Processus, déclencheurs et actions, données, erreurs, no code ou code, accès et données personnelles | Choisir les trois premières automatisations d'une PME |
| 8.2 n8n en profondeur | Nœuds, expressions, webhooks, erreurs, auto-hébergement, sauvegardes, versionnage, licence | Un n8n auto-hébergé avec trois workflows de PME |
| 8.3 Les autres plateformes | Make, Zapier, Power Automate, Apps Script, outils ouverts, coût selon le volume | La même automatisation sur trois plateformes, et une recommandation |
| 8.4 L'IA dans le no code | Modèles dans un workflow, documents, agents, MCP, RAG sans code, évaluation et sécurité | Un assistant WhatsApp sans code fondé sur les documents d'une entreprise |
| 8.5 Les outils d'une PME | Tableurs, bases no code, formulaires et KoboToolbox, CRM, factures, mobile money, WhatsApp Business | Le système complet d'une PME en outils no code |
| 8.6 Vendre de l'automatisation | Clients, audit, gain chiffré, devis, livraison, maintenance, freelance ou agence | Une offre complète pour une PME réelle |

## Les grands projets

Après les sept étapes et les deux grandes sections, une grande section de **projets réels**, rangés par **familles**. Le but : donner les prérequis des projets qu'un AI engineer rencontre dans sa carrière, et construire un portfolio qui convainc. Chaque projet est assez réaliste pour qu'une entreprise l'achète et l'utilise : un client crédible, ses contraintes réelles, un modèle économique, des critères mesurables et un imprévu en cours de route.

Une famille se lit comme un module : **chaque projet est un chapitre, chaque étape d'expert une leçon**. Dans une même famille, les projets posent des problèmes différents qui se résolvent différemment ; un tableau comparatif apprend à choisir l'approche. Les fiches sont dans `09-projets/`.

| Famille | Projets | Ce qu'elle couvre |
| --- | --- | --- |
| 9.1 Assistants documentaires | Assistant juridique qui cite l'article · Archives scannées et tableaux · Base de connaissances d'entreprise · Questions globales sur 500 rapports · Chiffres en langage naturel · Santé hors ligne et multilingue | RAG hybride, citations, OCR, ColPali, droits d'accès, GraphRAG, texte vers SQL, IA locale |
| 9.2 Agents opérationnels | Back-office d'une coopérative · Outils d'un transitaire par MCP · 200 dossiers de crédit · Veille sur portails sans API · Analyste en bac à sable | Outils, MCP, harness, reprise, agents navigateur, exécution de code |
| 9.3 Systèmes multi-agents | Équipe de recherche · Support à plusieurs spécialistes · Centrale d'achat qui négocie · Un agent ou plusieurs ? | Orchestration, relais, protocoles, comparaison mesurée |
| 9.4 Commercial et relation client | Commercial virtuel · Support WhatsApp · Recommandation de produits · Qualification de prospects | Agents avec limites, recommandation, scoring, effet sur les ventes |
| 9.5 Modèles sur mesure | Réclamations mobile money · Bons de livraison distillés · Calculateur de cotisations · Ton d'une banque · Recherche médicale · Traduction français-wolof | LoRA, distillation, GRPO, DPO, retriever adapté, langue locale |
| 9.6 IA locale et embarquée | Office notarial confidentiel · Diagnostic sur téléphone · Serveur de PME · Parc de 200 tablettes | Quantification, service local, mobile, mises à jour d'un parc |
| 9.7 Voix, vision et contenu | Studio de contenu · Serveur vocal · Reçus et factures · Comptes rendus de réunions · Visuels marketing | Voix en temps réel, modèles vision-langage, transcription, génération d'images |
| 9.8 Données et prédiction | Demande des pharmacies · Score de crédit · Fraude mobile money · Tri du cacao par la vision | Séries temporelles, scoring équitable, classes rares, détection d'objets |
| 9.9 Plateformes à grande échelle | 100 000 utilisateurs · Passerelle LLM · Évaluation continue · 5 millions de documents · 300 clients sur une plateforme | Mise à l'échelle, routage, repli, observabilité, réindexation, multi-clients |
| 9.10 IA de confiance | Test d'intrusion · Garde-fous · Audit de biais · Mise en conformité | Sécurité, équité, droit des données et de l'IA |
| 9.11 Collecte et veille | Observatoire des prix · Agrégateur immobilier · Veille de l'emploi · Veille concurrentielle · Corpus en wolof et haoussa | Collecte à grande échelle, extraction par LLM, dédoublonnage, droit de la collecte |
| 9.12 Automatisation d'entreprise | Société de livraison · Facturation d'un cabinet · Courriels d'un transitaire · École privée · Processus RH | n8n, Power Automate, IA sans code, mobile money, données personnelles |

**La mise à l'échelle** est traitée dans les modules 3.8 (service d'un modèle), 4.8 (performance et coûts), 4.9 (architecture), 4.10 (systèmes distribués), 4.11 (capacité) et 4.12 (performance à l'échelle), puis appliquée dans toute la famille 9.9.

**Validation d'un projet** : ses tests, la grille de l'agent correcteur (au moins 14/20) et l'examen oral avec l'IA (au moins 70 %). Pour un portfolio équilibré, l'apprenant livre des projets dans plusieurs familles.

## Évaluation, certification et organisation open source

**Évaluation.** La progression repose sur des preuves concrètes, pas sur des examens à mémoriser.

Il n'y a pas de note globale : chaque élément est validé ou non, selon des règles automatiques et publiques.

| Élément | Comment il est évalué | Règle de validation |
| --- | --- | --- |
| QCM de fin de cours | Corrigé automatiquement dans le terminal | 80 % de bonnes réponses, nouvelles tentatives illimitées avec des questions tirées au hasard |
| Exercices de code | Tests automatiques | Tous les tests passent |
| Module sauté | QCM et exercice clé du module, passés sur son PC | 80 % au QCM et tous les tests de l'exercice clé au vert ; mini-projet en plus pour 3.5, 3.8, 4.11, 5.4, 5.5, 7.9, 7.12, 7.13, 7.17 et 7.18 |
| Projets d'étape | Tests fonctionnels, contrôles de qualité et de ressources, badge GitHub Actions | Tous les contrôles passent et le badge est vert |
| Correction par l'agent IA | Note sur 20 selon `GRILLE.md` du projet | Au moins 14/20, conseils de l'agent pris en compte |
| Examen oral avec l'IA | 5 à 10 questions sur le code rendu | Au moins 70 % de réponses jugées correctes |
| Benchmark | Intervalles de confiance et test de significativité | Obligatoire dans chaque projet d'étape à partir de l'étape 1 |
| Reproduction de papier | Note de reproduction publiée | Une par étape à partir de l'étape 2 |
| Contribution open source | Pull request ou issue publique et documentée | Une par étape à partir de l'étape 3 |
| Anglais | Documentation, rapports, oraux, articles | Niveau C1 à la sortie |
| Capstone | Utilisateur réel et deux semaines d'usage | Retours documentés, une itération livrée |
| Spécialisation | Un track et son projet | Projet validé comme un projet d'étape |
| Mention expert (facultative) | Mentorat, revues humaines, examens oraux humains, contribution acceptée | Les quatre preuves de la section « Mécanismes humains » |

Une étape est validée quand tous ses QCM (ou les modules sautés), son projet et son examen oral le sont, avec la reproduction et la contribution quand l'étape les demande. Le script `progression.py` enregistre ces résultats dans un fichier du dépôt de l'apprenant.

**Paliers d'anglais.** L'anglais monte par paliers, avec un niveau C1 visé à la sortie (module T.4).

| Étape | Attendu |
| --- | --- |
| Étape 0 | Lire la documentation technique en anglais |
| Étapes 1–2 | README et commentaires de code en anglais |
| Étapes 3–4 | Rapports de projet en anglais, examen oral avec l'IA à moitié en anglais |
| Étapes 5–6 | Examens oraux et vidéos entièrement en anglais, entretiens d'embauche simulés avec l'IA |
| Sortie | C1 : lire un papier arXiv sans dictionnaire, écrire un design doc, soutenir un entretien technique |

**Certification.** Aucun humain ne contrôle les résultats du parcours, donc la formation ne délivre pas de diplôme officiel. La preuve de niveau est le **portfolio GitHub vérifiable** : chaque projet est public, ses tests passent avec un badge vert, et le rapport de l'agent correcteur y est joint. Les preuves de la mention expert s'y ajoutent si l'apprenant l'a demandée. À la fin du parcours, un script génère une page de portfolio qui liste les étapes validées avec un lien vers chaque projet. Un recruteur peut tout vérifier en quelques minutes, ce qui pèse plus qu'un certificat.

**Ce que le parcours apporte à celui qui va au bout.**

- Des fondations théoriques solides : statistiques, optimisation, théorie des LLM.
- La maîtrise des systèmes : réseaux, distribution, capacité, performance.
- La capacité à créer de la connaissance : reproduire, mesurer, contribuer.
- Une culture de la sécurité et de la sûreté : agents, alignement, sobriété.
- Une spécialisation, un portfolio vérifiable, un utilisateur réel et un anglais de niveau C1.

**Ce qu'il ne garantit pas.**

- **La réussite** : elle dépend de l'engagement de l'apprenant.
- **Une reconnaissance formelle** : il n'y a pas de diplôme, seulement un portfolio vérifiable.
- **Un poste de staff engineer dès la sortie** : il faut encore 2 à 3 ans d'expérience réelle.
- **L'accès à un GPU** : tout est conçu pour un PC de 8 Go, avec Colab et Kaggle en option.

**Apprendre en autonomie.**

- **Suivi de progression** : `progression.py` affiche les modules faits, les suivants, et le temps estimé restant.
- **Aide** : une FAQ par module avec les erreurs fréquentes, des indices progressifs dans chaque exercice, et l'agent IA pour poser des questions sur le cours.
- **Entraide** : GitHub Discussions, gratuit, pour échanger entre apprenants, trouver un relecteur ou former une cohorte. La formation ne fournit pas de mentor (voir H.1).
- **Rattrapage** : les deux consolidations laissent le temps de terminer un projet en retard ou de revoir une étape, avant la reproduction ou la contribution demandée.
- **Rythme libre** : chacun peut faire une pause et reprendre quand il veut, sans rien perdre ; sa progression reste dans son dépôt.

**Organisation open source.**

- **Dépôt GitHub central** : tout le parcours (cours, QCM, exercices, projets, tests, outils de validation, tracks, modules transversaux), structuré comme décrit dans la section Fonctionnement.
- **Licences** : CC BY-SA 4.0 pour les contenus, MIT pour le code.
- **Contributions** : guide du contributeur, modèles d'issues, chaque ajout relu par un mainteneur et validé par la CI.
- **Mises à jour** : une revue complète chaque année, une revue de l’étape 3 et de la liste des API recommandées tous les 3 à 6 mois, car le domaine des LLM et les prix changent très vite.
- **Accès au calcul** : PC de l'apprenant par défaut ; Colab et Kaggle gratuits en option pour aller plus vite ; jamais de dépense obligatoire.
- **Faible connexion** : tout le contenu est dans le dépôt ; les vidéos sont compressées et facultatives ; les modèles et jeux de données se téléchargent une seule fois.
- **Traduction** : contenus en français d'abord, version anglaise ensuite, puis traductions communautaires.

**Décisions prises (24 novembre 2026).**

- **Format** : 100 % en ligne, aucune session en présentiel.
- **Financement** : aucun pour l'instant. Tout est conçu pour fonctionner gratuitement sur un PC d'entrée de gamme ; quand une API payante est utile, on recommande la moins chère.
- **Partenaires** : aucun pour l'instant. Les sujets du capstone sont fournis par la formation ou choisis par l'apprenant.
- **Parcours** : un seul parcours, du débutant à l'expert, en 7 étapes (0 à 6). Plus de Prépa séparée ni de test d'entrée : on saute un module en réussissant son QCM et son exercice clé. Ajout du module 0.0 « Préparer son PC ».
- **Durées (25 novembre 2026)** : aucune durée imposée, ni par leçon, ni par module, ni par étape. Un chapitre est un thème, un module a autant de chapitres et de leçons que son sujet l'exige, et chacun avance à son rythme.
- **Plateforme** : site de partage du savoir, sans compte, sans inscription, sans suivi ; la pratique et la progression restent dans le dépôt de l'apprenant.
- **Mentors** : aucun pour l'instant. L'évaluation repose sur les QCM, les tests automatiques et l'agent IA. *(Complété le 18 décembre 2026.)*

**Décisions prises (18 décembre 2026, version 2.0).**

- **Modules** : 25 ajouts, de 43 à 68, soit 16 modules d'étape, 4 modules transversaux et 5 tracks.
- **Fondations théoriques** : statistiques inférentielles et théorie de l'information (0.6), optimisation (0.7), théorie des LLM (3.11).
- **Systèmes et performance** : réseaux et Linux (0.8), benchmarking (1.9), entraînement distribué (2.6), profilage (2.7), systèmes distribués (4.10), capacité d'inférence (4.11), performance à l'échelle (4.12).
- **Modèles** : multimodal avancé (3.12), interprétabilité (3.13).
- **Confiance** : alignement (5.4), sûreté des agents (5.5), Green AI (5.6).
- **Étape 6** : le capstone devient 6.1, Produit 6.2, Carrière 6.3 ; ajout des frontières 2026–2036 (6.4).
- **Recherche et anglais** : modules transversaux T.1 à T.4, niveau C1 visé.
- **Spécialisation** : un track obligatoire, au choix parmi cinq, après l'étape 4.
- **Mécanismes humains** : mentorat (H.1), revue humaine (H.2), examen oral humain (H.3), cohorte (H.4). Tous facultatifs : ils ne comptent que pour la mention expert, et l'IA suffit pour terminer le parcours.
- **Validation** : benchmark statistique, reproduction de papier, contribution open source, utilisateur réel pour le capstone, mini-projet pour sauter 3.5, 3.8, 4.11, 5.4 et 5.5.
- **Section 7, version 2** : 13 modules ajoutés (7.9 à 7.21), de 8 à 21, cinq preuves d'expert (M.1 à M.5) et des règles de validation propres. Mini-projet pour sauter 7.9, 7.12, 7.13, 7.17 et 7.18. Le contournement des protections reste exclu, et la relecture humaine reste facultative.
