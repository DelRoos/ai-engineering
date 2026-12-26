---
id: "3.12"
titre: "Multimodal avancé"
parcours: "03-llm"
promesse: "Ouvrir les modèles qui voient, écoutent et parlent, faire tourner deux systèmes multimodaux sur ton PC et juger ce que valent la vidéo, la 3D et les world models."
question_saut: "Tu sais déjà expliquer comment une image devient des tokens, chercher dans des pages scannées sans OCR et mesurer la latence d'une voix qu'on peut interrompre ?"
qcm: true
prerequis: ["3.3", "3.4", "3.5", "3.8", "3.10"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 3.12 — Multimodal avancé

## Extrait du programme

- **Contenu** : Vision-langage (CLIP, LLaVA, modèles ouverts, alignement, grounding) ; vidéo (compréhension, génération, raisonnement temporel, édition) ; audio (streaming bidirectionnel, diarisation, codecs, voix clonée et éthique) ; 3D (NeRF, Gaussian splatting, raisonnement spatial) ; world models et simulation ; RAG multimodal (documents scannés avec ColPali, images, vidéos, tableaux)
- **Exercice clé** : TP 3.12 : deux expériences multimodales

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Expliquer comment un modèle vision-langage relie une image à du texte, et ce qui le distingue d'un LLM. | ex01 à ex04, exercice clé (ex29), qcm |
| O2 | Choisir un modèle vision-langage ouvert, le faire tourner en local et mesurer ses erreurs. | ex05 à ex07, exercice clé (ex29), qcm |
| O3 | Construire et évaluer un RAG multimodal qui cite la page utilisée. | ex08 à ex11, exercice clé (ex29), qcm |
| O4 | Tester ce qu'un modèle retient de l'ordre d'une vidéo, et expliquer la génération et l'édition. | ex12 à ex14, qcm |
| O5 | Expliquer un codec neuronal, mesurer une diarisation et fixer des règles pour une voix clonée. | ex15 à ex18, qcm |
| O6 | Construire un pipeline vocal qui accepte l'interruption et mesurer sa latence. | ex19 à ex22, exercice clé (ex29), qcm |
| O7 | Comparer NeRF et Gaussian splatting, et tester le raisonnement spatial d'un modèle. | ex23 à ex25, qcm |
| O8 | Expliquer un world model et rédiger une lecture critique de 2 ou 3 articles. | ex26 à ex28, exercice clé (ex29), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Comment un modèle de langage voit | 4 |
| 2 | Choisir et vérifier un modèle vision-langage | 3 |
| 3 | Le RAG multimodal | 4 |
| 4 | La vidéo | 3 |
| 5 | Le son en tokens et les voix | 4 |
| 6 | Une conversation vocale en streaming | 4 |
| 7 | La 3D et l'espace | 3 |
| 8 | World models et simulation | 4 |

## Notions, dans l'ordre

Le module 3.10 a appris à utiliser ces modèles : questionner une image, transcrire, synthétiser, choisir une architecture vocale. Les modules 3.3 et 3.4 ont présenté l'interaction tardive et ColPali. Ici, on ouvre les modèles pour voir comment ils sont faits, on construit deux systèmes complets et on les mesure. La 3D et les world models sont nouveaux.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `clip-contrastif` | CLIP de l'intérieur : rapprocher l'image de sa légende | O1 |
| 1 | `classer-sans-exemple` | Classer une image sans exemple, et les limites de CLIP | O1 |
| 1 | `image-en-tokens` | D'une image à une suite de tokens | O1 |
| 1 | `projecteur-llava` | LLaVA : un projecteur entre la vision et le langage | O1 |
| 1 | `instruction-visuelle` | Apprendre à répondre sur une image : l'instruction tuning visuel | O1 |
| 1 | `vlm-ou-llm` | Ce qui distingue un modèle vision-langage d'un LLM | O1 |
| 2 | `choisir-vlm-ouvert` | Choisir un modèle ouvert : taille, langue, licence | O2 |
| 2 | `vlm-quantifie` | Faire tourner un modèle vision-langage quantifié | O2 |
| 2 | `resolution-et-cout` | Résolution, nombre de tokens et temps de réponse | O2 |
| 2 | `grounding` | Le grounding : montrer où, et pas seulement dire quoi | O2 |
| 2 | `hallucinations-visuelles` | Le modèle décrit ce qu'il n'a pas vu | O2 |
| 2 | `alignement-visuel` | Aligner un modèle sur l'image : préférences et vérification | O2 |
| 3 | `texte-ou-image` | OCR ou image de page : choisir pour chaque document | O3 |
| 3 | `colpali-detail` | ColPali pas à pas : un vecteur par zone de la page | O3 |
| 3 | `cout-index-visuel` | La taille d'un index visuel, et comment la réduire | O3 |
| 3 | `rag-tableaux-scannes` | Répondre à partir d'un tableau scanné | O3 |
| 3 | `rag-photos` | Chercher dans des photos et des schémas | O3 |
| 3 | `rag-videos` | Chercher un passage dans une vidéo | O3 |
| 3 | `citer-la-page` | Citer la page et montrer la zone utilisée | O3 |
| 3 | `evaluer-rag-visuel` | Évaluer séparément la recherche et la lecture | O3 |
| 4 | `tokens-video` | Combien de tokens pour une minute de vidéo ? | O4 |
| 4 | `ordre-des-images` | Le modèle suit-il l'ordre ? Le test des images mélangées | O4 |
| 4 | `localiser-un-moment` | Trouver quand un événement se produit | O4 |
| 4 | `generer-video` | Générer une vidéo : la diffusion dans l'espace et le temps | O4 |
| 4 | `coherence-temporelle` | Garder le même objet d'une image à l'autre | O4 |
| 4 | `editer-video` | Modifier une vidéo sans toucher au reste | O4 |
| 4 | `evaluer-video` | Évaluer une vidéo générée et signaler son origine | O4 |
| 5 | `codec-neuronal` | Le codec neuronal : compresser le son en codes | O5 |
| 5 | `quantification-residuelle` | Coder ce qui reste : la quantification résiduelle | O5 |
| 5 | `parler-en-tokens` | Un modèle de langue qui prédit du son | O5 |
| 5 | `chaine-diarisation` | Ouvrir une diarisation : segments, empreintes, groupes | O5 |
| 5 | `erreur-diarisation` | Mesurer une diarisation quand les voix se chevauchent | O5 |
| 5 | `voix-clonee` | Comment un modèle imite une voix avec un court extrait | O5 |
| 5 | `consentement-vocal` | Voix clonée : consentement, refus et traçabilité | O5 |
| 6 | `flux-bidirectionnel` | Écouter et parler en même temps | O6 |
| 6 | `detecter-la-parole` | Détecter la parole : le VAD | O6 |
| 6 | `transcrire-en-continu` | Transcrire un son qui n'est pas fini | O6 |
| 6 | `accepter-interruption` | Se taire quand on est interrompu : le barge-in | O6 |
| 6 | `echo-du-haut-parleur` | Le système qui s'entend parler : l'écho | O6 |
| 6 | `budget-latence` | Le budget de latence, étape par étape | O6 |
| 6 | `mesurer-conversation` | Mesurer de bout en bout, sans se tromper d'horloge | O6 |
| 7 | `photos-vers-3d` | De plusieurs photos à une scène : la position des caméras | O7 |
| 7 | `rendu-volumique` | Le rendu volumique : additionner le long d'un rayon | O7 |
| 7 | `nerf` | NeRF : une scène dans un petit réseau | O7 |
| 7 | `gaussian-splatting` | Gaussian splatting : une scène en millions de taches | O7 |
| 7 | `nerf-ou-gaussiennes` | Comparer les deux : qualité, vitesse, mémoire | O7 |
| 7 | `raisonnement-spatial` | Gauche, derrière, plus loin : tester le raisonnement spatial | O7 |
| 8 | `world-model` | Un world model : prévoir ce qu'une action va changer | O8 |
| 8 | `apprendre-la-dynamique` | Apprendre la suite dans un petit monde simulé | O8 |
| 8 | `predire-sans-pixels` | Prédire des pixels ou une représentation : l'idée de JEPA | O8 |
| 8 | `planifier-en-imagination` | Planifier en essayant dans sa tête | O8 |
| 8 | `simulation-et-realite` | Quand la simulation s'écarte du réel | O8 |
| 8 | `lire-world-models` | Lire un article sur les world models sans croire la démo | O8 |
| 8 | `rapport-multimodal` | Rendre deux expériences rejouables et une synthèse | O8 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| modèle vision-langage (vision-language model, VLM) | B | `vlm-ou-llm` |
| projecteur (projector) | B | `projecteur-llava` |
| grounding | A | `grounding` |
| hallucination | B | `hallucinations-visuelles` |
| embedding | A | `colpali-detail` |
| codec neuronal (neural codec) | B | `codec-neuronal` |
| diarisation (diarization) | B | `chaine-diarisation` |
| streaming | A | `transcrire-en-continu` |
| VAD (voice activity detection) | A | `detecter-la-parole` |
| barge-in | A | `accepter-interruption` |
| NeRF | A | `nerf` |
| Gaussian splatting | A | `gaussian-splatting` |
| world model | A | `world-model` |

## Fil rouge et ancrage local

- **Situation** : À Bujumbura, une usine de traitement du café garde trente ans de fiches d'entretien scannées, avec des tableaux et des notes à la main. Les techniciens veulent poser une question à voix haute pendant une réparation, et couper l'assistant quand il parle trop. La direction demande aussi si la vidéo et la 3D valent un achat. Tu construis deux prototypes, puis tu donnes un avis mesuré.
- **Personnages** : Divine, responsable de la maintenance ; Égide, technicien.
- **Données utilisées** : fiches d'entretien fictives, imprimées puis dégradées par un script pour imiter un scan ; courts enregistrements lus par des volontaires, avec accord écrit ; petites scènes 3D et vidéos produites par un script. Taille à mesurer.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 3.12-ex01 à ex04 | Comment un modèle de langage voit | O1 | 2 | non |
| 3.12-ex05 à ex07 | Choisir et vérifier un modèle vision-langage | O2 | 2 | non |
| 3.12-ex08 à ex11 | Le RAG multimodal | O3 | 3 | non |
| 3.12-ex12 à ex14 | La vidéo | O4 | 2 | non |
| 3.12-ex15 à ex18 | Le son en tokens et les voix | O5 | 3 | non |
| 3.12-ex19 à ex22 | Une conversation vocale en streaming | O6 | 3 | non |
| 3.12-ex23 à ex25 | La 3D et l'espace | O7 | 3 | non |
| 3.12-ex26 à ex28 | World models et simulation | O8 | 3 | non |
| 3.12-ex29 | Exercice clé : deux expériences multimodales | O1, O2, O3, O6, O8 | 3 | oui → GRILLE.md (PAPER_NOTES.md et démo vidéo) |

L'exercice clé est le TP 3.12 du programme. Partie A : le modèle vision-langage d'environ 2 milliards de paramètres est quantifié en 4 bits ; un modèle 7B reste une option. L'index visuel est calculé une fois, puis enregistré. Les deux modèles ne sont pas chargés en même temps. Partie B : la réponse vient d'un petit jeu de réponses préparées, pour mesurer l'audio seul ; ajouter un LLM local est une option, avec sa latence notée à part. Un fichier son fourni remplace le micro si besoin, et permet de rejouer la même interruption. Lecture : `PAPER_NOTES.md` est rédigé en anglais, selon le palier de l'étape 3. La démo est un court enregistrement vidéo de l'écran, avec le son, gardé en local : la publier est facultatif. Livrable : `multimodal-advanced/`, avec les notebooks, `PAPER_NOTES.md` et la démo vidéo. Les tests automatiques utilisent des sorties enregistrées, sans charger les modèles.

## Épreuve de niveau expert

**Épreuve** : un fournisseur propose à l'usine un « modèle unique » qui lit les fiches, écoute et parle. Seules sa démo filmée et une page de résultats sont disponibles. À partir de tes deux prototypes, dire s'il faut l'acheter, garder deux systèmes séparés ou revenir à l'OCR.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Les échecs du prototype classés par cause : page mal trouvée, page mal lue, parole mal transcrite, coupure trop tardive |
| Comparer | OCR et recherche visuelle sur les mêmes pages et les mêmes questions, à mémoire égale, avec intervalles de confiance |
| Choisir | Une recommandation par type de document et d'usage, avec ce que la démo du fournisseur ne prouve pas et le test à lui demander |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| CLIP et modèles de type LLaVA | établie | petit modèle quantifié en local ; entraînement étudié en miniature |
| Recherche visuelle de type ColPali | établie, index volumineux | petit modèle sur quelques dizaines de pages |
| Détection de parole, streaming et interruption | établie | autonome, en local |
| Modèle vocal qui écoute et parle en même temps | récente | lecture critique et mesures publiées |
| Codecs neuronaux et diarisation | établie | essai local sur de courts extraits |
| Génération et édition de vidéo | coûteuse, évolue vite | miniature sur de très petites images, puis lecture critique |
| NeRF et Gaussian splatting | établie, coûteuse sans GPU | scène miniature ; scène réelle en option sur GPU gratuit |
| World models | expérimentale | petit monde simulé et lecture de 2 ou 3 articles |

## Ressources matérielles

- **RAM maximale** : 6 Go visés, un seul gros modèle chargé à la fois ; à mesurer à l'étape 2 du circuit
- **Téléchargements** : environ 2,1 Go pour l'exercice clé, à étaler sur deux semaines avec un forfait de 2 Go. S'y ajoutent, selon les choix, CLIP (ViT-B/32 : 0,6 Go) et un codec neuronal (EnCodec 24 kHz : 0,09 Go ; Mimi : 0,39 Go), sauf si des sorties enregistrées sont fournies. Tailles lues sur Hugging Face le 26 décembre 2026 : Qwen3-VL-2B en 4 bits et sa partie vision en 8 bits, 1,55 Go ; colSmol-256M, 0,5 Go. Whisper small (0,48 Go) vient du module 3.10 ; Whisper tiny (0,08 Go) suffit pour un essai
- **Temps de calcul le plus long** : l'index visuel des pages scannées et les réponses sur image, à mesurer sur 4 cœurs ; un index déjà calculé est fourni
- **Dépendances nouvelles** : un détecteur de parole léger et la bibliothèque de recherche visuelle, tailles à mesurer ; llama.cpp vient du module 3.8
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Aucune voix réelle n'est clonée sans accord écrit, limité à un usage et retirable. L'exercice utilise la voix de l'apprenant ou une voix de synthèse.
- Une image, une page scannée ou un son peut contenir une consigne cachée : le modèle la traite comme une donnée, et l'apprenant teste ce cas sur son propre système.
- Le micro n'enregistre rien par défaut ; un signal visible indique quand il écoute.
- Une image, une voix ou une vidéo générée est signalée comme telle.
- Une réponse sur l'entretien d'une machine montre la page source : le technicien vérifie avant d'agir.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Le cours audio de Hugging Face](https://huggingface.co/learn/audio-course/fr/chapter0/introduction) | français | cours | accès libre | Revoir le son, la transcription et la synthèse. |
| [Livre blanc de la CNIL sur les assistants vocaux](https://www.cnil.fr/fr/votre-ecoute-la-cnil-publie-son-livre-blanc-sur-les-assistants-vocaux) | français | guide | accès libre | Les questions de vie privée que pose une voix. |
| [LLaVA](https://arxiv.org/abs/2304.08485) | anglais | article | CC BY 4.0 | Relier un encodeur d'images à un LLM. |
| [ColPali](https://arxiv.org/abs/2407.01449) | anglais | article | CC0 | La recherche dans des pages sans OCR. |
| [Moshi](https://github.com/kyutai-labs/moshi) | anglais | dépôt | code : MIT et Apache 2.0 ; poids : CC BY 4.0 | Un modèle qui écoute et parle en même temps, et son codec. |
| [3D Gaussian Splatting](https://arxiv.org/abs/2308.04079) | anglais | article | CC BY 4.0 | La méthode, comparée à NeRF par ses auteurs. |
| [World Models](https://worldmodels.github.io/) | anglais | article interactif | CC BY 4.0 | Voir un agent s'entraîner dans son propre modèle du monde. |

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

- TODO(vérifier) : le modèle vision-langage retenu. Qwen3-VL-2B (Apache 2.0) est candidat ; SmolVLM2-2.2B annonce seulement l'anglais. Mesurer la qualité en français sur des fiches scannées.
- TODO(vérifier) : la mémoire et la durée de la recherche visuelle avec colSmol-256M (MIT) sur la machine minimale, et sa qualité en français.
- TODO(vérifier) : le total des téléchargements, avec CLIP, le codec, le détecteur de parole et la voix de synthèse retenus.
- TODO(vérifier) : la latence de Whisper et de la synthèse vocale en streaming, avec 2 puis 4 cœurs, et l'accès au micro sous WSL.
- TODO(vérifier) : le moteur de synthèse vocale. Le dépôt Piper cité en 3.10 annonce que son développement a déménagé, et le nouveau dépôt est sous licence GPL-3.0.
- TODO(vérifier) : l'outil de diarisation. Le modèle pyannote community-1 (CC BY 4.0) demande un compte et l'accord sur des conditions : prévoir des sorties fournies ou un outil sans compte.
- TODO(vérifier) : le code officiel de Gaussian splatting a sa propre licence, non MIT ; la miniature du cours est écrite de zéro.
- TODO(vérifier) : les règles sur la voix clonée et le marquage des contenus générés, à dater avec le module 5.3.
- TODO(vérifier) : les 2 ou 3 articles récents sur les world models, à choisir à la date du cours.
- TODO(vérifier) : la taille du module (8 chapitres, 54 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : la catégorie de « modèle vision-langage » : B ici, car le cours emploie le terme français, mais A dans la fiche 3.10. À trancher dans docs/glossaire.md, puis à aligner dans les deux fiches.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
