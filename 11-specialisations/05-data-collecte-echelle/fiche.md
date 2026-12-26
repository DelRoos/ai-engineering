---
id: "E"
titre: "Data et collecte à l'échelle"
parcours: "11-specialisations"
promesse: "Concevoir une chaîne qui produit un corpus de dix millions de documents, prouver sa qualité et ses droits, et chiffrer son coût avant de la lancer."
question_saut: "Tu sais déjà dédoublonner un corpus trop gros pour ta mémoire, prouver la licence de chaque document et prévoir le coût de dix millions ?"
qcm: false
prerequis: ["4.5", "4.10", "7.3"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du track E — Data et collecte à l'échelle

## Extrait du programme

- **Contenu** : Collecte à grande échelle (section 7), dédoublonnage, curation, qualité, licences, pipelines distribués, DataOps
- **Exercice clé** : Pipeline de collecte conçu pour 10 millions de documents, avec qualité, licences et coût documentés

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Expliquer six papiers sur les données et fixer une cible chiffrée. | ex01 à ex03 : `PAPER_NOTES.md` et cible écrite |
| O2 | Planifier l'acquisition de millions de documents en réutilisant l'existant. | ex04 à ex07, projet (ex30) |
| O3 | Écrire un traitement distribué et expliquer ses lenteurs. | ex08 à ex11, projet (ex30) |
| O4 | Dédoublonner un corpus plus grand que la mémoire et estimer l'erreur. | ex12 à ex15, projet (ex30) |
| O5 | Choisir une curation par une expérience à budget fixé. | ex16 à ex18, projet (ex30) : rapport d'expérience |
| O6 | Prouver la qualité et les droits, document par document. | ex19 à ex22, projet (ex30) : registre des droits |
| O7 | Exploiter un pipeline de données comme un logiciel. | ex23 à ex26, projet (ex30) |
| O8 | Extrapoler à dix millions de documents, contribuer et défendre le projet. | ex27 à ex29, projet (ex30), examen oral, `contributions/` |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Lire le domaine et fixer la cible | 3 |
| 2 | Acquérir des millions de documents | 4 |
| 3 | Les pipelines distribués | 4 |
| 4 | Dédoublonner plus grand que la mémoire | 4 |
| 5 | La curation par l'expérience | 3 |
| 6 | Qualité et licences, document par document | 4 |
| 7 | DataOps | 4 |
| 8 | Extrapoler, contribuer et livrer | 4 |

**Ordre conseillé.** Le track s'ouvre après l'étape 4. Trois prérequis suffisent pour commencer : les pipelines (4.5), les systèmes distribués (4.10) et la collecte à grande échelle (7.3, avec ce qu'il demande : 7.1 et 7.2). Les autres modules de la section 7 ne sont pas obligatoires, mais rendent le track bien plus facile. Le chapitre qui s'en sert rappelle l'essentiel.

- **Avant le chapitre 2** : 7.7, 7.9. Les règles d'une collecte, puis la collecte à plusieurs workers.
- **Avant le chapitre 4** : 7.10. Les empreintes, MinHash et LSH, étudiés en détail.
- **Avant les chapitres 5 et 6** : 7.15, 7.17. Les contrats de données et la construction d'un corpus.
- **Avant le chapitre 7** : 7.11. Le versionnage et le lineage.
- **Avant le chapitre 8** : 7.12. Le modèle de coût.

Si tu as déjà fait la section 7, fais tous les chapitres, mais passe vite sur ce que tu connais. Les chapitres 3, 4 et 7 apportent le plus de nouveau.

## Notions, dans l'ordre

La section 7 a tout étudié pièce par pièce : la file partagée (7.9), les empreintes (7.10), le stockage (7.11), le coût (7.12), les contrats (7.15), le corpus (7.17). Le module 4.5 a présenté Spark en quelques notions. 7.17 a déjà comparé deux corpus avec un petit modèle ; ici, on ajoute l'annotation par un LLM, le dosage des sources et le calcul à budget fixé. Le track assemble ces pièces à une échelle où elles changent de nature : les données ne tiennent plus en mémoire, une étape lente bloque tout, une erreur rare touche dix mille documents. On ajoute le traitement distribué, la curation par l'expérience, la preuve des droits en masse et le DataOps.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `dix-millions-en-chiffres` | Dix millions de documents : octets, heures, erreurs attendues | O1 |
| 1 | `lire-fineweb2` | Lire FineWeb2 : une chaîne adaptée à chaque langue | O1 |
| 1 | `lire-datacomp-lm` | Lire DataComp-LM : même modèle, données différentes | O1 |
| 1 | `lire-deduplication` | Lire « Deduplicating Training Data » : l'effet mesuré des doublons | O1 |
| 1 | `lire-data-provenance` | Lire l'audit Data Provenance : des licences souvent mal indiquées | O1 |
| 1 | `cible-et-refus` | Écrire la cible : usage, langues, qualité, et ce qu'on refuse | O1 |
| 1 | `reference-du-pipeline` | Construire la version simple que tout le track devra battre | O1 |
| 2 | `reutiliser-avant-de-collecter` | Réutiliser avant de collecter : archives, exports, dépôts ouverts | O2 |
| 2 | `index-avant-archive` | Interroger l'index de Common Crawl avant de télécharger une archive | O2 |
| 2 | `echantillon-par-source` | Tirer un échantillon par source pour décider si elle vaut le coût | O2 |
| 2 | `manifeste-des-documents` | Le manifeste : une ligne par document, de la découverte au rejet | O2 |
| 2 | `vagues-de-collecte` | Collecter par vagues, et décider entre deux vagues | O2 |
| 2 | `duree-imposee-par-les-sites` | Quand la politesse fixe la durée du projet | O2 |
| 2 | `documents-lourds` | PDF et scans : séparer ce qui coûte cent fois plus cher | O2 |
| 3 | `plan-d-execution` | Lire un plan d'exécution : étapes, tâches, partitions | O3 |
| 3 | `shuffle` | Le shuffle : quand les données changent de machine | O3 |
| 3 | `partition-trop-grosse` | La partition géante qui retarde tout : repérer et couper | O3 |
| 3 | `plus-grand-que-la-memoire` | Traiter plus grand que la mémoire : flux, lots, écriture sur disque | O3 |
| 3 | `reprise-par-partition` | Reprendre une partition, pas tout le traitement | O3 |
| 3 | `spark-ray-datatrove` | Spark, Ray Data ou datatrove : trois façons de partager le travail | O3 |
| 3 | `une-machine-suffit` | Quand DuckDB sur une machine gagne | O3 |
| 3 | `acceleration-reelle` | Mesurer l'accélération, et trouver la part qui ne se partage pas | O3 |
| 4 | `empreintes-par-lots` | Calculer les empreintes par lots et ne garder qu'elles | O4 |
| 4 | `lsh-en-jointure` | LSH écrit comme une jointure entre bandes | O4 |
| 4 | `groupes-connexes` | Des paires aux groupes : les composantes connexes, en plusieurs passages | O4 |
| 4 | `chaines-de-ressemblance` | A ressemble à B, B à C : éviter les groupes géants | O4 |
| 4 | `passages-repetes` | Le passage répété dans un million de pages : mentions et modèles | O4 |
| 4 | `nouveau-lot-ancien-corpus` | Comparer un nouveau lot au corpus existant sans tout refaire | O4 |
| 4 | `estimer-sans-tout-annoter` | Estimer précision et rappel avec un échantillon par niveau de ressemblance | O4 |
| 5 | `utilite-avant-proprete` | Utile avant propre : la curation dépend de l'usage | O5 |
| 5 | `annoter-puis-distiller` | Un LLM annote mille documents, un petit classifieur juge les autres | O5 |
| 5 | `seuil-de-curation` | Choisir un seuil : ce qu'on gagne, ce qu'on perd | O5 |
| 5 | `melanger-les-sources` | Mélanger les sources : le dosage change le modèle | O5 |
| 5 | `langues-minoritaires` | Protéger les langues minoritaires d'un filtre pensé pour l'anglais | O5 |
| 5 | `experience-a-budget-fixe` | Même modèle, même calcul, deux corpus : l'expérience honnête | O5 |
| 5 | `journal-de-curation` | Le journal de curation : chaque règle, son effet, sa raison | O5 |
| 6 | `fiche-de-score-source` | Une fiche de score par source, plutôt qu'une moyenne générale | O6 |
| 6 | `controle-par-echantillon` | Combien de documents vérifier pour accepter un lot | O6 |
| 6 | `licence-par-document` | Trouver la licence de chaque document, et dire comment on l'a trouvée | O6 |
| 6 | `licences-incompatibles` | Deux licences dans un même corpus : ce qui se mélange, ce qui se sépare | O6 |
| 6 | `registre-des-droits` | Le registre des droits : preuve, date, décision | O6 |
| 6 | `retrait-dans-toutes-les-versions` | Une demande de retrait : la suivre dans toutes les versions | O6 |
| 6 | `donnees-personnelles-en-masse` | Données personnelles : une erreur rare fois dix millions | O6 |
| 7 | `donnees-comme-produit` | Un jeu de données est un produit : utilisateurs, promesse, responsable | O7 |
| 7 | `environnements-de-donnees` | Essayer sur une copie : développement, préproduction, production | O7 |
| 7 | `ci-du-pipeline` | La CI d'un pipeline : petit jeu, cas tordus, sortie attendue | O7 |
| 7 | `promouvoir-une-version` | Promouvoir une version du corpus, ou revenir à la précédente | O7 |
| 7 | `promesse-de-fraicheur` | Une promesse de fraîcheur, mesurée chaque jour | O7 |
| 7 | `incident-de-donnees` | L'incident de données : arrêter, prévenir, réparer, rejouer | O7 |
| 7 | `cout-par-version` | Le coût de chaque version : calcul, stockage, temps humain | O7 |
| 7 | `retirer-un-pipeline` | Retirer une étape ou un jeu devenu inutile | O7 |
| 8 | `trois-tailles` | Mesurer à trois tailles avant d'extrapoler | O8 |
| 8 | `ce-qui-ne-grandit-pas-droit` | Ce qui ne grandit pas en ligne droite : shuffle, groupes, petits fichiers | O8 |
| 8 | `devis-dix-millions` | Le devis pour dix millions : fourchette, hypothèses, date des prix | O8 |
| 8 | `battre-la-reference-donnees` | Battre la référence à budget égal, et publier la mesure | O8 |
| 8 | `contribuer-outil-de-donnees` | Contribuer à un outil de données : règle, langue, test ou documentation | O8 |
| 8 | `publier-ou-garder` | Publier le corpus, seulement la recette, ou rien | O8 |
| 8 | `defendre-le-corpus` | Défendre ses choix à l'oral, en anglais | O8 |

**Papiers à lire** (chapitre 1, puis au fil du track) : [FineWeb2](https://arxiv.org/abs/2506.20920), [DataComp-LM](https://arxiv.org/abs/2406.11794), [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499), [A Pretrainer's Guide to Training Data](https://arxiv.org/abs/2305.13169), [Data Provenance Initiative](https://arxiv.org/abs/2310.16787) et [Dolma](https://arxiv.org/abs/2402.00159). FineWeb et la datasheet sont étudiés au module 7.17.

**Benchmarks à battre** (chapitre 8). La cible est ta propre référence du chapitre 1, à budget égal : mêmes documents, même machine, même temps de calcul. Chaque comparaison donne ses intervalles de confiance et un test de significativité, comme dans tout projet d'étape.

- **Débit et mémoire** : la référence est le pipeline simple du chapitre 1. Cible : plus de documents par heure, sans dépasser la mémoire fixée.
- **Dédoublonnage** : la référence est MinHash avec des réglages par défaut. Cible : un meilleur rappel à précision égale, avec intervalles de confiance.
- **Curation** : la référence est le corpus sans curation. Cible : un gain sur un petit modèle, ou un résultat négatif expliqué.
- **Extrapolation** : la référence est la prédiction écrite avant la mesure. Cible : une erreur de 20 % au plus à la plus grande taille testée.

**Contribution open source, obligatoire.** Une pull request ou une issue publique et documentée, vers un outil de données : datatrove, Dolma, Scrapy, Pandera ou un autre. Une règle pour une langue africaine, un test manquant ou une page corrigée comptent. L'acceptation par les mainteneurs n'est jamais exigée pour valider le track. La preuve M.2 de la section 7 peut servir ici aussi.

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| pipeline | A | `reference-du-pipeline` |
| baseline | A | `reference-du-pipeline` |
| dump | A | `reutiliser-avant-de-collecter` |
| manifeste (manifest) | B | `manifeste-des-documents` |
| partition de données (partition) | B | `plan-d-execution` |
| shuffle | A | `shuffle` |
| data skew | A | `partition-trop-grosse` |
| composante connexe (connected component) | B | `groupes-connexes` |
| boilerplate | A | `passages-repetes` |
| curation | B | `utilite-avant-proprete` |
| provenance | B | `registre-des-droits` |
| DataOps | A | `donnees-comme-produit` |
| data product | A | `donnees-comme-produit` |

## Fil rouge et ancrage local

- **Situation** : À Nouakchott, un centre de documentation rassemble ce qui s'écrit sur la pêche et le littoral d'Afrique de l'Ouest : études, rapports, textes officiels, presse sous licence ouverte. Il veut un corpus en français, en arabe et en anglais, conçu pour dix millions de documents. Un bailleur demande trois choses avant de financer : la qualité, les droits et le coût.
- **Personnages** : Mariem, directrice du centre ; Cheikh, documentaliste ; Oumou, ingénieure en données.
- **Données utilisées** : un échantillon de documents réels sous licence ouverte, vérifiée source par source, et un générateur de documents fictifs pour les tests de charge. Source, taille et licence à confirmer avant le cours.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| E-ex01 à ex03 | Lire le domaine et fixer la cible | O1 | 2 | oui → GRILLE.md (notes de lecture et cible) |
| E-ex04 à ex07 | Acquérir des millions de documents | O2 | 2 | non |
| E-ex08 à ex11 | Les pipelines distribués | O3 | 3 | non |
| E-ex12 à ex15 | Dédoublonner plus grand que la mémoire | O4 | 3 | non |
| E-ex16 à ex18 | La curation par l'expérience | O5 | 3 | oui → GRILLE.md (rapport d'expérience) |
| E-ex19 à ex22 | Qualité et licences, document par document | O6 | 3 | non |
| E-ex23 à ex26 | DataOps | O7 | 2 | non |
| E-ex27 à ex29 | Extrapoler, contribuer et livrer | O8 | 3 | oui → GRILLE.md (devis et contribution) |
| E-ex30 | Exercice clé, le projet de spécialisation : un pipeline de collecte conçu pour 10 millions de documents, avec qualité, licences et coût documentés | O2 à O8 | 3 | oui → GRILLE.md (rapport, devis et oral) |

Le projet se valide comme un projet d'étape : tests et badge GitHub Actions au vert, contrôles de qualité, note d'au moins 14/20, examen oral avec l'IA réussi à 70 %. **Variante locale, suffisante pour valider** : le pipeline est conçu pour dix millions de documents, mais il tourne à trois tailles sur ton PC : 1 000, 10 000 et 100 000. Les deux premières utilisent de vrais documents ouverts. La plus grande peut être complétée par des documents générés, comptés à part. Tu prédis le temps, la mémoire et le disque de la troisième taille avant de la lancer. Tu calcules ensuite la cible de dix millions, avec une fourchette et les limites du calcul. Livrables : code, tests, manifeste, registre des droits, datasheet, `BENCHMARK.md`, `COST.md`, `RUNBOOK.md`, `PAPER_NOTES.md` et la contribution. Le rapport et l'oral sont en anglais. Le domaine choisi en 7.19 ou le corpus de 7.17 peut servir de point de départ, à condition de dire ce qui est nouveau.

## Épreuve de niveau expert

**Épreuve** : la version 4 du corpus est deux fois plus petite que la version 3, alors que la collecte a grandi. Le petit modèle de contrôle est meilleur en français et moins bon en arabe. Le même jour, un éditeur demande le retrait de ses textes. Trouver ce qui s'est passé, répondre à l'éditeur, et décider quelle version publier.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | L'étape et la règle responsables, prouvées par le manifeste, avec les pertes comptées par langue |
| Comparer | Les deux versions, à budget de calcul égal, avec un intervalle de confiance par langue |
| Choisir | La version publiée, la règle corrigée et le coût de cette décision |
| Maintenir | Le retrait suivi dans toutes les versions, et le test qui aurait bloqué la version 4 |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Traitement distribué par partitions | établie | plusieurs processus sur un PC ; un cluster est étudié, pas exigé |
| MinHash, LSH et composantes connexes | établie | autonome, en local, par lots |
| Curation par un classifieur appris | établie pour les grandes langues, à vérifier pour les autres | petit classifieur sur processeur |
| Comparaison de corpus par l'entraînement | coûteuse | très petit modèle, plus lecture critique de résultats publiés |
| Dosage des sources | récente, dépend du modèle et de l'usage | expérience réduite, limites écrites |
| Détection automatique des licences | utile mais incomplète | règles, puis contrôle manuel d'un échantillon |
| DataOps | établie en entreprise, vocabulaire variable | autonome, avec les outils de 4.5 et 4.6 |

## Ressources matérielles

- **RAM maximale** : 6 Go ; chaque traitement reçoit une limite de mémoire, vérifiée par les tests
- **Téléchargements** : un échantillon de documents et un très petit modèle, annoncés avec leur taille avant de commencer ; l'index de Common Crawl est interrogé par petites parties. L'échantillon est choisi en texte plutôt qu'en PDF et se télécharge en plusieurs fois, avec un plafond par semaine écrit d'avance
- **Disque** : à mesurer pour 100 000 documents, fichiers temporaires compris
- **Temps de calcul le plus long** : le traitement de 100 000 documents ou l'entraînement de contrôle, probablement plusieurs heures sur 4 cœurs, à mesurer ; Colab ou Kaggle en option
- **Dépendances nouvelles** : datatrove ; Spark en mode local (déjà présenté en 4.5) ou Ray, au choix, avec la taille installée à mesurer et DuckDB comme voie légère. Spark demande aussi Java, à compter dans la taille installée
- **API payante** : aucune. Les prix du cloud servent seulement au devis, avec leur date

## Point de contrôle sécurité et éthique

- Un document sans droit établi n'entre pas dans le corpus publié. Le doute compte comme un refus.
- Les refus des sites et leurs limites de débit sont respectés ; aucune protection n'est contournée.
- Les données personnelles sont cherchées, retirées et comptées. Le taux d'erreur estimé est publié avec le corpus.
- Une demande de retrait a une adresse, un délai et une trace.
- Le corpus dit quelles langues, quels pays et quelles voix y manquent.
- Le registre des droits aide à décider ; il ne remplace pas l'avis d'un juriste.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Le Manifeste DataOps](https://dataopsmanifesto.org/fr/) | français | texte court | Creative Commons | Les principes du chapitre 7, en français. |
| [FineWeb, la recette expliquée](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1) | anglais | article interactif | accès libre | Suivre chaque choix d'une grande chaîne, avec ses mesures. |
| [datatrove](https://github.com/huggingface/datatrove) | anglais | dépôt | Apache 2.0 | Des briques de filtrage et de dédoublonnage à lire et à réutiliser. |
| [Dolma](https://github.com/allenai/dolma) | anglais | dépôt | Apache 2.0 | Un autre outil de curation, pour comparer. |
| [Documentation d'Apache Spark](https://spark.apache.org/docs/latest/) | anglais | documentation | accès libre | Partitions, shuffle et réglages. |
| [Common Crawl, pour commencer](https://commoncrawl.org/get-started) | anglais | documentation | accès libre | Interroger l'index avant de télécharger. |
| [Liste des licences SPDX](https://spdx.org/licenses/) | anglais | référence | accès libre | Nommer chaque licence de la même façon. |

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

- TODO(vérifier) : les prérequis. Sont exigés seulement 4.5, 4.10 et 7.3 ; les modules 7.7, 7.9 à 7.12, 7.15 et 7.17 sont conseillés. Le mainteneur peut préférer en rendre certains obligatoires.
- TODO(vérifier) : des sources ouvertes sur la pêche et le littoral en français, en arabe et en anglais : volume, licence et conditions de réutilisation.
- TODO(vérifier) : la durée, la mémoire et le disque pour 100 000 documents sur la machine minimale.
- TODO(vérifier) : le volume à télécharger pour 10 000 vrais documents, et le plafond par semaine compatible avec un forfait de 2 Go.
- TODO(vérifier) : « partition » désigne une zone de disque dans docs/glossaire.md ; y ajouter une seconde entrée, « partition de données ».
- TODO(vérifier) : la taille installée de Spark (avec Java 17, 21 ou 25) et de Ray, et leur fonctionnement sous WSL avec 8 Go.
- TODO(vérifier) : la taille du petit modèle de contrôle qui permet de voir un écart entre deux corpus.
- TODO(vérifier) : l'accès à l'index de Common Crawl par petites parties, et le volume réellement téléchargé.
- TODO(vérifier) : la cible d'erreur de 20 % pour l'extrapolation, reprise des TP 4.10 et 4.12 ; à confirmer par un essai.
- TODO(vérifier) : le nombre de papiers exigé. Le programme dit « des papiers à lire », sans nombre ; six sont proposés.
- TODO(vérifier) : la taille du track (8 chapitres, 58 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
