---
id: "7.10"
titre: "Déduplication et crawl incrémental à l'échelle"
parcours: "07-collecte-automatisation"
promesse: "Reconnaître les pages identiques ou presque, et ne télécharger que ce qui a changé."
question_saut: "Tu sais déjà trouver les quasi-doublons d'un grand corpus et recrawler seulement les pages modifiées ?"
qcm: true
prerequis: ["7.2", "7.9"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.10 — Déduplication et crawl incrémental à l'échelle

## Extrait du programme

- **Contenu** : Doublons exacts (SHA-256, filtres de Bloom et de Cuckoo), quasi-doublons (SimHash, MinHash, LSH, Jaccard), doublons sémantiques, requêtes conditionnelles (ETag, Last-Modified), comparaison de versions, politiques de recrawl
- **Exercice clé** : TP 7.10 : dédoublonner un corpus et ne recrawler que ce qui change

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Éliminer les doublons exacts d'un flux, avec une mémoire limitée. | ex01 à ex03, qcm |
| O2 | Trouver les quasi-doublons d'un corpus et régler le seuil de décision. | ex04 à ex07, exercice clé (ex17), qcm |
| O3 | Décider quand les embeddings valent leur coût pour dédoublonner. | ex08 à ex10, qcm |
| O4 | Savoir si une page a changé, au moindre coût pour le site et pour soi. | ex11 à ex13, exercice clé (ex17), qcm |
| O5 | Construire une politique de recrawl et mesurer son économie. | ex14 à ex16, exercice clé (ex17), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Les doublons exacts | 3 |
| 2 | Les quasi-doublons | 4 |
| 3 | Les doublons de sens | 3 |
| 4 | Détecter un changement | 3 |
| 5 | Décider quand revenir | 4 |

## Notions, dans l'ordre

Le module 7.3 a introduit MinHash et le crawl incrémental. Ici, on explique comment ils marchent, on mesure leurs erreurs et on choisit des seuils. On va du doublon exact au doublon de sens, puis du contenu au temps.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `cout-des-doublons` | Ce que coûtent les doublons : stockage, calcul, conclusions fausses | O1 |
| 1 | `normaliser-url` | Normaliser une URL : paramètres, ordre, ancres, adresse canonique | O1 |
| 1 | `empreinte-sha256` | L'empreinte SHA-256 d'un contenu nettoyé | O1 |
| 1 | `filtre-bloom` | Le filtre de Bloom : savoir « déjà vu » avec très peu de mémoire | O1 |
| 1 | `filtre-cuckoo` | Le filtre de Cuckoo : quand il faut aussi supprimer | O1 |
| 2 | `ressemblance-jaccard` | Mesurer la ressemblance : shingles, Jaccard et Dice | O2 |
| 2 | `simhash` | SimHash : une empreinte courte qui change peu quand le texte change peu | O2 |
| 2 | `minhash` | MinHash : estimer Jaccard sans comparer tous les mots | O2 |
| 2 | `lsh-bandes` | LSH : ne comparer que les paires qui ont une chance de se ressembler | O2 |
| 2 | `choisir-seuil-doublon` | Choisir un seuil : précision, rappel et coût de chaque erreur | O2 |
| 2 | `garder-quelle-version` | Dans un groupe de doublons, quelle version garder | O2 |
| 3 | `limites-mots-communs` | Quand deux textes disent la même chose avec d'autres mots | O3 |
| 3 | `embeddings-doublons` | Comparer des embeddings sur un échantillon | O3 |
| 3 | `regrouper-clusters` | Regrouper : d'une liste de paires à des groupes cohérents | O3 |
| 3 | `doublons-multilingues` | Le même article en français, en anglais et en wolof | O3 |
| 3 | `cascade-methodes` | La cascade : du moins cher au plus cher | O3 |
| 4 | `requetes-conditionnelles` | ETag et Last-Modified : demander « est-ce que ça a changé ? » | O4 |
| 4 | `reponse-304-pieges` | La réponse 304, et les sites qui répondent mal | O4 |
| 4 | `sitemap-flux-changements` | Lire les changements dans un sitemap ou un flux | O4 |
| 4 | `diff-structurel` | Comparer la structure : ignorer la publicité et la date du jour | O4 |
| 4 | `historique-versions` | Garder l'historique : versions, dates et suppressions | O4 |
| 5 | `frequence-changement` | Estimer à quel rythme une page change | O5 |
| 5 | `politiques-recrawl` | Politique fixe, proportionnelle ou adaptative | O5 |
| 5 | `fraicheur-contre-budget` | La fraîcheur contre le budget de requêtes | O5 |
| 5 | `bande-passante-economisee` | Mesurer la bande passante économisée | O5 |
| 5 | `evaluer-dedoublonnage` | Évaluer avec des paires annotées et un intervalle de confiance | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| filtre de Bloom (Bloom filter) | B | `filtre-bloom` |
| shingle | A | `ressemblance-jaccard` |
| SimHash, MinHash | A | `simhash` |
| LSH (locality-sensitive hashing) | A | `lsh-bandes` |
| ETag | A | `requetes-conditionnelles` |
| diff | A | `diff-structurel` |
| recrawl | A | `politiques-recrawl` |

## Fil rouge et ancrage local

- **Situation** : Une rédaction de Niamey suit la presse régionale. La même dépêche apparaît quarante fois, avec un titre changé, et le forfait Internet est épuisé avant la fin du mois. Tu réduis les doublons et le volume téléchargé.
- **Personnages** : Halima, cheffe d'édition ; Souleymane, documentaliste.
- **Données utilisées** : corpus simulé de 100 000 pages dont 40 % de quasi-doublons, généré avec une graine fixe, sur 30 jours simulés.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.10-ex01 à ex03 | Les doublons exacts | O1 | 1 | non |
| 7.10-ex04 à ex07 | Les quasi-doublons | O2 | 2 | non |
| 7.10-ex08 à ex10 | Les doublons de sens | O3 | 2 | non |
| 7.10-ex11 à ex13 | Détecter un changement | O4 | 2 | non |
| 7.10-ex14 à ex16 | Décider quand revenir | O5 | 3 | non |
| 7.10-ex17 | Exercice clé : dédoublonner un corpus et ne recrawler que ce qui change | O2, O4, O5 | 3 | oui → GRILLE.md (rapport de mesures) |

L'exercice clé est le TP 7.10 du programme. La version à 100 000 pages suffit ; un million de pages est une option, traitée par lots.

## Épreuve de niveau expert

**Épreuve** : la déduplication supprime de vrais articles qui partagent un même pied de page. Expliquer l'erreur, proposer deux corrections, les mesurer sur des paires annotées, puis fixer un seuil adapté à une rédaction qui ne doit rien perdre.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi un texte commun gonfle la ressemblance entre deux pages différentes |
| Diagnostiquer | Les paires mal classées, regroupées par cause |
| Choisir | Le seuil et la méthode, selon le coût d'un article perdu et celui d'un doublon gardé |
| Implémenter | La cascade complète, avec précision, rappel et intervalle de confiance |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Empreinte exacte et filtre de Bloom | établie | autonome, en local |
| SimHash, MinHash et LSH | établie | autonome, en local |
| Doublons par embeddings | établie, coûteuse à l'échelle | échantillon de quelques milliers de textes |
| Recrawl adaptatif | établie, réglages propres à chaque corpus | simulation sur 30 jours |

## Ressources matérielles

- **RAM maximale** : 3 Go pour la version à 100 000 pages ; la version à un million se traite par lots
- **Téléchargements** : un petit modèle d'embeddings multilingue, quelques centaines de Mo, une seule fois
- **Temps de calcul le plus long** : à mesurer à l'étape 2 ; les tests portent sur un extrait de moins de 30 secondes
- **Dépendances nouvelles** : datasketch, polars
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Recrawler moins souvent, c'est aussi alléger la charge des sites : la politique retenue indique le nombre de requêtes par site.
- L'historique garde des contenus que leur auteur a pu supprimer : fixer une durée de conservation et une procédure de retrait.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [datasketch](https://ekzhu.com/datasketch/) | anglais | documentation | accès libre | MinHash et LSH prêts à l'emploi en Python. |
| [Mining of Massive Datasets](http://www.mmds.org/) | anglais | livre | lecture gratuite en ligne | Le chapitre sur la recherche d'éléments similaires. |
| [MDN : le cache HTTP](https://developer.mozilla.org/fr/docs/Web/HTTP/Guides/Caching) | français | documentation | accès libre | ETag, Last-Modified et réponse 304. |
| [RFC 9110 : HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) | anglais | norme | accès libre | La règle exacte des requêtes conditionnelles. |
| [Common Crawl, pour commencer](https://commoncrawl.org/get-started) | anglais | documentation | accès libre | De vraies pages pour tester sur un extrait. |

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

- TODO(vérifier) : le modèle d'embeddings multilingue à retenir, sa taille et sa couverture des langues africaines.
- TODO(vérifier) : la bibliothèque à retenir pour les filtres de Bloom et de Cuckoo (état de maintenance).
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
