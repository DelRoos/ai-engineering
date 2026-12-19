---
id: "7.16"
titre: "Extraction avancée"
parcours: "07-collecte-automatisation"
promesse: "Extraire des champs justes de pages, de tableaux et de documents difficiles, et le prouver par des mesures."
question_saut: "Tu sais déjà extraire des champs de sources difficiles, avec une précision et un rappel mesurés ?"
qcm: true
prerequis: ["7.2", "7.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.16 — Extraction avancée

## Extrait du programme

- **Contenu** : Données structurées (JSON-LD, microdata, RDFa, Open Graph), tableaux complexes, PDF et documents bureautiques, images et vidéo, modèles de document (LayoutLM, Donut), encodages, Unicode et écriture de droite à gauche, nettoyage, LLM, évaluation du coût et du F1
- **Exercice clé** : TP 7.16 : cinq champs, dix sites, une extraction mesurée

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Exploiter les données structurées d'une page avant d'écrire un sélecteur. | ex01 à ex03, exercice clé (ex19), qcm |
| O2 | Reconstruire un tableau complexe sans décaler les valeurs. | ex04 à ex06, qcm |
| O3 | Choisir la bonne méthode pour un PDF, un fichier bureautique ou une image. | ex07 à ex10, qcm |
| O4 | Nettoyer un texte multilingue sans l'abîmer. | ex11 à ex14, exercice clé (ex19), qcm |
| O5 | Comparer des méthodes sur la qualité, le temps et le coût. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Les données déjà structurées | 3 |
| 2 | Les tableaux difficiles | 3 |
| 3 | Documents et images | 4 |
| 4 | Le texte tel qu'il est | 4 |
| 5 | Mesurer et choisir | 5 |

## Notions, dans l'ordre

Le module 7.2 a traité les pages simples et le module 7.5 l'extraction par LLM. Ici, on traite les cas difficiles. On commence par la méthode la moins chère, puis on monte. Le dernier chapitre mesure tout sur un jeu annoté.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `json-ld-produit` | JSON-LD : la fiche produit cachée dans la page | O1 |
| 1 | `microdata-rdfa` | Microdata et RDFa : les formats plus anciens | O1 |
| 1 | `open-graph` | Open Graph : ce que la page dit aux réseaux sociaux | O1 |
| 1 | `structure-contre-visible` | Quand la donnée cachée contredit la page visible | O1 |
| 1 | `cascade-extraction` | La cascade : données structurées, règles, modèle | O1 |
| 2 | `cellules-fusionnees` | Les cellules fusionnées et les en-têtes à plusieurs étages | O2 |
| 2 | `tableaux-sans-balise` | Les tableaux faits sans balise de tableau | O2 |
| 2 | `tableaux-sur-plusieurs-pages` | Un tableau coupé sur plusieurs pages | O2 |
| 2 | `unites-dans-entetes` | Les unités cachées dans un en-tête ou une note | O2 |
| 2 | `controler-un-tableau` | Contrôler : totaux, nombre de lignes, types | O2 |
| 3 | `pdf-texte-ou-image` | Un PDF : du texte, une image, ou les deux | O3 |
| 3 | `docx-xlsx-pptx` | Word, Excel, PowerPoint : lire la structure, pas l'apparence | O3 |
| 3 | `ocr-scans-fatigues` | L'OCR sur des scans fatigués : préparer l'image | O3 |
| 3 | `modeles-de-document` | Les modèles de document : LayoutLM, Donut et leurs successeurs | O3 |
| 3 | `extraire-d-une-video` | Extraire d'une vidéo : images choisies, texte à l'écran, parole | O3 |
| 4 | `encodages-casses` | Les encodages cassés : reconnaître et réparer | O4 |
| 4 | `unicode-normalisation` | Unicode : deux « é » qui ne sont pas égaux | O4 |
| 4 | `ecriture-droite-gauche` | L'arabe et l'écriture de droite à gauche | O4 |
| 4 | `caracteres-langues-africaines` | Les lettres ɛ, ɔ, ŋ et les tons : ne rien perdre | O4 |
| 4 | `nombres-dates-monnaies` | Nombres, dates et monnaies : FCFA, dirham, ariary | O4 |
| 5 | `annoter-un-jeu` | Annoter un jeu de test : règles, doutes, accord entre annotateurs | O5 |
| 5 | `precision-rappel-champ` | Précision, rappel et F1, champ par champ | O5 |
| 5 | `erreurs-par-cause` | Classer les erreurs par cause avant de corriger | O5 |
| 5 | `regles-modele-llm` | Règles, petit modèle ou LLM : comparer à coût connu | O5 |
| 5 | `champ-absent-invente` | Le champ absent : préférer vide à inventé | O5 |
| 5 | `surveiller-extraction` | Surveiller la qualité après la mise en service | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| JSON-LD | A | `json-ld-produit` |
| OCR (optical character recognition) | A | `ocr-scans-fatigues` |
| encodage (encoding) | B | `encodages-casses` |
| normalisation Unicode | B | `unicode-normalisation` |
| F1 (F1 score) | A | `precision-rappel-champ` |
| jeu annoté (labelled dataset) | B | `annoter-un-jeu` |

## Fil rouge et ancrage local

- **Situation** : Une centrale d'achat de pharmacies, à Tunis, compare dix fournisseurs. Les catalogues arrivent en pages web, en PDF scannés et en tableurs, en français et en arabe. Une erreur de dosage peut coûter très cher. Tu construis une extraction dont on connaît les erreurs.
- **Personnages** : Amel, pharmacienne ; Walid, responsable des achats.
- **Données utilisées** : dix sites fictifs enregistrés, 10 000 pages, 500 pages annotées ; aucun médicament réel.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.16-ex01 à ex03 | Les données déjà structurées | O1 | 1 | non |
| 7.16-ex04 à ex06 | Les tableaux difficiles | O2 | 2 | non |
| 7.16-ex07 à ex10 | Documents et images | O3 | 2 | non |
| 7.16-ex11 à ex14 | Le texte tel qu'il est | O4 | 2 | non |
| 7.16-ex15 à ex18 | Mesurer et choisir | O5 | 3 | non |
| 7.16-ex19 | Exercice clé : cinq champs, dix sites, une extraction mesurée | O1, O4, O5 | 3 | oui → GRILLE.md (rapport de comparaison) |

L'exercice clé est le TP 7.16 du programme. Le LLM reste local et petit ; il ne traite que les pages que les règles n'ont pas su lire.

## Épreuve de niveau expert

**Épreuve** : l'extraction affiche 97 % de précision, mais un fournisseur sur dix est presque toujours faux. Trouver ce que la moyenne cache, corriger la cause, puis choisir la méthode la moins chère qui atteint l'objectif pour chaque source.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi une bonne moyenne peut cacher une source entièrement fausse |
| Diagnostiquer | Les erreurs classées par source, par champ et par cause |
| Choisir | Une méthode par source, selon la qualité, le temps et le coût |
| Implémenter | La cascade complète, mesurée sur des pages jamais vues |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| JSON-LD, microdata, Open Graph | établie | autonome, en local |
| Conversion de documents et OCR | établie, qualité variable | autonome, en local |
| LayoutLM et Donut | établie, coûteuse sans GPU | quelques pages, résultats documentés |
| Extraction par LLM local | récente | échantillon, avec vérification |

## Ressources matérielles

- **RAM maximale** : 6 Go avec un petit LLM local quantifié ; 2 Go sans lui
- **Téléchargements** : un petit modèle et l'OCR, de 1 à 3 Go, une seule fois ; les règles seules suffisent pour commencer
- **Temps de calcul le plus long** : à mesurer à l'étape 2 ; le LLM traite un échantillon, pas 10 000 pages
- **Dépendances nouvelles** : extruct, docling, un moteur d'OCR
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Dans la santé, une valeur inventée est dangereuse : un champ douteux reste vide et part en vérification humaine.
- Les documents commerciaux d'un client ne sont jamais envoyés à un service en ligne sans son accord.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [JSON-LD](https://json-ld.org/) | anglais | référence | accès libre | Comprendre le format. |
| [Schema.org, Product](https://schema.org/Product) | anglais | référence | accès libre | Les champs d'une fiche produit. |
| [Docling](https://docling-project.github.io/docling/) | anglais | documentation | accès libre | Convertir des documents en local. |
| [LayoutLMv3 (Hugging Face)](https://huggingface.co/docs/transformers/model_doc/layoutlmv3) | anglais | documentation | accès libre | Un modèle qui lit le texte et la mise en page. |
| [Python, unicodedata](https://docs.python.org/fr/3/library/unicodedata.html) | français | documentation | accès libre | Normaliser un texte. |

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

- TODO(vérifier) : la licence des poids de LayoutLMv3 et de Donut, en particulier pour un usage commercial.
- TODO(vérifier) : la qualité de l'OCR en arabe et sur les lettres des langues africaines, à mesurer avant d'écrire le cours.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
