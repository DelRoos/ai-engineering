---
id: "6.4"
titre: "Cartographie des frontières 2026–2036"
parcours: "06-capstone"
promesse: "Reconnaître les domaines qui montent, séparer une preuve d'une promesse, et choisir où investir ton temps après avoir essayé toi-même."
question_saut: "Tu sais déjà programmer FedAvg, expliquer ce que MIG isole, et défendre trois domaines d'avenir avec des preuves datées ?"
qcm: true
prerequis: ["2.2", "3.12", "4.11", "5.3", "5.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 6.4 — Cartographie des frontières 2026–2036

## Extrait du programme

- **Contenu** : AI for science (biologie, chimie, matériaux, climat : exemples, limites, opportunités) ; embodied AI et robotique (modèles vision-langage-action (VLA), simulation, sim-to-real) ; calcul confidentiel (federated learning, differential privacy, confidential computing : TEE, MPC, FHE) ; AI economics (coût marginal, élasticité, modèles économiques, marché du travail) ; systèmes d'exploitation pour l'IA (scheduling GPU, MIG, multi-tenancy, isolation) ; réglementation émergente (calendrier de l'AI Act, lois nationales, standards ISO/IEC) ; recherche ouverte (où lire (arXiv, conférences), comment suivre, comment contribuer)
- **Exercice clé** : TP 6.4 — Trois expériences aux frontières : A. federated learning (FedAvg sur 3 clients simulés, convergence comparée à celle d'un entraînement centralisé) ; B. AI for science (synthèse de 2 articles récents) ; C. AI economics (analyse d'un cas réel : le coût d'un service LLM face à son prix de vente, avec des chiffres datés)

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Lire un résultat d'IA pour la science et dire ce qui est prédit, vérifié ou espéré. | ex01 à ex03, exercice clé (ex24), qcm |
| O2 | Expliquer comment un robot apprend, et mesurer ce qu'il perd quand la physique change (réalité elle-même simulée). | ex04 à ex06, qcm |
| O3 | Programmer FedAvg et choisir une protection selon la menace. | ex07 à ex11, exercice clé (ex24), qcm |
| O4 | Calculer la marge d'un service d'IA et discuter ses effets sur la demande et le travail. | ex12 à ex14, exercice clé (ex24), qcm |
| O5 | Partager des GPU entre équipes : ordonnancer, isoler, mesurer l'attente. | ex15 à ex17, qcm |
| O6 | Suivre un texte ou une norme qui change, et dire ce qu'il change pour un projet. | ex18 à ex20, qcm |
| O7 | Construire une feuille de route datée, fondée sur des preuves et sur un essai. | ex21 à ex23, exercice clé (ex24), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | L'IA au service de la science | 3 |
| 2 | Des modèles qui agissent dans le monde physique | 3 |
| 3 | Calculer sans montrer ses données | 5 |
| 4 | L'économie de l'IA | 3 |
| 5 | Partager les machines de l'IA | 3 |
| 6 | Des règles qui bougent | 3 |
| 7 | Lire la recherche et tracer sa route | 4 |

## Notions, dans l'ordre

Chaque chapitre ouvre un domaine avec les mêmes questions : quel problème, quelle idée, quelle preuve, quelles limites, quelle place pour toi ? Les world models et la simulation sont vus en 3.12, le calcul du coût d'inférence en 4.8 et 4.11, l'AI Act et les lois en 5.3, le prix d'un produit en 6.2. Ce module n'y revient pas : il regarde ce qui change, et comment juger ce qui n'existe pas encore. L'isolation par processus, conteneur et machine virtuelle est vue en 5.5 ; ici, on l'applique au partage d'un GPU entre clients. L'élasticité est ici celle du prix, pas celle des serveurs vue en 4.11 ; l'effet rebond est vu en 5.6. La lecture d'un article s'appuie sur les chapitres 1 et 2 de T.1. T.3 présente arXiv, les conférences et la veille régulière ; ici, on s'en sert pour juger la maturité d'un domaine.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `predire-avant-essayer` | Prédire avant d'essayer : ce que l'IA change dans un laboratoire | O1 |
| 1 | `structure-proteines` | La structure des protéines : ce qui est prédit, et avec quelle confiance | O1 |
| 1 | `chimie-materiaux` | Molécules et matériaux : trier des millions de candidats | O1 |
| 1 | `climat-meteo` | Climat et météo : des prévisions apprises sur le passé | O1 |
| 1 | `prediction-ou-decouverte` | Une prédiction n'est pas encore une découverte | O1 |
| 1 | `science-opportunites` | Où un ingénieur peut aider : données, outils et questions locales | O1 |
| 2 | `boucle-robot` | Percevoir, décider, bouger : la boucle d'un robot | O2 |
| 2 | `modele-vla` | Le modèle vision-langage-action : d'une phrase à un geste | O2 |
| 2 | `demonstrations-robot` | Apprendre par démonstration : pourquoi les données manquent | O2 |
| 2 | `simuler-robot` | Apprendre en simulation, sans rien casser | O2 |
| 2 | `sim-to-real` | De la simulation au réel : mesurer l'écart et le réduire | O2 |
| 2 | `limites-robots` | Sécurité, coût et vidéos de démo : ce qu'on ne voit pas | O2 |
| 3 | `menace-calcul` | Qui ne doit pas voir quoi ? Partir de la menace | O3 |
| 3 | `fedavg` | Federated learning : les données restent, les poids voyagent | O3 |
| 3 | `clients-differents` | Quand les clients ne se ressemblent pas | O3 |
| 3 | `fuites-gradients` | Ce que des poids partagés peuvent encore révéler | O3 |
| 3 | `differential-privacy` | Differential privacy : ajouter du bruit, avec un budget | O3 |
| 3 | `mpc` | MPC : calculer un total sans montrer sa part | O3 |
| 3 | `fhe` | FHE : calculer sur des nombres chiffrés, et à quel prix | O3 |
| 3 | `tee` | TEE : une zone protégée dans le processeur, et à qui l'on fait confiance | O3 |
| 4 | `cout-marginal` | Le coût marginal : combien coûte une réponse de plus | O4 |
| 4 | `marge-service` | Coût, prix et marge d'un service LLM | O4 |
| 4 | `elasticite-prix` | L'élasticité : quand le prix baisse, l'usage monte | O4 |
| 4 | `modeles-revenus-ia` | Qui gagne de l'argent, et comment : modèles ouverts, API, services | O4 |
| 4 | `taches-emplois` | Des tâches changent avant les emplois : lire une étude sur le travail | O4 |
| 4 | `chiffres-dates` | Des chiffres datés, une fourchette et une hypothèse fragile | O4 |
| 5 | `file-attente-gpu` | Pourquoi des GPU chers restent vides pendant qu'on attend | O5 |
| 5 | `ordonnancer-gpu` | Ordonnancer : priorité, équité et tâches à lancer ensemble | O5 |
| 5 | `mig` | MIG : couper un GPU en parts séparées | O5 |
| 5 | `partage-temps` | Partager dans le temps : souple, mais moins isolé | O5 |
| 5 | `multi-tenancy` | Multi-tenancy : quotas, voisins bruyants et facturation | O5 |
| 5 | `niveaux-isolation` | Isoler des clients sur un même GPU : ce que chaque niveau protège | O5 |
| 6 | `texte-en-mouvement` | Projet, adopté, applicable : l'état d'un texte | O6 |
| 6 | `calendrier-reglement` | Relire le calendrier de l'AI Act à sa source | O6 |
| 6 | `lois-nationales-suivi` | Suivre la loi de son pays quand rien n'est centralisé | O6 |
| 6 | `normes-iso` | Norme ISO/IEC, loi et certification : trois choses différentes | O6 |
| 6 | `effet-sur-projet` | Traduire un changement de règle en tâches | O6 |
| 7 | `ou-lire` | arXiv, conférences, revues : qui a vérifié quoi ? | O7 |
| 7 | `suivre-domaine` | Suivre un domaine par ses équipes, ses mesures et ses échecs | O7 |
| 7 | `maturite` | Annonce, démo, article, reproduction, usage : cinq degrés de preuve | O7 |
| 7 | `contribuer-recherche` | Contribuer à la recherche ouverte sans laboratoire | O7 |
| 7 | `choisir-domaines` | Choisir trois domaines : intérêt, preuve, accès, utilité locale | O7 |
| 7 | `feuille-de-route` | Écrire une feuille de route 2026–2036 qu'on pourra juger | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| AI for science | A | `predire-avant-essayer` |
| embodied AI | A | `boucle-robot` |
| vision-language-action model (VLA) | A | `modele-vla` |
| sim-to-real | A | `sim-to-real` |
| federated learning | A | `fedavg` |
| differential privacy | A | `differential-privacy` |
| secure multi-party computation (MPC) | A | `mpc` |
| fully homomorphic encryption (FHE) | A | `fhe` |
| trusted execution environment (TEE) | A | `tee` |
| coût marginal (marginal cost) | B | `cout-marginal` |
| élasticité (elasticity) | B | `elasticite-prix` |
| scheduling | A | `ordonnancer-gpu` |
| multi-tenancy | A | `multi-tenancy` |
| preprint | A | `ou-lire` |

## Fil rouge et ancrage local

- **Situation** : À Kindia, en Guinée, un institut de recherche agronomique prépare ses dix prochaines années. Il ne peut soutenir que trois domaines. Un vendeur lui propose un robot de récolte, un autre une plateforme « totalement confidentielle », et trois laboratoires de sols refusent de partager leurs analyses. Tu dois dire ce qui est prouvé, ce qui est promis, et par quoi commencer.
- **Personnages** : Bintou, directrice scientifique ; Anselme, responsable des laboratoires ; Lalla, économiste.
- **Données utilisées** : analyses de sols produites par un script à graine fixe, réparties entre 3 clients simulés ; journal d'usage de GPU simulé ; grille de coûts fictive pour les exercices ; pour la partie C du TP, un service réel et ses prix publics datés. Pour la partie B, 2 articles choisis dans une liste fournie.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 6.4-ex01 à ex03 | L'IA au service de la science | O1 | 2 | non |
| 6.4-ex04 à ex06 | Des modèles qui agissent dans le monde physique | O2 | 2 | non |
| 6.4-ex07 à ex11 | Calculer sans montrer ses données | O3 | 3 | non |
| 6.4-ex12 à ex14 | L'économie de l'IA | O4 | 2 | non |
| 6.4-ex15 à ex17 | Partager les machines de l'IA | O5 | 2–3 | non |
| 6.4-ex18 à ex20 | Des règles qui bougent | O6 | 2 | non |
| 6.4-ex21 à ex23 | Lire la recherche et tracer sa route | O7 | 2 | non |
| 6.4-ex24 | Exercice clé : trois expériences aux frontières | O1, O3, O4, O7 | 3 | oui → GRILLE.md (PAPER_NOTES.md, ECONOMICS_ANALYSIS.md et ROADMAP_2026_2036.md) |

L'exercice clé est le TP 6.4 du programme. Livrable : `frontiers/` avec `federated/`, `PAPER_NOTES.md`, `ECONOMICS_ANALYSIS.md` et `ROADMAP_2026_2036.md`. Partie A : les 3 clients sont trois jeux de données dans un même programme, ou trois processus lancés à tour de rôle ; aucun réseau n'est nécessaire. On compare la convergence : les courbes de perte des deux entraînements, à nombre égal d'exemples vus, d'abord avec des clients semblables, puis avec des clients différents. Partie B : 2 articles récents, un sur les protéines et un sur les matériaux. Partie C : le cas est un service LLM réel ; chaque prix porte sa source et sa date ; le calcul est refait avec une hypothèse haute et une basse.

Critère du programme : l'apprenant identifie 3 domaines émergents, explique leur pertinence et a mené au moins une expérience pratique dans l'un d'eux. La partie A compte comme cette expérience si le calcul confidentiel est l'un des trois domaines choisis. Sinon, l'apprenant ajoute un petit essai dans l'un de ses domaines, à partir d'un exercice du module. La feuille de route est jugée sur ses preuves et sur ses dates de révision, pas sur l'exactitude de ses prévisions.

Les chapitres 2 et 5 ne demandent ni robot ni GPU. Le robot est un petit modèle physique en Python, dont on change le frottement et le retard. Ce second réglage joue le rôle du réel : le résultat ne prouve rien sur un vrai robot. L'ordonnanceur est un simulateur de file d'attente.

## Épreuve de niveau expert

**Épreuve** : un fournisseur propose à l'institut une plateforme de federated learning « où aucune donnée ne sort, donc sans aucun risque ». Seuls sa brochure, un article et un petit jeu simulé sont disponibles. Dis ce qui est démontré, ce qui ne l'est pas, et ce que l'institut doit signer ou refuser.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La menace que la brochure passe sous silence, et l'affirmation sans preuve |
| Comparer | FedAvg, entraînement séparé et entraînement centralisé sur les mêmes données, avec clients semblables puis différents ; effet du bruit de confidentialité sur la qualité |
| Choisir | Une recommandation pour l'institut, avec le coût, la protection retenue, ses limites et le résultat qui la ferait changer |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| FedAvg | établie | programmé de zéro, 3 clients simulés |
| Differential privacy | établie, réglage délicat | moyenne bruitée en Python, budget de confidentialité calculé |
| MPC | établie, coûteuse en communication | partage de secret additif, sur de petits nombres |
| FHE | établie, très coûteuse en calcul | très petit exemple, puis lecture de mesures publiées |
| TEE | établie, demande un matériel précis | étude documentée du modèle de confiance, sans matériel |
| Modèles vision-langage-action | expérimentale | lecture critique et contrôle d'un robot simulé en Python |
| MIG et partage de GPU | établie, demande un GPU compatible | simulation de l'ordonnancement et documentation du constructeur |
| Prédiction de structures de protéines | établie, à confirmer par l'expérience | consultation de structures publiées et de leur indice de confiance |
| Prévision économique à dix ans | expérimentale | fourchettes, hypothèses écrites et date de révision |

## Ressources matérielles

- **RAM maximale** : 3 Go visés pour FedAvg sur un petit modèle, à mesurer à l'étape 2
- **Téléchargements** : les 2 articles du TP, quelques Mo ; toutes les données sont produites par script
- **Temps de calcul le plus long** : l'entraînement fédéré et sa comparaison centralisée, à garder sous 30 minutes sur 4 cœurs ; durée à mesurer
- **Dépendances nouvelles** : aucune obligatoire ; NumPy et PyTorch sont déjà installés. Aucun framework de federated learning n'est exigé
- **Matériel spécial** : aucun. Robot, GPU compatible MIG et processeur avec TEE sont étudiés par simulation ou par lecture
- **API payante** : aucune ; la partie C lit des grilles de prix publiques sans créer de compte

## Point de contrôle sécurité et éthique

- « Les données ne sortent pas » ne veut pas dire « aucune fuite » : le module montre ce que des poids partagés peuvent révéler, sur des données simulées seulement.
- Un résultat de biologie ou de chimie n'est jamais présenté comme un conseil de santé ou un produit prêt. Les articles fournis sont choisis hors des sujets dangereux.
- Un robot qui échoue peut blesser : aucun essai physique n'est demandé.
- Les effets sur l'emploi sont décrits avec leurs sources et leurs désaccords, sans promesse ni menace.
- Les textes de loi sont lus à la source officielle, avec la date de lecture. Le module n'est pas un conseil juridique.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [FedAvg (McMahan et al.)](https://arxiv.org/abs/1602.05629) | anglais | article | accès libre | L'algorithme de la partie A, à la source. |
| [What is Federated Learning? (Flower)](https://flower.ai/docs/framework/tutorial-series-what-is-federated-learning.html) | anglais | tutoriel | accès libre | L'idée expliquée pas à pas, avec des schémas. |
| [Programming Differential Privacy](https://programming-dp.com/) | anglais | livre en ligne | accès libre | La confidentialité différentielle, avec du code Python. |
| [AlphaFold Protein Structure Database](https://alphafold.ebi.ac.uk/) | anglais | base de données | CC BY 4.0, sauf données Kinome (CC BY-NC 4.0) | Voir une structure prédite et son indice de confiance. |
| [OpenVLA](https://arxiv.org/abs/2406.09246) | anglais | article | CC BY 4.0 | Un modèle vision-langage-action ouvert et ses limites. |
| [MIG User Guide (NVIDIA)](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/) | anglais | documentation | accès libre | Ce que MIG sépare vraiment, selon le constructeur. |
| [Législation sur l'IA (Commission européenne)](https://digital-strategy.ec.europa.eu/fr/policies/regulatory-framework-ai) | français | site officiel | accès libre | Le calendrier à relire avant chaque décision. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date :
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : le calendrier de l'AI Act a été modifié (page de la Commission lue le 2026-12-26 : 2 décembre 2027 pour l'annexe III, 2 août 2028 pour l'annexe I) ; à relire sur la page officielle au moment d'écrire le chapitre 6.
- TODO(vérifier) : les normes ISO/IEC à citer, leur statut et leur date. Leur texte est payant : ne citer que les résumés publics, et ne jamais en demander l'achat.
- TODO(vérifier) : la liste d'articles récents sur les protéines et les matériaux, leur licence et leur accès gratuit.
- TODO(vérifier) : les prix d'API et de location de GPU de la partie C, avec leur date et une copie enregistrée pour travailler hors ligne.
- TODO(vérifier) : les études sur l'IA et le travail à présenter, avec au moins une qui porte sur l'Afrique.
- TODO(vérifier) : la RAM et la durée de FedAvg sur la machine minimale, et le modèle retenu.
- TODO(vérifier) : l'exemple de FHE réalisable en Python sur un PC de 8 Go, et la taille de sa bibliothèque éventuelle.
- TODO(vérifier) : relire le renvoi à T.3 quand sa fiche sera validée ; relire aussi le lien avec le chapitre 8 de 3.12 (simulation et réel) avant d'écrire le chapitre 2.
- TODO(vérifier) : le programme range MPC et FHE sous confidential computing ; dire dans le cours que l'industrie réserve souvent ce terme aux TEE.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
