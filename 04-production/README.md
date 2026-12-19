---
id: "etape-4"
titre: "Étape 4 — Ingénierie de production et données"
ordre: 4
statut: brouillon
---

# Étape 4 — Ingénierie de production et données

**Objectif** : faire tourner une solution d'IA de façon fiable, mesurable et rentable chez de vrais utilisateurs.

**Matériel** : 8 Go de RAM. Déploiements sur des offres gratuites uniquement ; objectif de coût mensuel : 0 €.

## Modules

| Module | Dossier | Contenu | Exercice clé |
| --- | --- | --- | --- |
| 4.1 Travailler comme en entreprise | `01-travailler-en-entreprise/` | Kanban avec GitHub Issues et Projects, tickets, commits et pull requests propres, auto-revue, documentation en anglais, contribution open source | Découper le projet 4 en tickets, puis ouvrir une issue ou une pull request utile sur un projet open source |
| 4.2 Construire une API | `02-api/` | FastAPI, validation, authentification, async, streaming des réponses LLM | Exposer le modèle du projet 2 en API |
| 4.3 Conteneurs | `03-conteneurs/` | Docker, images légères, docker-compose, secrets et variables d'environnement | Lancer toute l'application en une commande |
| 4.4 Déploiement cloud | `04-deploiement-cloud/` | Render, Fly.io, Hugging Face Spaces, notions AWS / GCP / Azure, GPU à la demande, serverless | Déployer le même service sur 2 plateformes et comparer les coûts |
| 4.5 Pipelines de données | `05-pipelines-donnees/` | ETL et ELT, Prefect, Dagster ou Airflow, qualité des données, Parquet, DuckDB, Spark | Pipeline qui met à jour chaque nuit la base documentaire du RAG |
| 4.6 CI/CD et qualité | `06-ci-cd/` | GitHub Actions, tests, lint, évaluations LLM dans la CI, DVC | Pipeline qui bloque un déploiement si le score d'évaluation baisse |
| 4.7 Observabilité | `07-observabilite/` | Logs, métriques, traces, Langfuse ou équivalent, dérive des données, alertes | Tableau de bord : latence, erreurs, coût par jour |
| 4.8 Performance et coûts | `08-performance-couts/` | Cache, batching, routage entre modèles, limites de débit, mode dégradé, hors ligne et faible bande passante | Diviser par 2 le coût par requête sans perte de qualité |
| 4.9 Architecture de systèmes d'IA | `09-architecture/` | System design appliqué à l'IA : files de tâches, bases de données, montée en charge, compromis | Dossier d'architecture d'un système pour 100 000 utilisateurs |
| 4.10 Systèmes distribués pour l'IA | `10-systemes-distribues/` | Files et streams (Kafka, RabbitMQ, Redis Streams, exactly-once) ; cohérence (CAP, ACID et BASE, cohérence éventuelle, notions de CRDT) ; consensus (Raft, notions de Paxos) ; partitionnement (sharding, consistent hashing, hotspots) ; idempotence (clés, déduplication, retry avec backoff exponentiel) ; capacity planning (loi de Little L = λ × W, modélisation de files) ; observabilité distribuée (OpenTelemetry, corrélation des logs, métriques RED et USE) | TP 4.10 : API idempotente, Raft simplifié et capacity planning |
| 4.11 Inférence à grande échelle : mathématiques de capacité | `11-capacite-inference/` | Cache KV (formule, taille par token, effet du contexte, du modèle et de la précision) ; prefill et decode, batching continu, chunked prefill ; throughput ; latence (TTFT, TPOT, P50/P95/P99) ; dimensionnement (combien de GPU pour N requêtes par seconde avec TTFT < 2 s et TPOT < 100 ms) ; coût par million de tokens, par requête et par utilisateur, élasticité ; optimisations (prefix caching, décodage spéculatif, routage MoE, ordonnancement des batchs) | TP 4.11 : dimensionner un service LLM pour 100 000 utilisateurs |
| 4.12 Performance engineering à l'échelle | `12-performance-echelle/` | Mesurer un serveur LLM comme vLLM sous charge concurrente ; trouver le goulot (calcul GPU, bande passante mémoire, ordonnancement CPU) ; régler le batching (taille, batching continu, chunked prefill) et le cache KV (prefix caching, cache quantifié) ; routage entre modèles selon la tâche ; rigueur de mesure (warm-up, intervalles de confiance, charge réaliste et adverse) | TP 4.12 : mesurer et optimiser un serveur LLM |

## Projet 4 — Mise en production du projet 3 (`projet/`)

> La version 2.0 du programme (18 décembre 2026) renforce ce projet : la liste complète des livrables et des critères est dans [docs/programme.md](../docs/programme.md).

Ton assistant du projet 3 devient un vrai service : API conteneurisée, déployée sur une offre gratuite, alimentée par un pipeline de données, avec CI/CD, évaluations automatiques, monitoring et budget maîtrisé.

- **Critères** : URL publique stable, temps de réponse et coût mensuel documentés (objectif : 0 €), procédure de retour arrière testée, travail organisé en tickets visibles sur GitHub.
- **Point de contrôle sécurité et éthique** : gestion des secrets, authentification de l'API, journalisation sans données personnelles, localisation des données conforme à la loi.

## Consolidation 2 (après cette étape)

Tu proposes une contribution open source majeure, documentée dans `contributions/`. Utilise aussi cette pause pour terminer un projet en retard ou revoir les étapes 3 et 4.

## Anglais

Rapports de projet en anglais. Examen oral avec l'IA à moitié en anglais.

## État

Les fiches des modules 4.1 à 4.12 sont écrites (`fiche.md`, statut brouillon, à valider par le mainteneur) : objectifs, chapitres et leçons. Aucun cours n'est encore rédigé. La plateforme affiche chaque fiche sur `/modules/<slug>`.
