---
id: "7.12"
titre: "Dimensionner, chiffrer, construire ou acheter"
parcours: "07-collecte-automatisation"
promesse: "Estimer ce que coûte vraiment une collecte, et dire à un client s'il doit la construire ou l'acheter."
question_saut: "Tu sais déjà chiffrer une collecte à grande échelle et défendre un choix entre construire et acheter ?"
qcm: true
prerequis: ["4.11", "4.12", "7.3"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.12 — Dimensionner, chiffrer, construire ou acheter

## Extrait du programme

- **Contenu** : Coût par page et par million de pages, coûts cachés, construire ou acheter, prix et ROI, optimisation, capacity planning, modèle financier, recommandation à un client
- **Exercice clé** : TP 7.12 : chiffrer une collecte de 50 millions de pages par jour selon trois approches

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Mesurer le coût d'une page, puis d'un million de pages. | ex01 à ex04, qcm |
| O2 | Compter les coûts qu'un devis oublie. | ex05 à ex07, qcm |
| O3 | Calculer les ressources nécessaires pour un volume donné. | ex08 à ex11, qcm |
| O4 | Comparer trois approches avec des critères explicites. | ex12 à ex15, exercice clé (ex22), qcm |
| O5 | Construire un modèle de coût que l'on peut interroger. | ex16 à ex18, exercice clé (ex22), qcm |
| O6 | Écrire une recommandation courte qu'un client peut suivre. | ex19 à ex21, exercice clé (ex22), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Le coût d'une page | 4 |
| 2 | Les coûts cachés | 3 |
| 3 | Dimensionner | 4 |
| 4 | Construire, acheter ou mélanger | 4 |
| 5 | Le modèle financier | 3 |
| 6 | Recommander | 4 |

## Notions, dans l'ordre

Les modules 4.11 et 4.12 ont appris à dimensionner un service. Ici, on applique cette méthode à la collecte : mesurer le coût d'une page, trouver les coûts cachés, calculer la capacité, puis comparer des approches et convaincre.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `decouper-cout-page` | Découper le coût : réseau, calcul, stockage, extraction, humain | O1 |
| 1 | `mesurer-sa-page` | Mesurer sur 1 000 pages plutôt que deviner | O1 |
| 1 | `page-simple-ou-navigateur` | Page simple ou navigateur : l'écart de coût, mesuré | O1 |
| 1 | `cout-par-donnee-utile` | Le coût par donnée utile, et non par page | O1 |
| 1 | `unites-et-ordres-grandeur` | Unités et ordres de grandeur : éviter l'erreur d'un facteur mille | O1 |
| 2 | `cout-maintenance-scraper` | La maintenance : compter les casses par mois et le temps de réparation | O2 |
| 2 | `cout-erreurs-donnees` | Les données fausses : ce qu'elles coûtent au client | O2 |
| 2 | `cout-juridique-conformite` | Le juridique et la conformité | O2 |
| 2 | `cout-sortie-cloud` | Les frais de sortie et les petites lignes du cloud | O2 |
| 2 | `cout-dependance` | La dépendance à un fournisseur | O2 |
| 3 | `debit-et-politesse` | Du volume au débit : combien de pages par seconde, sur combien de sites | O3 |
| 3 | `loi-little-collecte` | La loi de Little : combien de requêtes en même temps | O3 |
| 3 | `taille-stockage-prevue` | Prévoir le stockage et la bande passante | O3 |
| 3 | `marge-et-pics` | Les marges : pics, pannes et croissance | O3 |
| 3 | `verifier-faisabilite` | Vérifier que la demande est possible sans surcharger les sites | O3 |
| 4 | `option-construire` | Construire : ce qu'on contrôle, ce qu'on doit tenir | O4 |
| 4 | `option-acheter` | Acheter : API de collecte, jeux de données, partenariats | O4 |
| 4 | `option-melanger` | Mélanger : acheter le difficile, construire le spécifique | O4 |
| 4 | `grille-de-decision` | Une grille de décision pondérée, sans tricher | O4 |
| 4 | `verifier-un-fournisseur` | Vérifier un fournisseur : origine des données, licence, réseau utilisé | O4 |
| 5 | `modele-cout-python` | Un modèle de coût en Python, avec ses hypothèses visibles | O5 |
| 5 | `scenarios-volume` | Trois scénarios : petit, prévu, dix fois plus | O5 |
| 5 | `analyse-sensibilite` | L'analyse de sensibilité : quelle hypothèse change la décision | O5 |
| 5 | `trois-optimisations` | Trois optimisations à chiffrer : cache, incrémental, extraction | O5 |
| 5 | `retour-investissement` | Le retour sur investissement, sans promesse en l'air | O5 |
| 6 | `fixer-un-prix` | Fixer son prix : au forfait, à l'usage, à l'abonnement | O6 |
| 6 | `ecrire-recommandation` | Une recommandation en trois pages | O6 |
| 6 | `presenter-incertitude` | Présenter l'incertitude sans perdre la confiance | O6 |
| 6 | `conditions-changement-avis` | Dire ce qui ferait changer d'avis | O6 |
| 6 | `refuser-projet-collecte` | Refuser un projet : impossible, illégal ou non rentable | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| build vs buy | A | `grille-de-decision` |
| capacity planning | A | `verifier-faisabilite` |
| coût caché (hidden cost) | B | `cout-maintenance-scraper` |
| analyse de sensibilité (sensitivity analysis) | B | `analyse-sensibilite` |
| ROI (return on investment) | A | `retour-investissement` |
| vendor lock-in | A | `cout-dependance` |

## Fil rouge et ancrage local

- **Situation** : Une société d'études d'Abidjan répond à un appel d'offres : 50 millions de pages par jour. Son directeur a écrit un prix « au feeling ». Tu as une semaine pour lui dire si l'offre est réaliste, et quelle approche choisir.
- **Personnages** : Serge, directeur ; Affoué, directrice financière ; un client industriel de Casablanca.
- **Données utilisées** : mesures faites sur un site local, grilles tarifaires publiques relevées et datées par l'apprenant.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.12-ex01 à ex04 | Le coût d'une page | O1 | 1 | non |
| 7.12-ex05 à ex07 | Les coûts cachés | O2 | 2 | non |
| 7.12-ex08 à ex11 | Dimensionner | O3 | 2 | non |
| 7.12-ex12 à ex15 | Construire, acheter ou mélanger | O4 | 2 | non |
| 7.12-ex16 à ex18 | Le modèle financier | O5 | 3 | non |
| 7.12-ex19 à ex21 | Recommander | O6 | 3 | non |
| 7.12-ex22 | Exercice clé : chiffrer une collecte de 50 millions de pages par jour selon trois approches | O4, O5, O6 | 3 | oui → GRILLE.md (RECOMMENDATION.md et comparison.md) |

L'exercice clé est le TP 7.12 du programme. Rien n'est collecté à cette échelle : l'apprenant mesure 1 000 pages locales, puis calcule.

## Épreuve de niveau expert

**Épreuve** : un client veut faire passer sa mise à jour d'une fois par jour à une fois par heure, « pour un petit supplément ». Montrer ce que cela change, vérifier si les sites peuvent le supporter, puis proposer une autre façon de répondre au besoin.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi le volume est multiplié par 24, et quels coûts suivent ou non |
| Diagnostiquer | L'hypothèse du modèle qui pèse le plus dans le résultat |
| Choisir | Une approche parmi trois, avec les conditions qui la feraient changer |
| Implémenter | Un modèle de coût testé, dont chaque prix est daté et sourcé |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Coût mesuré puis extrapolé | établie | autonome, en local |
| Loi de Little et calcul de capacité | établie | autonome, en local |
| Comparaison construire ou acheter | établie, dépend de prix qui changent | relevé daté de tarifs publics |
| Collecte réelle à 50 millions de pages par jour | hors de portée de la machine | calcul et extrapolation documentée |

## Ressources matérielles

- **RAM maximale** : moins de 1 Go
- **Téléchargements** : aucun
- **Temps de calcul le plus long** : quelques minutes pour mesurer 1 000 pages locales
- **Dépendances nouvelles** : aucune
- **API payante** : aucune ; les tarifs se lisent sur les pages publiques, sans ouvrir de compte

## Point de contrôle sécurité et éthique

- Un prix très bas cache parfois un réseau de proxies installé à l'insu des gens : l'origine fait partie de la comparaison.
- Le calcul de capacité inclut toujours la charge imposée aux sites, pas seulement la sienne.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Site Reliability Engineering, les livres](https://sre.google/books/) | anglais | livre | lecture gratuite en ligne | Le calcul de capacité et le travail répétitif. |
| [Common Crawl, pour commencer](https://commoncrawl.org/get-started) | anglais | documentation | accès libre | Une source gratuite à comparer avant de collecter soi-même. |
| [Scrapy, la documentation](https://docs.scrapy.org/en/latest/) | anglais | documentation | accès libre | Les réglages qui changent le débit et donc le coût. |
| [DuckDB et Parquet](https://duckdb.org/docs/stable/data/parquet/overview) | anglais | documentation | accès libre | Estimer la taille stockée à partir d'un extrait. |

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

- TODO(vérifier) : tous les prix : relevés par l'apprenant, avec la date ; le cours n'en fixe aucun sans source.
- TODO(vérifier) : les fournisseurs à citer en exemple, et l'origine déclarée de leurs adresses IP.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
