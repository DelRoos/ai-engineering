---
id: "7.17"
titre: "Collecter pour l'IA : corpus d'entraînement"
parcours: "07-collecte-automatisation"
promesse: "Construire un corpus d'entraînement propre, légal et documenté, puis mesurer ce qu'il apporte à un modèle."
question_saut: "Tu sais déjà construire un corpus d'entraînement, justifier ses licences et mesurer son effet sur un modèle ?"
qcm: true
prerequis: ["3.7", "3.9", "7.10", "7.15"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.17 — Collecter pour l'IA : corpus d'entraînement

## Extrait du programme

- **Contenu** : Common Crawl, FineWeb, Dolma, RedPajama et The Pile (composition et licences), datasheets, filtrage, dédoublonnage, décontamination, données synthétiques et model collapse, empoisonnement, droit d'auteur et refus, langues peu dotées, évaluation d'un corpus
- **Exercice clé** : TP 7.17 : un corpus juridique francophone documenté et évalué

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Comparer les grands corpus ouverts : composition, filtrage et limites. | ex01 à ex03, qcm |
| O2 | Vérifier les droits d'un corpus et écrire sa datasheet. | ex04 à ex07, exercice clé (ex19), qcm |
| O3 | Construire une chaîne de filtrage et mesurer ce qu'elle retire. | ex08 à ex11, exercice clé (ex19), qcm |
| O4 | Repérer les données synthétiques et empoisonnées, et limiter leur effet. | ex12 à ex14, qcm |
| O5 | Mesurer l'effet d'un corpus sur un modèle, avec un intervalle de confiance. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Lire les grands corpus | 3 |
| 2 | Le droit et la documentation | 4 |
| 3 | Filtrer et nettoyer | 4 |
| 4 | Les risques du corpus | 3 |
| 5 | Prouver la valeur du corpus | 5 |

## Notions, dans l'ordre

Le module 7.3 a ouvert Common Crawl, le module 7.10 a dédoublonné et le module 7.15 a mesuré la qualité. Ici, on assemble le tout pour un modèle de langue : sources, droits, filtrage, risques, puis preuve par la mesure.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `donnee-fait-le-modele` | Pourquoi la donnée compte autant que le modèle | O1 |
| 1 | `common-crawl-matiere` | Common Crawl : une matière première, pas un corpus prêt | O1 |
| 1 | `fineweb-dolma` | FineWeb et Dolma : des recettes publiées, à lire pas à pas | O1 |
| 1 | `pile-redpajama` | The Pile et RedPajama : ce qu'ils ont appris, et leurs problèmes de droits | O1 |
| 1 | `langues-absentes` | Les langues absentes : compter ce qui manque | O1 |
| 2 | `licences-d-un-corpus` | La licence du corpus n'est pas celle des textes | O2 |
| 2 | `droit-auteur-entrainement` | Droit d'auteur et entraînement : ce que disent les décisions récentes | O2 |
| 2 | `refus-opt-out` | Respecter un refus : robots.txt, signaux et registres | O2 |
| 2 | `donnees-personnelles-corpus` | Trouver et retirer les données personnelles | O2 |
| 2 | `datasheet-corpus` | La datasheet : origine, choix, limites, contact | O2 |
| 3 | `detecter-la-langue` | Détecter la langue, et se tromper sur les langues peu dotées | O3 |
| 3 | `filtres-simples` | Les filtres simples : longueur, répétitions, menus | O3 |
| 3 | `filtre-appris` | Le filtre appris : un petit modèle qui note la qualité | O3 |
| 3 | `biais-du-filtrage` | Ce que le filtrage efface : dialectes, voix, sujets | O3 |
| 3 | `dedoublonner-corpus` | Dédoublonner un corpus : documents, paragraphes, phrases | O3 |
| 3 | `decontamination` | La décontamination : retirer les questions des tests | O3 |
| 4 | `synthetique-utile` | Les données synthétiques : quand elles aident | O4 |
| 4 | `model-collapse` | Le model collapse : un modèle nourri de ses propres textes | O4 |
| 4 | `web-rempli-d-ia` | Collecter un web déjà rempli de textes générés | O4 |
| 4 | `empoisonnement-corpus` | L'empoisonnement : peu de pages peuvent suffire | O4 |
| 4 | `proteger-chaine-corpus` | Se protéger : empreintes, sources connues, versions figées | O4 |
| 5 | `perplexite-mesure` | La perplexité : ce qu'elle mesure, ce qu'elle cache | O5 |
| 5 | `jeu-de-test-separe` | Un jeu de test séparé, par source et par date | O5 |
| 5 | `entrainer-petit-modele` | Entraîner un très petit modèle pour comparer deux corpus | O5 |
| 5 | `ablation-filtres` | L'ablation : quel filtre apporte vraiment quelque chose | O5 |
| 5 | `resultat-negatif` | Publier un résultat faible ou négatif | O5 |
| 5 | `publier-un-corpus` | Publier : format, versions, procédure de retrait | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| corpus | B | `common-crawl-matiere` |
| opt-out | A | `refus-opt-out` |
| datasheet | A | `datasheet-corpus` |
| décontamination (decontamination) | B | `decontamination` |
| model collapse | A | `model-collapse` |
| data poisoning | A | `empoisonnement-corpus` |
| perplexité (perplexity) | B | `perplexite-mesure` |
| ablation | B | `ablation-filtres` |

## Fil rouge et ancrage local

- **Situation** : Une équipe d'Antananarivo veut un assistant qui explique les textes de loi en français simple. Les modèles connaissent mal les textes africains. Tu construis un corpus à partir de journaux officiels, et tu dois prouver que chaque texte peut être utilisé.
- **Personnages** : Voahirana, juriste ; Tiana, ingénieur en données.
- **Données utilisées** : textes officiels dont la réutilisation est permise, vérifiée source par source ; un extrait est fourni dans le dépôt.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.17-ex01 à ex03 | Lire les grands corpus | O1 | 1 | non |
| 7.17-ex04 à ex07 | Le droit et la documentation | O2 | 2 | non |
| 7.17-ex08 à ex11 | Filtrer et nettoyer | O3 | 2 | non |
| 7.17-ex12 à ex14 | Les risques du corpus | O4 | 2 | non |
| 7.17-ex15 à ex18 | Prouver la valeur du corpus | O5 | 3 | non |
| 7.17-ex19 | Exercice clé : un corpus juridique francophone documenté et évalué | O2, O3, O5 | 3 | oui → GRILLE.md (datasheet, analyse des licences et rapport) |

L'exercice clé est le TP 7.17 du programme : 100 000 passages, une datasheet et une comparaison de perplexité. Un gain inférieur à 10 %, bien expliqué, est accepté.

## Épreuve de niveau expert

**Épreuve** : un corpus filtré donne un modèle meilleur sur le test général, mais moins bon sur les textes de deux pays. Trouver ce que le filtrage a retiré, le corriger, puis mesurer de nouveau par pays.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi un filtre de qualité peut effacer une façon d'écrire |
| Diagnostiquer | Les passages retirés à tort, comptés par pays et par filtre |
| Choisir | Un filtrage qui équilibre qualité globale et couverture |
| Implémenter | Deux modèles comparés, avec intervalle de confiance et datasheet à jour |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Filtrage, dédoublonnage et décontamination | établie | autonome, en local sur un extrait |
| Datasheets | établie en recherche, adoption inégale | rédaction guidée |
| Entraînement d'un modèle de comparaison | coûteuse à grande échelle | très petit modèle sur processeur, ou Colab en option |
| Détection de textes générés | peu fiable | expérience qui montre ses erreurs |

## Ressources matérielles

- **RAM maximale** : 6 Go pendant l'entraînement du petit modèle
- **Téléchargements** : un extrait de corpus et un très petit modèle, environ 1 Go au plus, une seule fois
- **Temps de calcul le plus long** : plusieurs heures possibles sur processeur, à mesurer ; Colab ou Kaggle en option
- **Dépendances nouvelles** : datatrove ou équivalent, transformers, PyTorch en version CPU
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un texte accessible n'est pas un texte libre : sans droit établi, la source est écartée.
- Les décisions de justice peuvent nommer des personnes : on retire les données personnelles avant tout usage.
- L'empoisonnement se simule sur son propre petit corpus, jamais sur un site ou un jeu public.
- Le corpus est un outil d'étude : l'assistant qui l'utilise ne remplace pas un juriste.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Common Crawl, pour commencer](https://commoncrawl.org/get-started) | anglais | documentation | accès libre | Lire la matière première. |
| [FineWeb, l'article](https://arxiv.org/abs/2406.17557) | anglais | article | accès libre | Une recette de filtrage expliquée et mesurée. |
| [datatrove](https://github.com/huggingface/datatrove) | anglais | dépôt | licence du dépôt | L'outil de traitement de FineWeb. |
| [Dolma](https://github.com/allenai/dolma) | anglais | dépôt | licence du dépôt | Un corpus ouvert et ses outils. |
| [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) | anglais | article | accès libre | Les questions d'une bonne datasheet. |
| [Masakhane](https://www.masakhane.io/) | anglais | communauté | accès libre | Des données et des travaux sur les langues africaines. |
| [Le model collapse](https://arxiv.org/abs/2305.17493) | anglais | article | accès libre | Ce qui arrive quand un modèle apprend de textes générés. |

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

- TODO(vérifier) : les sources juridiques africaines francophones réellement réutilisables, pays par pays, avec leurs conditions.
- TODO(vérifier) : le statut actuel de The Pile et de RedPajama : parties retirées, licences, disponibilité.
- TODO(vérifier) : la faisabilité de l'entraînement de comparaison sur un PC de 8 Go.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
