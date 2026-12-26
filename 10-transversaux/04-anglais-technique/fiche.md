---
id: "T.4"
titre: "Anglais technique C1"
parcours: "10-transversaux"
promesse: "Passer de la documentation lue mot à mot à un entretien technique mené en anglais, un palier à la fois et sans professeur."
question_saut: "Tu sais déjà lire un papier arXiv sans dictionnaire, écrire un design doc en anglais et soutenir un entretien technique en anglais ?"
qcm: false
prerequis: ["0.0"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module T.4 — Anglais technique C1

## Extrait du programme

- **Contenu** : Lecture (papiers, documentation) ; écriture (README, design docs, post-mortems, RFC, articles) ; oral (présentations, entretiens, débats techniques) ; écoute (conférences, podcasts)
- **Exercice clé** : Paliers de la section Évaluation ; un papier lu en anglais par semaine et un article écrit en anglais par trimestre, quand le niveau le permet. Critère de sortie : lire un papier arXiv sans dictionnaire, écrire un design doc en anglais et soutenir un entretien technique en anglais. Preuves : `english/`, articles, transcriptions, retours

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Extraire d'une page de documentation en anglais la réponse à une question précise. | ex01 à ex03 : réponses testées, `english/carnet.csv` |
| O2 | Écrire en anglais un README, une docstring, un message de commit et une issue clairs. | ex04 à ex07 : textes avant et après correction |
| O3 | Transcrire l'essentiel d'un extrait technique et prononcer les mots du métier. | ex08 à ex10 : transcriptions comparées au texte de référence ; enregistrement de dix mots, comparé au modèle avec une grille d'auto-évaluation |
| O4 | Lire un papier sans dictionnaire et le résumer en anglais. | ex11 à ex13, exercice clé (ex25) : journal de lecture et résumé |
| O5 | Rédiger en anglais un design doc, une RFC et un post-mortem. | ex14 à ex17, exercice clé (ex25) : design doc, noté avec GRILLE.md |
| O6 | Présenter un projet et défendre un choix technique en anglais. | ex18 à ex20, exercice clé (ex25) : enregistrement et transcription |
| O7 | Publier un article et soutenir un entretien technique en anglais. | ex21 à ex24, exercice clé (ex25) : article et entretien, notés avec GRILLE.md |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Lire la documentation | 3 |
| 2 | Écrire dans un dépôt | 4 |
| 3 | Écouter et prononcer | 3 |
| 4 | Lire un papier | 3 |
| 5 | Écrire des documents d'ingénieur | 4 |
| 6 | Parler de son travail | 3 |
| 7 | Publier et passer un entretien | 5 |

**Quand suivre chaque chapitre.** Ce module commence dès l'étape 0 et suit les paliers d'anglais du programme.

- **Chapitre 1** : étape 0, avec 0.1 et 0.2. Palier : lire la documentation technique. Il te faut : un PC prêt (0.0).
- **Chapitre 2** : étapes 1 et 2. Palier : README et commentaires en anglais. Il te faut : Git et GitHub (0.2).
- **Chapitre 3** : étape 2, puis un peu chaque semaine. Palier : aucun, on prépare les oraux. Il te faut : un casque ou un haut-parleur.
- **Chapitre 4** : étape 3. Palier : rapports en anglais. Il te faut : la lecture d'un papier (T.1).
- **Chapitre 5** : étapes 3 et 4. Palier : rapports en anglais. Il te faut : un projet à documenter.
- **Chapitre 6** : étapes 3 et 4. Palier : oral à moitié en anglais. Il te faut : un projet validé et un micro.
- **Chapitre 7** : étapes 5 et 6. Palier : oraux, vidéos et entretiens en anglais. Il te faut : les chapitres 4 à 6.

## Notions, dans l'ordre

D'autres modules enseignent le document lui-même : le README (1.8), la documentation, l'ADR et la RFC (4.1), le post-mortem (4.7), le portfolio et la méthode STAR (6.3). T.1 enseigne la lecture critique d'un papier et T.2 l'article technique. Ici, on travaille seulement la langue de ces documents : les mots, les phrases, le ton, la voix. Le chapitre 2 de 6.3 résume l'anglais utile pour postuler : réunions, courriels, présentation. Ici, on construit ce niveau pas à pas. Un même texte ou un même entretien simulé sert donc de preuve dans les deux modules.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `situer-son-niveau` | Situer son niveau avec la grille européenne, de A1 à C2 | O1 |
| 1 | `faux-amis` | Mots transparents et faux amis du métier : library, actually, eventually | O1 |
| 1 | `demonter-une-phrase` | Démonter une phrase technique : qui fait quoi | O1 |
| 1 | `message-d-erreur-anglais` | Lire un message d'erreur en anglais, mot par mot | O1 |
| 1 | `page-de-reference` | Lire une page de référence : signature, note, avertissement | O1 |
| 1 | `carnet-de-mots` | Un carnet de mots, révisé à intervalles de plus en plus longs | O1 |
| 1 | `traducteur-en-dernier` | Le traducteur en dernier : deviner d'abord, vérifier ensuite | O1 |
| 2 | `phrases-courtes-anglais` | Une phrase, une idée : présent, voix active, mots simples | O2 |
| 2 | `docstring-en-anglais` | Commentaires et docstrings : dire pourquoi, sans traduire le code | O2 |
| 2 | `commit-imperatif` | Le message de commit : un verbe à l'impératif | O2 |
| 2 | `readme-en-anglais` | Les phrases types d'un README : ce que ça fait, comment l'installer | O2 |
| 2 | `issue-en-anglais` | Demander et signaler poliment dans une issue ou une pull request | O2 |
| 2 | `erreurs-de-francophone` | Les erreurs fréquentes d'un francophone : articles, temps, ordre des mots | O2 |
| 2 | `correction-expliquee` | Faire corriger son texte par l'agent IA, et noter la règle | O2 |
| 3 | `ecouter-trois-fois` | Écouter trois fois : le sujet, les idées, les détails | O3 |
| 3 | `anglais-du-monde` | Des accents du monde entier : Lagos, Nairobi, Bangalore, Chicago | O3 |
| 3 | `transcrire-comparer` | Transcrire une minute, puis comparer au texte | O3 |
| 3 | `mots-mal-prononces` | Les mots du métier souvent mal prononcés : cache, queue, epoch | O3 |
| 3 | `accent-tonique` | L'accent tonique : la syllabe qui rend un mot reconnaissable | O3 |
| 3 | `repeter-avec-la-voix` | Répéter juste derrière la voix : le shadowing | O3 |
| 3 | `notes-d-une-conference` | Prendre des notes pendant une conférence ou un podcast, sans tout écrire | O3 |
| 4 | `mots-des-papiers` | Les mots qui reviennent dans tous les papiers | O4 |
| 4 | `phrase-de-quarante-mots` | Une phrase de quarante mots : trouver le verbe principal | O4 |
| 4 | `mots-de-liaison` | However, whereas, hence : suivre le raisonnement | O4 |
| 4 | `force-d-une-affirmation` | May, suggest, show : mesurer la force d'une affirmation | O4 |
| 4 | `deviner-un-mot` | Deviner un mot inconnu par sa forme et son contexte | O4 |
| 4 | `resumer-avec-ses-mots` | Résumer en cinq phrases, sans copier l'abstract | O4 |
| 4 | `un-papier-par-semaine` | Un papier par semaine : compter les mots cherchés et voir le progrès | O4 |
| 5 | `ton-professionnel` | Le ton professionnel : direct, poli, précis | O5 |
| 5 | `design-doc-en-anglais` | Le design doc : contexte, but, ce qu'on ne fera pas | O5 |
| 5 | `ecrire-un-compromis` | Écrire un compromis : at the cost of, in exchange for | O5 |
| 5 | `must-should-may` | MUST, SHOULD, MAY : les mots précis d'une RFC | O5 |
| 5 | `post-mortem-en-anglais` | Le post-mortem : raconter au passé, sans accuser | O5 |
| 5 | `chiffres-en-anglais` | Écrire des chiffres et une incertitude en anglais | O5 |
| 5 | `couper-un-texte` | Relire à voix haute et couper un tiers | O5 |
| 6 | `expliquer-son-code-anglais` | Expliquer son code à voix haute, ligne par ligne | O6 |
| 6 | `parler-sans-lire` | Parler avec des mots-clés, sans texte appris par cœur | O6 |
| 6 | `gagner-du-temps` | Faire répéter, reformuler et prendre le temps de réfléchir | O6 |
| 6 | `presenter-un-projet-anglais` | Présenter un projet en cinq minutes | O6 |
| 6 | `debat-technique` | Débattre : accorder un point, objecter, proposer | O6 |
| 6 | `s-ecouter` | S'enregistrer, se transcrire en local et choisir deux corrections | O6 |
| 6 | `limites-du-juge-ia` | Ce que l'agent IA entend mal : prononciation, ton, silences | O6 |
| 7 | `trouver-son-angle` | Un article : une question, un lecteur, une preuve | O7 |
| 7 | `garder-sa-voix` | Se faire corriger sans perdre sa façon d'écrire | O7 |
| 7 | `article-par-trimestre` | Un article par trimestre : écrire, laisser reposer, corriger, publier | O7 |
| 7 | `penser-a-voix-haute` | Penser à voix haute pendant un problème de conception | O7 |
| 7 | `contrainte-qui-change` | Répondre quand la contrainte change au milieu de l'entretien | O7 |
| 7 | `parler-de-ses-limites` | Dire « je ne sais pas » en anglais, et proposer une vérification | O7 |
| 7 | `reunir-ses-preuves` | Réunir ses preuves et situer son niveau de sortie | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| docstring | A | `docstring-en-anglais` |
| commit | A | `commit-imperatif` |
| README | A | `readme-en-anglais` |
| issue | A | `issue-en-anglais` |
| pull request | A | `issue-en-anglais` |
| shadowing | A | `repeter-avec-la-voix` |
| abstract | A | `resumer-avec-ses-mots` |
| design doc | A | `design-doc-en-anglais` |
| trade-off | A | `ecrire-un-compromis` |
| RFC | A | `must-should-may` |
| post-mortem | A | `post-mortem-en-anglais` |
| transcription (transcript) | B | `s-ecouter` |
| system design | A | `penser-a-voix-haute` |

## Fil rouge et ancrage local

- **Situation** : À Moroni, aux Comores, un laboratoire contrôle la qualité des huiles d'ylang-ylang. Il choisit un logiciel open source pour suivre ses échantillons, dont l'équipe est répartie entre Nairobi, Bangalore et Toronto. Tout s'y passe en anglais : la documentation, les issues, les réunions. Tu commences par lire une page, tu finis par défendre une proposition devant l'équipe.
- **Personnages** : Anissa, technicienne de laboratoire devenue développeuse ; Wanjiru, mainteneuse du projet à Nairobi, jouée par l'agent IA.
- **Données utilisées** : des textes et des enregistrements sous licence ouverte ou du domaine public, gardés dans le dépôt en petits extraits ; le projet open source du fil rouge est inventé.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| T.4-ex01 à ex03 | Lire la documentation | O1 | 1 | non |
| T.4-ex04 à ex07 | Écrire dans un dépôt | O2 | 1 | oui → GRILLE.md (qualité des textes) |
| T.4-ex08 à ex10 | Écouter et prononcer | O3 | 2 | oui → GRILLE.md (prononciation, auto-évaluée) |
| T.4-ex11 à ex13 | Lire un papier | O4 | 2 | oui → GRILLE.md (résumés) |
| T.4-ex14 à ex17 | Écrire des documents d'ingénieur | O5 | 2 | oui → GRILLE.md (documents) |
| T.4-ex18 à ex20 | Parler de son travail | O6 | 3 | oui → GRILLE.md (enregistrements) |
| T.4-ex21 à ex24 | Publier et passer un entretien | O7 | 3 | oui → GRILLE.md (article et entretiens) |
| T.4-ex25 | Exercice clé : un papier, un design doc et un entretien technique en anglais | O4 à O7 | 3 | oui → GRILLE.md (dossier `english/`) |

L'exercice clé reprend le critère de sortie du programme. Il a trois épreuves :

1. **Lecture** : un papier arXiv jamais lu, sans dictionnaire ni traducteur. Tu écris un résumé en anglais, puis tu réponds aux questions de l'agent IA.
2. **Écriture** : un design doc en anglais sur un de tes projets. Tu fournis ta première version, la correction et la version finale.
3. **Oral** : un entretien technique en anglais avec l'agent IA. Une contrainte change en cours de route.

Le dossier `english/` contient les textes, les transcriptions, les retours reçus et ce que tu en as fait. Les tests vérifient ce qui se compte : fichiers présents, dates, longueur, écart entre transcription et référence. Le reste est noté avec `GRILLE.md`. Tout se fait seul : l'agent IA, local ou gratuit, joue le relecteur, le collègue et le recruteur. L'entretien peut se faire à l'écrit et à voix enregistrée, tour par tour, si le PC est lent. Parler avec une personne d'une cohorte ou d'un meetup est un plus, jamais une condition. Un papier par semaine et un article par trimestre sont des rythmes conseillés. À l'étape 0, le chapitre 1 se fait sans assistant IA.

## Épreuve de niveau expert

**Épreuve** : ton design doc reçoit trois commentaires en anglais : un malentendu, une vraie faille et un désaccord de goût. Répondre à chacun par écrit, corriger le document, puis défendre la version finale à l'oral. L'agent IA joue une collègue pressée, qui répond par des relances courtes et insistantes.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La phrase du document qui a causé le malentendu, et pourquoi elle était ambiguë |
| Comparer | Deux formulations d'un même compromis, avec la nuance que chacune ajoute ou retire |
| Choisir | Les commentaires acceptés et refusés, avec une réponse polie et argumentée |
| Maintenir | Les erreurs qui reviennent d'un texte à l'autre, comptées, et le plan pour les corriger |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Lecture régulière et révision espacée | établie | autonome, quelques minutes par jour |
| Transcription et shadowing | établie | autonome, sur de courts extraits fournis |
| Correction écrite par un LLM | récente, utile mais parfois fausse | chaque correction est reliée à une règle vérifiée |
| Évaluation de l'oral par un LLM | expérimentale | transcription locale ; la prononciation n'est pas notée de façon fiable |

## Ressources matérielles

- **RAM maximale** : 4 Go environ avec un petit modèle local ou la transcription ; les deux ne tournent pas en même temps
- **Téléchargements** : un petit modèle de transcription et le modèle local déjà installé à l'étape 3 ; extraits audio fournis, quelques Mo ; taille exacte à mesurer
- **Temps de calcul le plus long** : la transcription d'un enregistrement de cinq minutes sur processeur, à mesurer
- **Matériel** : le micro du PC ou celui d'un téléphone ; aucun achat demandé
- **Dépendances nouvelles** : faster-whisper, le même outil qu'en 3.10, si ce module n'est pas encore fait
- **API payante** : aucune. Un agent en ligne avec une offre gratuite peut servir d'interlocuteur ; l'alternative locale reste toujours possible

## Point de contrôle sécurité et éthique

- Un enregistrement de voix est une donnée personnelle. Il reste sur ton PC ; tu publies seulement ce que tu choisis.
- Un échange avec une autre personne n'est publié qu'avec son accord, ou alors sans son nom.
- Aucun code ou document confidentiel n'est envoyé à un agent en ligne pour être corrigé.
- Un texte traduit ou corrigé par une IA est signalé dans le dossier : les versions avant et après sont gardées.
- Un accent n'est pas une faute. On vise une parole compréhensible, pas l'imitation d'un pays.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Grille des niveaux de langue (Europass)](https://europass.europa.eu/fr/common-european-framework-reference-language-skills) | français | grille d'auto-évaluation | accès libre | Situer son niveau, compétence par compétence. |
| [VOA Learning English](https://learningenglish.voanews.com/) | anglais | textes et audio | domaine public, sauf contenus d'agences | Écouter lentement, avec le texte sous les yeux. |
| [Technical Writing (Google)](https://developers.google.com/tech-writing/one) | anglais | cours | CC BY 4.0 | Des phrases courtes et claires, avec exercices. |
| [Guide de style de Google pour les développeurs](https://developers.google.com/style) | anglais | guide | CC BY 4.0 | Vérifier un mot, un ton, une tournure. |
| [Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/) | anglais | banque de phrases | accès libre | Des tournures pour comparer, nuancer, conclure. |
| [Post-mortem d'exemple (Google SRE)](https://sre.google/sre-book/example-postmortem/) | anglais | chapitre de livre | CC BY-NC-ND 4.0 | Un exemple complet de post-mortem en anglais. |
| [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) | anglais | article | accès libre | Ce qu'un design doc contient, et pourquoi. |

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

- TODO(vérifier) : la règle de validation du niveau C1. Le programme fixe un critère de sortie, sans note ni barème ; aucun certificat officiel n'est délivré. La grille est à écrire et à étalonner sur des rendus annotés.
- TODO(vérifier) : la fiabilité d'un petit modèle local pour corriger l'anglais et mener un entretien, avec un essai mesuré.
- TODO(vérifier) : la taille, la mémoire et la durée du modèle de transcription sur la machine minimale.
- TODO(vérifier) : les extraits audio à fournir avec plusieurs accents, leur licence et leur taille. Pour VOA, vérifier au cas par cas que le contenu ne vient pas d'une agence, et que le site publie encore.
- TODO(vérifier) : les offres gratuites d'agents en ligne, avec la date du relevé.
- TODO(vérifier) : la prononciation des termes du chapitre 3, à aligner avec docs/glossaire.md.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
