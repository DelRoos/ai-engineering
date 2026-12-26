---
id: "T.3"
titre: "Veille scientifique structurée"
parcours: "10-transversaux"
promesse: "Suivre la recherche en IA sans te noyer : quelques sources bien choisies, un tri rapide, des notes que tu retrouves et des synthèses utiles aux autres."
question_saut: "Tu sais déjà trier les articles d'une semaine en trente minutes, puis écrire une synthèse datée et sourcée que d'autres utilisent ?"
qcm: false
prerequis: ["0.2", "0.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module T.3 — Veille scientifique structurée

## Extrait du programme

- **Contenu** : Sources (arXiv, NeurIPS, ICML, ICLR, ACL, EMNLP, blogs de laboratoires, newsletters) ; filtrer, lire vite, approfondir ; rédiger et partager des notes utiles
- **Exercice clé** : Un flux RSS ou arXiv configuré, une synthèse par trimestre sur une rupture technologique, une présentation par an (vidéo, cohorte ou meetup). Preuves : `veille/`, synthèses datées

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Choisir cinq à dix sources et justifier chacune par une question. | ex01 à ex03, exercice clé (ex20) : `veille/SOURCES.md` |
| O2 | Construire un flux qui collecte et range les nouveautés sans intervention. | ex04 à ex07, exercice clé (ex20) : configuration et historique du flux |
| O3 | Trier un lot d'articles en temps limité et justifier chaque choix. | ex08 à ex10, exercice clé (ex20) : journal de tri |
| O4 | Écrire une note qui sépare ce que dit l'article et ce que tu en penses. | ex11 à ex13, exercice clé (ex20) : `veille/notes/` |
| O5 | Rédiger une synthèse datée qui compare plusieurs sources et dit leurs limites. | ex14 à ex16, exercice clé (ex20) : synthèses, notées avec GRILLE.md |
| O6 | Partager une veille et la présenter seul, en vidéo ou en audio. | ex17 à ex19, exercice clé (ex20) : présentation, notée avec GRILLE.md |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Choisir ses sources | 3 |
| 2 | Installer son flux | 4 |
| 3 | Filtrer et lire vite | 3 |
| 4 | Approfondir et prendre des notes | 3 |
| 5 | Écrire une synthèse | 3 |
| 6 | Partager sa veille | 4 |

**Quand suivre chaque chapitre.** Ce module avance en parallèle des étapes. Rien n'oblige à le finir d'un coup.

- **Chapitres 1 et 2** : début de l'étape 1. Il te faut : Git et GitHub (0.2), les API et leurs formats (0.5).
- **Chapitre 3** : étape 2. Il te faut : les bases du machine learning (étape 1) et le chapitre 1 de T.1.
- **Chapitre 4** : consolidation 1. Il te faut : les chapitres 1 et 2 de T.1.
- **Chapitre 5** : étape 3, puis une synthèse par trimestre. Il te faut : une dizaine de notes déjà écrites.
- **Chapitre 6** : étape 4, puis une présentation par an. Il te faut : une première synthèse.

## Notions, dans l'ordre

Le module T.1 apprend à étudier un papier en profondeur et à le reproduire. Ici, on apprend ce qui vient avant et après : trouver, trier, noter, partager. La lecture en trois passages et la fiche de lecture viennent de T.1 ; ici, on les réutilise pour trier et garder des notes. Le module T.2 s'occupe de l'article technique complet. Plus tard, 6.4 situe les grands thèmes à suivre, et 7.21 applique une veille à la collecte, avec des prévisions vérifiables. 6.3 reprend la veille pour la carrière. Le `cron` et GitHub Actions viennent de 0.2 : on les réutilise sans les réexpliquer.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `question-de-veille` | Une question avant un flux : à quoi va servir ta veille | O1 |
| 1 | `chemin-d-une-idee` | Du preprint à l'outil : le chemin d'une idée | O1 |
| 1 | `arxiv-mode-emploi` | arXiv : catégories, versions et absence de relecture par les pairs | O1 |
| 1 | `relecture-par-les-pairs` | Ce que la relecture par les pairs garantit, et ce qu'elle laisse passer | O1 |
| 1 | `conferences-ia` | NeurIPS, ICML, ICLR, ACL, EMNLP : sujets, calendrier, articles gratuits | O1 |
| 1 | `blogs-de-laboratoires` | Lire le blog d'un laboratoire : information et publicité | O1 |
| 1 | `choisir-newsletters` | Deux newsletters plutôt que vingt | O1 |
| 1 | `sources-africaines` | Les sources africaines : Masakhane, Deep Learning Indaba et leurs articles | O1 |
| 2 | `flux-rss` | Le flux RSS : la source vient à toi | O2 |
| 2 | `requete-arxiv` | Écrire une requête arXiv : catégories, mots-clés, exclusions | O2 |
| 2 | `lecteur-de-flux` | Régler un lecteur de flux : dossiers, durée de garde, lecture hors ligne | O2 |
| 2 | `collecter-les-nouveautes` | Un petit script qui lit les flux, retire les doublons et écrit un fichier | O2 |
| 2 | `veille-planifiee` | Lancer la collecte chaque jour ouvré, en local ou avec GitHub Actions, puis trier une fois par semaine | O2 |
| 2 | `veille-petit-forfait` | Les résumés d'abord, les PDF ensuite : veiller avec un petit forfait | O2 |
| 2 | `mesurer-le-bruit` | Mesurer le bruit d'une source, puis la garder ou la retirer | O2 |
| 3 | `trois-tas` | Trois tas : jeter, noter le titre, lire | O3 |
| 3 | `titre-et-resume` | Ce que disent un titre et un résumé, et ce qu'ils cachent | O3 |
| 3 | `trois-passages` | Trier avec les trois passages de T.1, et s'arrêter dès que la réponse est là | O3 |
| 3 | `signaux-de-solidite` | Les signaux de solidité : code, données, comparaisons, limites écrites | O3 |
| 3 | `annonces-exagerees` | Repérer une annonce exagérée | O3 |
| 3 | `suivre-les-citations` | Remonter et descendre les citations | O3 |
| 3 | `resume-par-un-llm` | Un LLM local pour préparer le tri, jamais pour décider seul | O3 |
| 4 | `carte-du-sujet` | Dessiner la carte d'un sujet : problèmes, méthodes, équipes | O4 |
| 4 | `note-en-une-page` | La note en une page : question, méthode, résultat, limite, usage | O4 |
| 4 | `article-ou-avis` | Séparer ce que dit l'article et ce que tu en penses | O4 |
| 4 | `citer-la-page` | Garder la page, la version et la date de chaque affirmation | O4 |
| 4 | `essai-en-petit` | Un essai court pour vérifier une idée avant d'y croire | O4 |
| 4 | `relier-et-retrouver` | Relier ses notes et retrouver la bonne six mois plus tard | O4 |
| 4 | `note-a-corriger` | Quand un article est corrigé ou retiré : mettre sa note à jour | O4 |
| 5 | `choisir-une-rupture` | Rupture ou simple progrès : choisir le sujet du trimestre | O5 |
| 5 | `tableau-de-comparaison` | Comparer cinq articles dans un même tableau | O5 |
| 5 | `resultats-non-comparables` | Deux scores qu'on n'a pas le droit de comparer | O5 |
| 5 | `degre-de-confiance` | Dire son degré de confiance : une étude, plusieurs, reprise par des outils | O5 |
| 5 | `plan-de-synthese` | Le plan d'une synthèse : question, réponse courte, preuves, limites | O5 |
| 5 | `consequence-pratique` | Ce que ça change pour un métier et une machine donnés | O5 |
| 5 | `relire-sa-synthese` | Relire la synthèse précédente et corriger ce qui a vieilli | O5 |
| 6 | `note-utile-aux-autres` | Une note utile : pour qui, et pour décider quoi | O6 |
| 6 | `publier-sa-veille` | Publier ses notes avec GitHub Pages, et proposer son propre flux | O6 |
| 6 | `droit-de-citer` | Citer, reprendre une figure, traduire : ce que la licence permet | O6 |
| 6 | `plan-de-presentation` | Une présentation de dix minutes : une idée, une preuve, une démonstration | O6 |
| 6 | `presenter-sans-public` | Présenter sans public : vidéo légère, ou audio et diapositives | O6 |
| 6 | `questions-avec-l-ia` | S'entraîner aux questions avec l'agent IA | O6 |
| 6 | `tenir-le-rythme` | Tenir le rythme : bilan, pause et sources à retirer | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| preprint | A | `chemin-d-une-idee` |
| relecture par les pairs (peer review) | B | `relecture-par-les-pairs` |
| conférence (conference) | B | `conferences-ia` |
| newsletter | A | `choisir-newsletters` |
| flux RSS (RSS feed) | B | `flux-rss` |
| workflow | A | `veille-planifiee` |
| abstract | A | `titre-et-resume` |
| hype | A | `annonces-exagerees` |
| citation | B | `suivre-les-citations` |
| benchmark | A | `resultats-non-comparables` |
| état de l'art (state of the art) | B | `tableau-de-comparaison` |
| erratum | B | `note-a-corriger` |

## Fil rouge et ancrage local

- **Situation** : À Moundou, au Tchad, une imprimerie fabrique des manuels, des affiches et des emballages. Chaque semaine, son directeur reçoit un message qui annonce une « révolution de l'IA ». Il te demande une page claire par trimestre : ce qui a vraiment changé, et ce qui mérite un essai.
- **Personnages** : Clarisse, responsable de l'atelier, qui lit la synthèse ; Mahamat, graphiste, qui teste une idée quand elle en vaut la peine.
- **Données utilisées** : des flux publics et des métadonnées d'articles. Un lot de flux enregistrés est fourni dans le dépôt, pour faire les exercices sans connexion.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| T.3-ex01 à ex03 | Choisir ses sources | O1 | 1 | non |
| T.3-ex04 à ex07 | Installer son flux | O2 | 2 | non |
| T.3-ex08 à ex10 | Filtrer et lire vite | O3 | 2 | non |
| T.3-ex11 à ex13 | Approfondir et prendre des notes | O4 | 2 | non |
| T.3-ex14 à ex16 | Écrire une synthèse | O5 | 3 | non |
| T.3-ex17 à ex19 | Partager sa veille | O6 | 2 | non |
| T.3-ex20 | Exercice clé : un flux configuré, des synthèses datées et une présentation | O1 à O6 | 3 | oui → GRILLE.md (synthèses et présentation) |

L'exercice clé rassemble les preuves du programme dans `veille/` : `SOURCES.md`, la configuration du flux, le journal de tri, `notes/`, `syntheses/` et `presentation/`. Les tests vérifient la structure : dates, liens, champs obligatoires, version de chaque article. Ils ne jugent pas les idées : l'agent IA le fait avec `GRILLE.md`. Le rythme du programme est conseillé, pas chronométré. Proposition à valider par le mainteneur : deux synthèses et une présentation suffisent pour valider le module. La seconde synthèse corrige la première. La vidéo se fait seul ; cohorte et meetup sont facultatifs. Une piste audio avec des diapositives remplace la vidéo si la connexion est trop faible. À partir de l'étape 3, tu peux écrire tes synthèses en anglais, avec un résumé en français ; c'est conseillé, pas exigé.

## Épreuve de niveau expert

**Épreuve** : une annonce très partagée affirme qu'une méthode rend une technique courante inutile. L'article, le billet du laboratoire et trois reprises de presse sont fournis. Retrouver l'affirmation d'origine, dire ce qui est prouvé, et conseiller Clarisse en une page.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | L'endroit exact où l'affirmation a été déformée, avec la page et la version de l'article |
| Comparer | L'annonce mise face à deux articles proches, sur les mêmes critères, en signalant les scores non comparables |
| Choisir | Une recommandation (essayer, attendre, ignorer) et le résultat qui ferait changer d'avis |
| Maintenir | La note relue plus tard, avec les corrections datées |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Flux RSS et requêtes arXiv | établie | autonome, en local |
| Lecture en plusieurs passages | établie, méthode publiée par S. Keshav | autonome, sur des articles fournis |
| Notes datées et reliées | établie, plusieurs façons de faire | autonome, en Markdown |
| Tri préparé par un LLM | récente, erreurs fréquentes possibles | essai local, comparé au tri fait à la main |

## Ressources matérielles

- **RAM maximale** : 1 Go pour les scripts ; environ 4 Go si le LLM local prépare le tri (facultatif)
- **Téléchargements** : flux et résumés, très légers ; chaque PDF est choisi un par un, avec sa taille affichée avant de le télécharger
- **Temps de calcul le plus long** : quelques minutes pour résumer un lot d'articles avec un petit modèle local, à mesurer
- **Dépendances nouvelles** : une bibliothèque de lecture de flux comme feedparser, légère
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un texte trouvé en ligne peut contenir des instructions cachées pour un LLM. Le modèle qui résume n'a accès à aucun outil.
- Un résumé produit par un LLM n'est jamais cité comme source : on cite l'article lu.
- Les figures et les longs extraits se reprennent seulement si la licence de l'article le permet.
- Les limites d'usage des services interrogés sont respectées : une collecte par jour au plus, avec un cache.
- Une critique vise une méthode ou une preuve, jamais une personne.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Flux RSS d'arXiv](https://info.arxiv.org/help/rss.html) | anglais | documentation | accès libre | Construire son flux par catégorie. |
| [How to Read a Paper (S. Keshav)](http://ccr.sigcomm.org/online/files/p83-keshavA.pdf) | anglais | article court | accès libre | La lecture en trois passages, expliquée par son auteur. |
| [ACL Anthology](https://aclanthology.org/) | anglais | archive d'articles | accès libre | Tous les articles d'ACL et d'EMNLP, sans abonnement. |
| [OpenReview](https://openreview.net/) | anglais | site de relecture | accès libre | Lire les avis des relecteurs, pas seulement l'article. |
| [Documentation Zotero en français](https://docs.zotero-fr.org/) | français | documentation | CC BY-SA | Ranger ses articles et ses citations avec un outil gratuit. |
| [Masakhane](https://www.masakhane.io/) | anglais | communauté | accès libre | Suivre les travaux sur les langues africaines. |
| [Research Debt (Distill)](https://distill.pub/2017/research-debt/) | anglais | article | CC BY 4.0 | Pourquoi bien expliquer une idée est un vrai travail. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM — sans objet (module validé par ses preuves)
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : le nombre de synthèses et de présentations exigé pour valider le module. Le programme donne un rythme, pas un minimum ; la proposition est de deux synthèses et une présentation.
- TODO(vérifier) : les catégories arXiv à suivre, le format actuel des flux et les règles d'usage de l'API, au moment d'écrire le cours. Relevé le 26 décembre 2026 : le flux RSS d'arXiv change chaque jour et il est vide le week-end ; pour une collecte hebdomadaire, interroger l'API par dates.
- TODO(vérifier) : le calendrier et l'accès gratuit aux articles de NeurIPS, ICML, ICLR, ACL et EMNLP, avec la date du relevé.
- TODO(vérifier) : une newsletter en français, gratuite et régulière ; aucune n'est retenue pour l'instant.
- TODO(vérifier) : la licence de chaque flux enregistré dans le dépôt pour les exercices hors ligne.
- TODO(vérifier) : la durée du tri par un petit modèle local sur la machine minimale.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
