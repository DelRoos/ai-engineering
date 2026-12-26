---
id: "A"
titre: "Agents et plateformes"
parcours: "11-specialisations"
promesse: "Construire une plateforme où travaillent les agents de plusieurs clients, bien isolés, avec un journal de leurs actions et une mesure continue de leur qualité."
question_saut: "Tu sais déjà faire tourner les agents de trois clients sur une même plateforme, prouver leur isolation et bloquer une version qui a régressé ?"
qcm: false
prerequis: ["3.5", "3.6", "4.7", "4.10"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du track A — Agents et plateformes

## Extrait du programme

- **Contenu** : Multi-agents et protocoles, MCP en profondeur, harness pour tâches longues, évaluation d'agents, plateformes (LangGraph, CrewAI, PydanticAI), gouvernance
- **Exercice clé** : Plateforme d'agents multi-clients avec isolation, audit et évaluation continue

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Expliquer six papiers sur les agents et rejouer un résultat à petite échelle. | ex01 à ex03 : `PAPER_NOTES.md` et note de reproduction |
| O2 | Construire et faire évoluer un serveur MCP distant, avec ses autorisations. | ex04 à ex07, projet (ex30) |
| O3 | Faire coopérer des agents par un protocole, sans leur prêter trop de droits. | ex08 à ex11, projet (ex30) |
| O4 | Reprendre une tâche longue après une panne ou une mise à jour, sans action en double. | ex12 à ex15, projet (ex30) |
| O5 | Comparer trois plateformes sur la même tâche et justifier un choix. | ex16 à ex18, projet (ex30) : tableau de comparaison |
| O6 | Mesurer un agent avec ses incertitudes et bloquer une régression. | ex19 à ex22, projet (ex30) : benchmark |
| O7 | Isoler les clients et retracer chaque action d'un agent. | ex23 à ex26, projet (ex30) : tests d'isolation et audit |
| O8 | Livrer, documenter et défendre une plateforme, et proposer une contribution open source. | ex27 à ex29, projet (ex30), examen oral, `contributions/` |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Lire le domaine | 3 |
| 2 | MCP en profondeur | 4 |
| 3 | Des agents qui coopèrent | 4 |
| 4 | Le harness des tâches longues | 4 |
| 5 | Comparer les plateformes | 3 |
| 6 | Évaluer en continu | 4 |
| 7 | Gouverner les agents | 4 |
| 8 | Contribuer et livrer | 4 |

**Ordre conseillé.** Le track s'ouvre après l'étape 4. Les prérequis du front matter suffisent pour commencer : agents (3.6), évaluation (3.5), traces (4.7), systèmes distribués (4.10). Le module 5.1 est conseillé avant le chapitre 2, et 5.5 avant le chapitre 7. Un des projets de 9.2 ou de 9.3 est un bon entraînement avant le chapitre 8. Aucun de ces modules n'est obligatoire pour ouvrir le track : chaque chapitre rappelle en quelques lignes ce qu'il utilise.

## Notions, dans l'ordre

Le module 3.6 a construit un agent, un serveur MCP et un harness simples. La famille 9.2 met un serveur MCP en production pour un seul client, et 9.3 compare un agent seul à une équipe. Le module 5.5 enferme un agent et l'attaque. Pour un seul agent, 5.5 a déjà donné les droits par tâche, la décision hors du modèle, l'annulation et le journal d'audit. 4.10 a donné la clé d'idempotence, et 4.7 l'évaluation continue. 9.9 a isolé les données des clients et traité le voisin bruyant. Ici, on applique tout cela à plusieurs agents et à plusieurs clients. On ajoute ce qui manque pour une plateforme : la version sans session de MCP, la délégation de droits, l'exécution durable, l'évaluation continue des agents, client par client, et l'identité de chaque agent.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `carte-du-domaine-agents` | La carte du domaine : questions réglées, questions ouvertes | O1 |
| 1 | `lire-react` | Lire ReAct : ce que l'article compare, et à quoi | O1 |
| 1 | `lire-tau-bench` | Lire τ-bench et τ²-bench : juger un agent sur l'état final | O1 |
| 1 | `lire-echecs-multi-agents` | Lire « Why Do Multi-Agent LLM Systems Fail? » : une liste d'échecs classés | O1 |
| 1 | `lire-bancs-generaux` | Lire GAIA et SWE-bench : ce qu'un score général ne dit pas | O1 |
| 1 | `rejouer-en-petit` | Rejouer un résultat avec un petit modèle, et expliquer l'écart | O1 |
| 1 | `reference-du-track` | Fixer sa référence : l'agent simple que tout le track devra battre | O1 |
| 2 | `mcp-sans-session` | MCP sans session : où ranger l'état entre deux appels | O2 |
| 2 | `versions-et-capacites` | Annoncer ses versions et ses capacités à chaque requête | O2 |
| 2 | `demande-en-plusieurs-tours` | Il manque une information : répondre, demander, reprendre | O2 |
| 2 | `extension-taches-mcp` | Les tâches longues dans MCP : une extension, un suivi | O2 |
| 2 | `autorisation-mcp` | L'autorisation : qui délivre le jeton, pour quel serveur, pour quels droits | O2 |
| 2 | `cache-des-listes` | Mettre en cache la liste des outils sans la mélanger entre clients | O2 |
| 2 | `catalogue-de-serveurs` | Un catalogue interne : quels serveurs, vérifiés par qui | O2 |
| 2 | `migrer-un-serveur` | Migrer un serveur vers une nouvelle version sans couper les anciens clients | O2 |
| 3 | `mcp-ou-a2a` | MCP ou A2A : appeler un outil, ou confier un travail | O3 |
| 3 | `carte-d-agent` | La carte d'un agent : ce qu'il annonce savoir faire | O3 |
| 3 | `vie-d-une-tache-a2a` | La vie d'une tâche A2A : reçue, en cours, en attente, finie | O3 |
| 3 | `contrat-entre-agents` | Un contrat entre agents : entrées, sorties, délai, erreurs | O3 |
| 3 | `delegation-de-droits` | Déléguer moins de droits que l'on en a | O3 |
| 3 | `etat-partage-agents` | Deux agents écrivent au même endroit : éviter l'écrasement | O3 |
| 3 | `panne-dans-l-equipe` | Quand un agent se tait ou se trompe : délai, relais, arrêt | O3 |
| 4 | `execution-durable` | L'exécution durable : un journal d'événements, puis un rejeu | O4 |
| 4 | `appels-non-deterministes` | Rejouer sans rappeler le modèle : enregistrer ses réponses | O4 |
| 4 | `outil-sans-doublon` | Un outil qui écrit : une clé, une seule écriture | O4 |
| 4 | `annuler-une-suite-d-actions` | Défaire une suite d'actions : les actions de compensation | O4 |
| 4 | `attente-de-plusieurs-jours` | Attendre un accord pendant trois jours sans rien garder en mémoire | O4 |
| 4 | `reprise-apres-mise-a-jour` | Reprendre une tâche commencée avec l'ancienne version | O4 |
| 4 | `budget-de-tache` | Un budget par tâche : tokens, temps, actions | O4 |
| 4 | `oubli-mesure` | Mesurer ce que la compaction fait oublier | O4 |
| 5 | `criteres-de-plateforme` | Les critères avant les outils : état, reprise, tests, sortie | O5 |
| 5 | `langgraph-persistance` | LangGraph : états enregistrés, interruption et reprise | O5 |
| 5 | `crewai-equipes-flux` | CrewAI : des équipes et des flux | O5 |
| 5 | `pydanticai-types` | PydanticAI : des agents typés et testables | O5 |
| 5 | `meme-tache-trois-fois` | La même tâche écrite trois fois, au même budget | O5 |
| 5 | `cout-du-framework` | Ce que le framework ajoute : appels cachés, délai, dépendances | O5 |
| 5 | `garder-une-porte-de-sortie` | Garder la logique métier hors du framework | O5 |
| 6 | `juger-l-etat-final` | Juger l'état final de la base plutôt que la belle phrase | O6 |
| 6 | `utilisateur-simule-credible` | Un utilisateur simulé : le rendre crédible, puis le contrôler | O6 |
| 6 | `reussir-k-fois` | Réussir une fois ou réussir huit fois de suite | O6 |
| 6 | `bruit-entre-deux-versions` | Meilleur ou chanceux : comparer deux versions sur les mêmes tâches | O6 |
| 6 | `agent-qui-triche` | L'agent qui passe le test sans faire le travail | O6 |
| 6 | `de-l-incident-au-test` | Un échec réel devient un test | O6 |
| 6 | `portes-de-qualite` | Trois portes : avant la fusion, avant la mise en ligne, après | O6 |
| 6 | `battre-la-reference` | Battre la référence à budget égal, et publier la mesure | O6 |
| 7 | `identite-d-agent` | Une identité par agent, distincte de celle de l'utilisateur | O7 |
| 7 | `regles-hors-du-prompt` | Des règles dans du code, hors du prompt | O7 |
| 7 | `cloisons-entre-clients` | Quatre cloisons : données, mémoire, outils, secrets | O7 |
| 7 | `prouver-l-isolation` | Prouver l'isolation : des tests qui essaient de traverser | O7 |
| 7 | `parts-equitables` | Une part équitable du modèle pour chaque client | O7 |
| 7 | `journal-verifiable` | Un journal d'audit où une ligne modifiée se voit | O7 |
| 7 | `accord-selon-le-risque` | Demander un accord selon le risque, sans fatiguer la personne | O7 |
| 7 | `registre-des-agents` | Le registre des agents : responsable, droits, revue, retrait | O7 |
| 8 | `choisir-sa-contribution-agents` | Trouver une contribution utile dans un projet d'agents | O8 |
| 8 | `reproduire-pour-contribuer` | Réduire un bug à vingt lignes avant d'ouvrir une issue | O8 |
| 8 | `suivre-sa-contribution` | Répondre à une revue, ou documenter une absence de réponse | O8 |
| 8 | `cadrer-la-plateforme` | Cadrer la plateforme : trois clients, une promesse, des limites | O8 |
| 8 | `parcours-d-une-action` | Suivre une action, de la demande du client au journal | O8 |
| 8 | `repetition-de-panne` | Répéter la panne avant la démonstration | O8 |
| 8 | `extrapoler-la-charge` | De trois clients à cent : calculer, puis dire ce qu'on ignore | O8 |
| 8 | `defendre-la-plateforme` | Défendre ses choix à l'oral, en anglais | O8 |

**Papiers à lire** (chapitre 1, puis au fil du track) : [ReAct](https://arxiv.org/abs/2210.03629), [τ-bench](https://arxiv.org/abs/2406.12045), [τ²-bench](https://arxiv.org/abs/2506.07982), [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), [GAIA](https://arxiv.org/abs/2311.12983) et [SWE-bench](https://arxiv.org/abs/2310.06770). La spécification de MCP se lit en entier, avec la page de ses changements.

**Benchmarks à battre** (chapitre 6). La cible est ta propre référence du chapitre 1, à budget égal : mêmes tâches, même modèle, même nombre maximal de tokens. Chaque comparaison donne ses intervalles de confiance et un test de significativité, comme dans tout projet d'étape.

- **Réussite sur des tâches à outils** : la référence est l'agent simple du chapitre 1. Cible : un gain dont l'intervalle de confiance exclut zéro, ou un résultat négatif expliqué.
- **Régularité sur plusieurs essais** : la référence est le taux de réussite à tous les essais de l'agent simple. Cible : un taux plus élevé, à budget égal, ou un résultat négatif expliqué.
- **Reprise après une panne** : la référence est un agent sans journal. Cible : aucune action en double, aucune tâche perdue.
- **Isolation entre clients** : aucune tolérance. Cible : aucune lecture croisée sur tous les tests fournis.

Un petit lot de tâches est fourni, dans l'esprit de τ²-bench. Le vrai τ²-bench reste une option : l'agent et l'utilisateur simulé y sont deux LLM, ce qui est lent sur un processeur.

**Contribution open source, obligatoire.** Une pull request ou une issue publique et documentée, vers un outil d'agents : MCP, LangGraph, CrewAI, PydanticAI ou un banc d'essai. Un exemple reproductible, un test manquant ou une page corrigée comptent. L'acceptation par les mainteneurs n'est jamais exigée pour valider le track.

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| agent | B | `carte-du-domaine-agents` |
| benchmark | A | `lire-tau-bench` |
| baseline | A | `reference-du-track` |
| MCP (Model Context Protocol) | A | `mcp-sans-session` |
| scope | A | `autorisation-mcp` |
| A2A (Agent2Agent) | A | `mcp-ou-a2a` |
| délégation de droits (delegation) | B | `delegation-de-droits` |
| durable execution | A | `execution-durable` |
| compaction | B | `oubli-mesure` |
| framework | A | `cout-du-framework` |
| quality gate | A | `portes-de-qualite` |
| tenant | A | `cloisons-entre-clients` |
| audit trail | A | `journal-verifiable` |
| policy as code | A | `regles-hors-du-prompt` |

## Fil rouge et ancrage local

- **Situation** : À Casablanca, un éditeur vend un logiciel de gestion à des hôtels indépendants. Trois d'entre eux veulent des agents : l'un pour les réservations de groupe, l'autre pour les commandes de linge, le dernier pour les réponses aux avis. L'éditeur refuse de construire trois systèmes. Il veut une plateforme, et la garantie qu'aucun hôtel ne verra les données d'un autre.
- **Personnages** : Salma, responsable produit ; Youssef, chargé de la sécurité ; Ibrahima, directeur d'un des hôtels.
- **Données utilisées** : réservations, stocks et avis fictifs pour trois hôtels, générés par un script du dépôt ; aucune donnée de client réel.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| A-ex01 à ex03 | Lire le domaine | O1 | 2 | oui → GRILLE.md (notes de lecture) |
| A-ex04 à ex07 | MCP en profondeur | O2 | 3 | non |
| A-ex08 à ex11 | Des agents qui coopèrent | O3 | 3 | non |
| A-ex12 à ex15 | Le harness des tâches longues | O4 | 3 | non |
| A-ex16 à ex18 | Comparer les plateformes | O5 | 2 | oui → GRILLE.md (choix argumenté) |
| A-ex19 à ex22 | Évaluer en continu | O6 | 3 | non |
| A-ex23 à ex26 | Gouverner les agents | O7 | 3 | non |
| A-ex27 à ex29 | Contribuer et livrer | O8 | 3 | oui → GRILLE.md (contribution et cadrage) |
| A-ex30 | Exercice clé, le projet de spécialisation : une plateforme d'agents multi-clients avec isolation, audit et évaluation continue | O2 à O8 | 3 | oui → GRILLE.md (rapport, benchmark et oral) |

Le projet se valide comme un projet d'étape : tests et badge GitHub Actions au vert, contrôles de qualité, note d'au moins 14/20, examen oral avec l'IA réussi à 70 %. **Variante locale, suffisante pour valider** : trois clients fictifs, un petit modèle servi sur le PC et une file qui traite les tâches une par une. Les tests d'isolation, de reprise et de quota utilisent un faux modèle aux réponses enregistrées : ils sont rapides et reproductibles. Le vrai modèle sert à l'évaluation, sur un petit lot. La charge de cent clients est calculée, puis simulée avec le faux modèle ; le rapport dit ce que cette simulation ne prouve pas. Livrables : code, tests, `BENCHMARK.md`, `AUDIT.md`, `RUNBOOK.md`, `PAPER_NOTES.md` et la contribution. Le rapport et l'oral sont en anglais.

## Épreuve de niveau expert

**Épreuve** : après une mise à jour du modèle, un hôtel reçoit deux fois la même commande de linge. Un autre signale une phrase qui parle d'un client inconnu. Le taux de réussite moyen, lui, a monté. Trouver les deux causes avec le journal et les traces, puis décider : garder, corriger ou revenir en arrière.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La chaîne d'événements de chaque incident, avec les lignes du journal qui la prouvent |
| Comparer | L'ancienne et la nouvelle version sur les mêmes tâches, plusieurs essais, par client et non en moyenne |
| Choisir | Une décision écrite, avec le risque accepté et le seuil qui la ferait changer |
| Maintenir | Deux nouveaux tests qui échouent avant la correction, et l'alerte qui manquait |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Exécution durable, idempotence et compensation | établie dans les systèmes distribués, récente pour les agents | autonome, en local |
| MCP | adoption large, spécification qui change souvent | serveur local, version de la spécification notée |
| A2A | récente | deux agents locaux, étude de la spécification |
| Systèmes multi-agents | récente, gain variable selon la tâche | comparaison avec un agent seul, à budget égal |
| Utilisateur simulé par un LLM | récente, biais connus | petit lot, contrôle manuel d'un échantillon |
| Évaluation sur les grands bancs publics | coûteuse | petit lot en local, lecture critique des résultats publiés |

## Ressources matérielles

- **RAM maximale** : 6 Go avec un petit modèle local ; les tests avec le faux modèle demandent beaucoup moins
- **Téléchargements** : aucun modèle nouveau si celui du module 3.6 est gardé ; paquets Python des trois plateformes, taille à mesurer
- **Temps de calcul le plus long** : l'évaluation répétée avec le modèle local, probablement plusieurs heures sur 4 cœurs, à mesurer ; elle se lance la nuit et reprend après une coupure
- **Dépendances nouvelles** : LangGraph, CrewAI et PydanticAI, chacun dans son propre environnement virtuel. CrewAI demande un Python plus ancien que 3.14 (relevé le 26 décembre 2026) : son environnement virtuel utilise Python 3.13
- **API payante** : facultative, pour comparer un modèle plus fort sur le petit lot ; budget maximum à fixer et à dater avant publication. L'alternative locale gratuite couvre tout le track

## Point de contrôle sécurité et éthique

- Les tests qui essaient de traverser une cloison visent seulement ta propre plateforme, en local, avec des données fictives.
- Chaque agent a les droits les plus faibles possible, et une personne peut l'arrêter à tout moment.
- Une action irréversible (payer, envoyer, supprimer) demande un accord humain. Dans les tests, cet accord est simulé.
- Le journal d'audit garde les actions, pas les données personnelles en clair. Sa durée de conservation est écrite.
- La télémétrie de CrewAI est coupée avant le premier essai (`CREWAI_DISABLE_TELEMETRY=true`).
- Une faille trouvée dans un outil open source est signalée en privé à ses mainteneurs, avant toute publication.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Cours sur les agents (Hugging Face)](https://huggingface.co/learn/agents-course/fr/unit0/introduction) | français | cours | accès libre | Revoir les bases avant d'ouvrir le track. |
| [Spécification de MCP](https://modelcontextprotocol.io/specification/latest) | anglais | spécification | accès libre | La référence du chapitre 2, avec ses changements. |
| [Protocole A2A](https://a2a-protocol.org/latest/) | anglais | spécification | Apache 2.0 | Comment deux agents se confient un travail. |
| [Documentation de LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | anglais | documentation | accès libre | États enregistrés, interruption et reprise. |
| [Documentation de Pydantic AI](https://pydantic.dev/docs/ai/overview/) | anglais | documentation | accès libre | Des agents typés, faciles à tester. |
| [τ²-bench](https://github.com/sierra-research/tau2-bench) | anglais | dépôt | MIT | Un banc d'essai avec outils et utilisateur simulé. |
| [Un harness pour les agents qui travaillent longtemps (Anthropic)](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | anglais | article | accès libre | Un retour d'expérience sur les tâches longues. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM — sans objet (track validé par son projet)
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : la version de MCP au moment d'écrire le cours. Le 26 décembre 2026, la page « latest » mène à la version 2026-07-28, sans session. Le module 3.6 et la famille 9.2 sont à relire face à cette version.
- TODO(vérifier) : la prise en charge de l'extension des tâches par la bibliothèque Python de MCP. Relevé le 26 décembre 2026 : mcp 2.4.1 et a2a-sdk 1.4.1.
- TODO(vérifier) : comment installer Python 3.13 à côté de la version du cours, sous WSL et sur Mac, avec la taille du téléchargement.
- TODO(vérifier) : les licences, les versions et la taille installée de LangGraph, CrewAI et PydanticAI, et ce qui demande un compte.
- TODO(vérifier) : le taux de réussite d'un petit modèle local sur le lot de tâches. S'il est trop bas, les écarts ne se mesurent plus : prévoir des tâches plus simples.
- TODO(vérifier) : la durée de l'évaluation répétée sur la machine minimale, et le nombre d'essais nécessaire.
- TODO(vérifier) : le nombre de papiers exigé. Le programme dit « des papiers à lire », sans nombre ; six sont proposés.
- TODO(vérifier) : « délégation » a déjà un sens de programmation dans docs/glossaire.md ; y ajouter une seconde entrée, « délégation de droits ».
- TODO(vérifier) : la taille du track (8 chapitres, 61 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
