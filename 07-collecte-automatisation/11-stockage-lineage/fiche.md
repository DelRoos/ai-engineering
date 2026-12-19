---
id: "7.11"
titre: "Stockage, lineage et versionnage"
parcours: "07-collecte-automatisation"
promesse: "Ranger des millions de lignes collectées, garder leurs versions, et retrouver d'où vient chacune d'elles."
question_saut: "Tu sais déjà retrouver la page, la date et la version du code à l'origine d'une ligne de données ?"
qcm: true
prerequis: ["4.5", "7.2"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.11 — Stockage, lineage et versionnage

## Extrait du programme

- **Contenu** : Stockage objet (S3, GCS, MinIO), formats (Parquet, ORC, Avro), formats de table (Delta Lake, Iceberg, Hudi), versionnage (DVC, LakeFS, Git LFS), lineage (OpenLineage, Marquez, DataHub), évolution de schéma, compaction, requêtes (DuckDB, Trino), chiffrement et accès
- **Exercice clé** : TP 7.11 : répondre à « d'où vient cette donnée ? » en moins de 10 secondes

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Choisir un stockage et un format de fichier adaptés à une collecte. | ex01 à ex03, qcm |
| O2 | Expliquer ce qu'un format de table ajoute à des fichiers Parquet. | ex04 à ex06, qcm |
| O3 | Versionner un jeu de données et revenir à un état passé. | ex07 à ex09, exercice clé (ex18), qcm |
| O4 | Retrouver la source, la date et le traitement de chaque ligne. | ex10 à ex13, exercice clé (ex18), qcm |
| O5 | Faire évoluer un schéma, compacter les fichiers et protéger les accès. | ex14 à ex17, exercice clé (ex18), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Où et comment ranger | 3 |
| 2 | Les formats de table | 3 |
| 3 | Versionner les données | 3 |
| 4 | L'origine de chaque donnée | 4 |
| 5 | Faire vivre le stockage | 5 |

## Notions, dans l'ordre

Le module 4.5 a montré les pipelines et le module 7.2 l'historique d'un site. Ici, on apprend à ranger une collecte qui dure des mois : où poser les fichiers, sous quel format, avec quelles versions, quelle origine et quelles règles d'accès.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `stockage-objet` | Le stockage objet : des clés et des fichiers, sans vrais dossiers | O1 |
| 1 | `s3-gcs-minio` | S3, GCS, MinIO : une même idée, en ligne ou sur son PC | O1 |
| 1 | `parquet-colonnes` | Parquet : ranger par colonnes pour lire moins | O1 |
| 1 | `orc-avro` | ORC et Avro : quand les préférer | O1 |
| 1 | `partitionner-fichiers` | Découper par date et par site : ni trop, ni trop peu | O1 |
| 1 | `brut-propre-publie` | Trois étages : le brut, le propre, le publié | O1 |
| 2 | `limites-dossier-parquet` | Ce qui casse avec un simple dossier de fichiers Parquet | O2 |
| 2 | `transactions-sur-fichiers` | Des transactions sur des fichiers : le journal des versions | O2 |
| 2 | `iceberg-delta-hudi` | Iceberg, Delta Lake, Hudi : ce qui les distingue | O2 |
| 2 | `voyage-dans-le-temps` | Relire la table telle qu'elle était mardi dernier | O2 |
| 2 | `choisir-sans-surequiper` | Petit volume : quand Parquet et DuckDB suffisent | O2 |
| 3 | `pourquoi-versionner-donnees` | Pourquoi Git seul ne suffit pas pour les données | O3 |
| 3 | `dvc-donnees` | DVC : relier une version du code à une version des données | O3 |
| 3 | `git-lfs` | Git LFS : simple, mais avec des limites | O3 |
| 3 | `lakefs-branches` | LakeFS : des branches pour un lac de données | O3 |
| 3 | `nommer-une-version` | Nommer, publier et retirer une version | O3 |
| 4 | `colonnes-provenance` | Les colonnes de provenance : URL, date, empreinte, version du code, lot | O4 |
| 4 | `lineage-openlineage` | OpenLineage : décrire les traitements et les jeux de données | O4 |
| 4 | `marquez-datahub` | Marquez et DataHub : voir le lineage et chercher un jeu | O4 |
| 4 | `analyse-impact` | Une source est fausse : trouver tout ce qu'elle a touché | O4 |
| 4 | `droit-a-effacement` | Effacer une donnée partout où elle a été copiée | O4 |
| 5 | `evolution-schema-stockage` | Ajouter, renommer, supprimer une colonne sans casser les lecteurs | O5 |
| 5 | `migration-reversible` | Une migration qu'on peut annuler | O5 |
| 5 | `compaction` | La compaction : trop de petits fichiers ralentit tout | O5 |
| 5 | `interroger-duckdb-trino` | Interroger avec DuckDB, et quand passer à Trino, Spark ou Athena | O5 |
| 5 | `chiffrement-acces` | Chiffrer, donner le moins d'accès possible, garder les journaux | O5 |
| 5 | `conservation-suppression` | Décider combien de temps garder, et supprimer vraiment | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| stockage objet (object storage) | B | `stockage-objet` |
| Parquet | A | `parquet-colonnes` |
| format de table (table format) | B | `transactions-sur-fichiers` |
| lineage | A | `lineage-openlineage` |
| provenance | B | `colonnes-provenance` |
| compaction | B | `compaction` |
| schéma (schema) | B | `evolution-schema-stockage` |

## Fil rouge et ancrage local

- **Situation** : Un comparateur de prix de Pointe-Noire affiche un téléphone à 1 500 FCFA. Le client est furieux, et personne ne sait d'où vient ce prix. Tu reconstruis le stockage pour que la réponse tienne en une requête.
- **Personnages** : Prince, fondateur du comparateur ; Mireille, analyste.
- **Données utilisées** : 10 000 produits fictifs suivis pendant 30 jours simulés, en FCFA, avec un changement de schéma au quinzième jour.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.11-ex01 à ex03 | Où et comment ranger | O1 | 1 | non |
| 7.11-ex04 à ex06 | Les formats de table | O2 | 2 | non |
| 7.11-ex07 à ex09 | Versionner les données | O3 | 2 | non |
| 7.11-ex10 à ex13 | L'origine de chaque donnée | O4 | 3 | non |
| 7.11-ex14 à ex17 | Faire vivre le stockage | O5 | 3 | non |
| 7.11-ex18 | Exercice clé : répondre à « d'où vient cette donnée ? » en moins de 10 secondes | O3, O4, O5 | 3 | oui → GRILLE.md (README et procédure de migration) |

L'exercice clé est le TP 7.11 du programme. DVC est l'outil par défaut ; LakeFS et les catalogues complets sont étudiés, sans installation obligatoire.

## Épreuve de niveau expert

**Épreuve** : un parseur fautif a écrit des prix faux pendant trois jours. Trouver les lignes touchées et les jeux qui en dépendent, corriger sans perdre l'historique, puis décider si un format de table se justifie à ce volume.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi le lineage entre jeux de données ne suffit pas à retrouver une ligne |
| Diagnostiquer | Toutes les lignes et tous les fichiers touchés par la version fautive |
| Choisir | Parquet simple ou format de table, selon le volume et le nombre d'écrivains |
| Implémenter | La correction, la migration et le retour arrière, prouvés par des tests |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Parquet et DuckDB | établie | autonome, en local |
| DVC et colonnes de provenance | établie | autonome, en local |
| Iceberg et Delta Lake | établie | petite table locale |
| LakeFS, DataHub, Trino | établie, lourde sur 8 Go | lecture et démonstration documentée |

## Ressources matérielles

- **RAM maximale** : environ 3 Go ; DataHub et Trino ne sont pas lancés sur la machine minimale
- **Téléchargements** : bibliothèques et image MinIO ou équivalent, quelques centaines de Mo, une seule fois
- **Temps de calcul le plus long** : à mesurer à l'étape 2
- **Dépendances nouvelles** : duckdb, pyarrow, dvc, deltalake ou pyiceberg
- **API payante** : aucune ; S3, GCS et Athena sont décrits, jamais exigés

## Point de contrôle sécurité et éthique

- Une donnée personnelle copiée dans dix versions doit pouvoir être effacée dans les dix : le cours montre comment.
- Les clés d'accès au stockage restent hors du dépôt ; chaque programme a le minimum de droits.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [DVC, la documentation](https://dvc.org/doc) | anglais | documentation | accès libre | Relier code et données. |
| [DuckDB et Parquet](https://duckdb.org/docs/stable/data/parquet/overview) | anglais | documentation | accès libre | Interroger des fichiers sans serveur. |
| [Apache Iceberg](https://iceberg.apache.org/docs/latest/) | anglais | documentation | accès libre | Un format de table ouvert. |
| [Delta Lake](https://delta.io/) | anglais | documentation | accès libre | L'autre grand format de table. |
| [OpenLineage](https://openlineage.io/docs/) | anglais | norme ouverte | accès libre | Décrire l'origine des jeux de données. |
| [LakeFS](https://docs.lakefs.io/) | anglais | documentation | accès libre | Des branches pour les données. |
| [Apache Parquet](https://parquet.apache.org/docs/) | anglais | documentation | accès libre | Comprendre le format de l'intérieur. |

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

- TODO(vérifier) : la licence et la disponibilité des images MinIO au moment d'écrire le cours ; prévoir une alternative locale compatible S3.
- TODO(vérifier) : la différence exacte entre les trois formats de table, à dater : ils évoluent vite.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
