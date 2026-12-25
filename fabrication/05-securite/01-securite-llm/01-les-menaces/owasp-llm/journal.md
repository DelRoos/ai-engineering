# Journal de bord — 5.1 / owasp-llm

## Recherche — 2026-11-26

### Décisions
- **Vérifier la version réellement à jour du Top 10 OWASP LLM (2026 vs 2025).** La fiche du module (`05-securite/01-securite-llm/fiche.md`) mentionne l'édition 2025 et porte un `TODO(vérifier) : version du Top 10 OWASP à jour à la rédaction`. Les recherches montrent qu'une **édition 2026** du *OWASP Top 10 for LLM Applications* a été publiée (annoncée en août 2026), avec un reclassement notable et l'élargissement de *System Prompt Leakage* en *Hidden Context Exposure*. J'ai donc retenu à la fois la page principale (`genai.owasp.org/llm-top-10/`), la page dédiée à l'édition 2026 (`genai.owasp.org/resource/owasp-genai-llm-top-10-2026/`), le dépôt GitHub actif (`github.com/GenAI-Security-Project/GenAI-LLM-Top10`) et la page de l'édition 2025 (`genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/`) afin que le pilote récupère le texte exact des deux éditions et permette d'expliquer l'évolution sans ambiguïté.
- **Inclure le Top 10 OWASP pour les applications agentiques (2026).** Le projet OWASP GenAI publie désormais une liste distincte pour les agents autonomes (`ASI01` à `ASI10`, `genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/`). Comme le fil rouge du module 5.1 porte sur un agent agricole avec RAG et outils, distinguer clairement le Top 10 LLM du Top 10 Agentic évitera toute confusion chez Awa.
- **Couvrir le statut exact d'un « Top 10 OWASP » et la comparaison avec la sécurité web.** J'ai retenu `owasp.org/about/`, `owasp.org/www-project-top-ten/` et `owaspai.org/docs/ai_security_overview/` pour prouver à partir de sources primaires ce qu'est l'OWASP, pourquoi un Top 10 est un document de sensibilisation (et non une norme exhaustive) et pourquoi la sécurité conventionnelle reste indispensable à côté des risques propres aux LLM.
- **Compléter par une analyse technique indépendante de l'édition 2026.** J'ai retenu l'article d'Aembit (`aembit.io/blog/owasp-top-10-for-llm-applications-2026-what-changed-and-why/`) pour croiser l'explication des changements entre 2025 et 2026 et des implications pratiques sur les agents.
- **Ajouter des sources officielles francophones sur deux domaines indépendants.** L'OWASP publie ses mises à jour techniques d'abord en anglais. J'ai retenu les deux guides officiels de l'ANSSI (`messervices.cyber.gouv.fr` : guide IA générative 2024 et complément RAG d'octobre 2026) ainsi que la FAQ officielle de la CNIL (`cnil.fr`) pour disposer d'une terminologie française fiable et de ressources institutionnelles francophones complémentaires.
- **Rester dans la limite de 12 pages candidates avec au moins 3 sources par question**, afin d'assurer la redondance en cas d'erreur 404 ou de blocage lors de la lecture par le pilote.

### Écarté
- **Articles `medium.com` et `zyrosite.com`** : écartés car plateformes de billets communautaires ou sites secondaires sans autorité éditoriale garantie, alors que les pages officielles de l'OWASP sont disponibles.
- **`https://www.imperva.com/blog/owasp-llm-top-10-2026-what-changed-and-why/`** : envisagé comme analyse experte, puis écarté au profit d'`aembit.io` (pour rester à 12 pages et parce que les sites d'éditeurs de WAF bloquent fréquemment la récupération automatique de pages).
- **`https://setexe.com/owasp-top-10-for-llm-applications-explained/` et `https://zerotb.com/blog/owasp-llm-top-10-2026-risks-and-controls/`** : écartés car blogs commerciaux moins établis que les sources primaires OWASP et l'analyse Aembit retenue.
- **`https://github.com/OWASP/www-project-top-10-for-large-language-model-applications`** : dépôt officiellement archivé pour les anciennes versions ; écarté au profit du dépôt actif `GenAI-Security-Project/GenAI-LLM-Top10` et de la page officielle `owasp-top-10-for-llm-applications-2025/` pour ne pas dépasser 12 pages.
- **`https://owasp.org/www-project-top-10-for-large-language-model-applications/`** : page de renvoi vers `genai.owasp.org`, redondante avec `https://genai.owasp.org/llm-top-10/`.
- **`https://www.ibm.com/fr-fr/topics/prompt-injection`** : centrée uniquement sur l'injection de prompt (traitée en détail au chapitre 2), donc trop étroite pour cette leçon d'ensemble sur tout le Top 10.
- **URL de PDF ANSSI (`ssi.gouv.fr/uploads/...`)** : le domaine historique `ssi.gouv.fr` a migré vers `cyber.gouv.fr` / `messervices.cyber.gouv.fr` ; j'ai préféré les pages officielles actuelles sur `messervices.cyber.gouv.fr` afin d'éviter un lien obsolète.

### Doutes
- **Détail exact des pages de l'édition 2026 sur `genai.owasp.org` et GitHub.** Les résumés de recherche indiquent une édition 2026 publiée en août 2026 (`LLM01:2026` à `LLM10:2026`), mais le texte exact des pages n'a pas encore été lu. Il faudra vérifier à l'étape d'extraction si les 10 descriptions complètes sont directement présentes sur `genai.owasp.org/llm-top-10/` ou `genai.owasp.org/resource/owasp-genai-llm-top-10-2026/`, ou s'il faudra cibler des sous-pages précises (par exemple les pages individuelles `llmrisk/` ou les fichiers Markdown dans `GenAI-Security-Project/GenAI-LLM-Top10`).
- **Accessibilité technique de `messervices.cyber.gouv.fr` et `aembit.io`.** Je ne sais pas si les pages de présentation de l'ANSSI sur `messervices.cyber.gouv.fr` contiennent suffisamment de contenu textuel en HTML (ou seulement un lien vers le PDF), ni si le site charge son contenu en JavaScript. Si le texte récupéré est trop pauvre, il faudra ajouter les liens PDF directs ou une autre source francophone à l'étape suivante.
- **Existence d'une traduction française officielle des éditions 2025 ou 2026 par l'OWASP.** Les recherches suggèrent que la documentation de référence 2025/2026 est d'abord publiée en anglais et que seules certaines ressources communautaires antérieures ou listes de gouvernance ont été traduites ; cela devra être confirmé à la lecture des pages OWASP et du dépôt GitHub.
- **Écart éventuel avec `fiche.md`.** La fiche mentionne encore « édition 2025 » dans le tableau des ressources externes avec un `TODO(vérifier)` sur la version à jour. Une fois le texte officiel 2026 lu et vérifié, il faudra décider si la leçon présente l'édition 2026 comme référence principale tout en mentionnant les changements par rapport à 2025 (et signaler la mise à jour à faire dans `fiche.md`).

## Extraction — 2026-11-26

### Décisions
- **Prendre l'édition 2026 comme référence officielle principale tout en conservant les repères 2025.** Les fichiers lus (`github.com/GenAI-Security-Project/GenAI-LLM-Top10` et `genai.owasp.org/resource/owasp-genai-llm-top-10-2026/`) confirment que l'édition 2026 est la version publiée en vigueur (août 2026, licence CC BY-SA 4.0) avec la liste exacte `LLM01:2026` à `LLM10:2026`. Les rangs clés de l'édition 2025 (`LLM05:2025`, `LLM06:2025`, `LLM07:2025`, `LLM10:2025`) ont aussi été extraits depuis `genai.owasp.org/llm-top-10/` pour permettre d'expliquer la migration des numéros que l'apprenant rencontre encore sur le web.
- **S'appuyer sur le OWASP AI Exchange (`owaspai.org/docs/ai_security_overview/`) pour les mécanismes techniques, le RAG, les agents et les limites.** Cette source primaire (licence CC0 1.0) mappe explicitement les risques de l'édition 2026 (`OWASP for LLM TOP 10 (2026)`) et fournit des citations directes sur le RAG (canal d'entrée invisible, injection indirecte, ACL vectorielles, inversion d'embeddings), les agents (« lethal trifecta », rayon d'impact, contrôle d'accès hors du prompt) et les limites d'un Top 10 (volontairement incomplet, complémentarité avec OWASP AISVS et sécurité logicielle classique, contrôles surestimés).
- **Retenir les deux sources francophones institutionnelles réellement lues (ANSSI 2024 et CNIL 2024).** La page ANSSI sur les systèmes d'IA générative et la FAQ complète de la CNIL couvrent le périmètre sécurité d'architecture, la gouvernance, le RAG et les modes de déploiement.
- **Signaler la question 3 comme incomplète (`questions_sans_source: [3]`) et ajouter 3 sources canoniques GitHub dans `candidats.yaml`.** Toutes les pages lues ne contiennent aucune description du mécanisme ni d'exemples de `LLM08:2026 Hidden Context Exposure` (seul son intitulé apparaît dans le README racine), et les raisons détaillées des évolutions 2025 → 2026 ne sont pas dans les pages récupérées. J'ai ajouté les URL brutes officielles de `2026/README.md`, `2026/final/LLM00_Preface.md` et `2026/final/LLM08_HiddenContextExposure.md` dans `candidats.yaml` pour que le pilote les lise au tour suivant.

### Écarté
- **`https://aembit.io/blog/owasp-top-10-for-llm-applications-2026-what-changed-and-why/`** : écartée car non lue (`HTTP Error 404: Not Found` dans `pages.yaml`).
- **`https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative-a-enrichissement-contextuel-rag`** : écartée car le fichier téléchargé (`b7e3fa84abb78e48.txt`) renvoie uniquement « Guide introuvable ». Je n'ai pas ajouté de nouvelle URL pour ce guide ANSSI RAG car la recherche web ne retournait que des liens de redirection sans exposer le slug canonique exact (règle d'interdiction d'inventer une URL).
- **Section « Copyright » et tableau NCSC/CISA de `owaspai.org/docs/ai_security_overview/`** : hors périmètre direct des objectifs de cette leçon sur le Top 10 OWASP LLM.
- **Mention d'une absence de traduction française sur `genai.owasp.org/llm-top-10/`** : écartée car la page d'archive est paginée (23 pages) et seule la première page a été récupérée ; affirmer l'absence de traduction française serait non prouvé.

### Doutes
- **Contradiction mineure de date de publication (3 août 2026 vs 4 août 2026).** La page `genai.owasp.org/resource/owasp-genai-llm-top-10-2026/` affiche `August 3, 2026`, tandis que le dépôt GitHub `GenAI-Security-Project/GenAI-LLM-Top10` indique `Current release: 2026 — published August 4, 2026.`. Les deux dates de publication sont consignées dans `sources.yaml` (métadonnées des sources) ; la préface canonique `LLM00_Preface.md` permettra de vérifier quelle date figure dans le document officiel lui-même (probablement un décalage de fuseau horaire ou de mise en ligne).
- **Couverture incomplète de la question 3 (et partiellement de la question 2) tant que les fichiers canoniques 2026 ne sont pas lus.** Il manque encore la définition officielle, le mécanisme et des exemples concrets de `LLM08:2026 Hidden Context Exposure`, ainsi que les critères exacts de pondération et d'évolution des rangs entre 2025 et 2026. Les 3 fichiers canoniques ajoutés à `candidats.yaml` (`2026/README.md`, `2026/final/LLM00_Preface.md`, `2026/final/LLM08_HiddenContextExposure.md`) visent à combler ce manque au tour suivant.
- **Accès à la page exacte du guide ANSSI RAG.** La recherche confirme l'existence d'un guide ANSSI sur les systèmes d'IA générative à enrichissement contextuel (RAG), mais son URL exacte non redirigée n'a pas pu être confirmée depuis les résultats de recherche ; il ne sera donc pas cité tant qu'une URL valide n'est pas lue par le pilote.
- **Détail des 10 risques `ASI01` à `ASI10` du Top 10 Agentic 2026.** La page `owasp-top-10-for-agentic-applications-for-2026/` lue ne fournit que le résumé général (et pas la liste `ASI01`–`ASI10`). Pour cette leçon (qui porte sur le Top 10 LLM), le résumé suffit probablement pour situer la frontière entre les deux listes, mais il faudra veiller à ne citer aucun identifiant `ASI` non sourcé lors de la rédaction.

## Correction 1 — 2026-11-26

### Défauts du rapport et corrections appliquées
- **Bloquant `question-sans-fait` (question 3)** :
  - *Cause* : au tour précédent, `questions_sans_source: [3]` était laissé ouvert car aucune page alors lue ne décrivait le mécanisme ni des exemples concrets de `LLM08:2026 Hidden Context Exposure`.
  - *Changement* : le pilote ayant maintenant lu les trois fichiers canoniques de l'édition 2026 (`2026/README.md`, `2026/final/LLM00_Preface.md` et `2026/final/LLM08_HiddenContextExposure.md`), j'ai lu ces trois fichiers en entier, ajouté les trois sources dans `sources.yaml` (`owasp-llm-2026-readme`, `owasp-llm-2026-preface`, `owasp-llm08-2026`), extrait 19 nouveaux faits vérifiés (`f60` à `f78`) couvrant la méthodologie 2026 (vote à 75 % et corpus de 7 714 incidents / 6 639 classés à 25 %), les mouvements de rang et élargissements de périmètre 2025 → 2026, la frontière exacte entre le Top 10 LLM et le Top 10 Agentic, ainsi que la définition, le périmètre, les 3 scénarios d'attaque et les mesures de prévention de `LLM08:2026 Hidden Context Exposure`. Les 10 risques `LLM01:2026` à `LLM10:2026` sont désormais entièrement couverts et `questions_sans_source` est passé à `[]`.
- **Alerte `page-illisible` (`https://aembit.io/blog/owasp-top-10-for-llm-applications-2026-what-changed-and-why/`)** :
  - *Cause* : la page renvoyait une erreur HTTP 404.
  - *Changement* : retirée de `candidats.yaml`. Son rôle (expliquer les évolutions entre 2025 et 2026) est désormais mieux couvert par la source primaire officielle `2026/final/LLM00_Preface.md`.
- **Alerte `page-vide` (`https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative-a-enrichissement-contextuel-rag`)** :
  - *Cause* : l'URL retournait une page « Guide introuvable » de 342 caractères.
  - *Changement* : retirée de `candidats.yaml`. La question 6 reste couverte par les deux sources institutionnelles francophones lues et complètes : le guide ANSSI IA générative (`anssi-guide-ia-generative`) et la FAQ CNIL (`cnil-faq-ia-generative`), qui traite explicitement du déploiement RAG et renvoie aux recommandations de l'ANSSI.
- **Alertes de trace (`doute`, `memoire`, `contournement`)** :
  - *Cause* : les alertes de trace portaient sur le doute alors légitime sur `LLM08:2026` (désormais résolu par la lecture de `LLM08_HiddenContextExposure.md`) et sur des formulations du tour précédent expliquant le refus d'utiliser des informations non lues.
  - *Changement* : tous les nouveaux faits et métadonnées de ce tour proviennent uniquement des fichiers lus dans `pages/`, avec citations exactes mot pour mot.

### Décisions
- **Conserver toutes les autres sources déjà validées dans `sources.yaml`** : aucune de leurs citations n'avait d'erreur et chaque source apporte des faits distincts utiles au plan de la leçon.
- **Documenter l'écart de date de publication (3 août vs 4 août 2026)** : le dépôt GitHub racine (`84eccfc4ea9056fa.txt`) et `2026/README.md` (`2b1239b1ac09eb80.txt`) indiquent tous deux le **4 août 2026**, tandis que la fiche web `genai.owasp.org/resource/owasp-genai-llm-top-10-2026/` (`e8d5ce99f1689f73.txt`) affiche **August 3, 2026** (sans doute un décalage de fuseau horaire ou de mise en ligne). Les deux dates sont conservées dans les métadonnées des sources correspondantes.

### Écarté
- **Ajout de fiches individuelles supplémentaires (`LLM01`–`LLM07`, `LLM09`–`LLM10`)** : non nécessaire pour cette leçon d'ensemble sur le Top 10, car les mécanismes, périmètres 2026 et exemples concrets de chacun des 10 risques sont déjà sourcés dans `owasp-llm-2026-preface`, `owasp-llm08-2026`, `owasp-ai-exchange-overview` et `owasp-genai-llm-top10-github`. Les chapitres suivants du module approfondiront l'injection de prompt, la fuite de données et la limitation des outils.

### Doutes
- Aucun blocage ni manque de source ne subsiste pour répondre aux 6 questions de la leçon. Deux points de vigilance éditoriale restent à garder en tête lors du plan et de la rédaction :
  1. Mentionner « août 2026 » (ou préciser la date officielle du 4 août 2026 selon le dépôt canonique) pour éviter toute confusion liée à l'écart d'un jour avec la page web `genai.owasp.org`.
  2. Ne pas mentionner les identifiants individuels du Top 10 Agentic (non listés dans les pages lues), ni le guide ANSSI RAG tant que son URL canonique n'est pas lue ; s'en tenir aux deux sources francophones effectivement lues (guide ANSSI 2024 et FAQ CNIL 2024).


## Plan — 2026-11-26

### Décisions
- **Centrer toute la leçon sur une seule idée nouvelle** : le Top 10 OWASP pour les applications LLM (édition 2026) sert de grille de lecture structurée des 10 risques propres aux applications intégrant un LLM, guidée par un principe unique issu de la préface 2026 (`f62`) — ne pas chercher un modèle infaillible, mais concevoir le système autour de lui pour que rien d'important ne casse lorsqu'il est trompé.
- **Regrouper les 10 risques en trois zones de l'application** (entrées et contexte caché ; données, modèles et vecteurs ; actions, sorties et ressources) plutôt que de les réciter comme une liste plate de 1 à 10, afin qu'Awa puisse les relier directement aux composants d'une application RAG/agentique (déjà vus en 3.4, 3.6 et 4.2) tout en gardant les identifiants officiels `LLM01:2026` à `LLM10:2026`.
- **Utiliser l'édition 2026 comme référence principale tout en donnant les repères clés de 2025** (`f9`, `f14`–`f17`, `f68`, `f69`) : l'édition 2026 est la version officielle en vigueur depuis août 2026, mais l'édition 2025 reste très citée dans la littérature (et mentionnée avec un `TODO(vérifier)` dans `fiche.md`). Donner les principaux changements de rang et de nom évite à Awa toute confusion lorsqu'elle lit d'autres ressources.
- **Concevoir un exemple Python court (~15 lignes) exécutable sur le fil rouge de Korhogo** : quatre incidents réalistes de l'agent agricole (document piégé dans le RAG, envoi automatique sans validation, absence de droits d'accès par document dans la base vectorielle, identifiant d'outil dans le prompt système) sont associés à leurs codes `LLM0x:2026` et triés par rang. Le mini-exercice couvre les autres risques majeurs (`LLM04`, `LLM06`, `LLM07`, `LLM10`) plus une question de raisonnement sur l'inefficacité du prompt système comme contrôle d'accès (`f48`, `f74`, `f78`), afin que l'ensemble exemple + mini-exercice fasse pratiquer presque tout le Top 10.
- **Garder `notions_prealables: []` et `termes_nouveaux` limité à `OWASP` (catégorie A)** : cette leçon est la première du module 5.1 (aucune notion précédente du module n'existe), et la fiche attribue `OWASP (A)` à `owasp-llm` tandis que les autres termes de sécurité (`modèle de menace`, `injection de prompt`, `moindre privilège`, `red teaming`) sont attribués aux leçons suivantes.
- **Garder le Top 10 Agentic, la méthodologie 2026 et les guides ANSSI/CNIL comme bornes de périmètre** : ils situent clairement ce que couvre et ne couvre pas le Top 10 LLM sans transformer la leçon en deux notions distinctes.

### Écarté
- **Le concept de « lethal trifecta » (`f40`)** : écarté de cette première leçon pour ne pas introduire un terme anglais supplémentaire hors glossaire alors que le module prévoit des leçons dédiées à la surface d'attaque (`surface-attaque`) et aux outils dangereux (`outils-dangereux`).
- **Les limites détaillées de la détection d'instructions malveillantes et de la supervision humaine (`f49`, `f51`, `f59`)** : écartées pour garder la leçon centrée sur le panorama OWASP ; elles seront plus pertinentes dans les chapitres 2 (`defenses-injection`) et 5 (`confirmation`).
- **Les scénarios supplémentaires 2 et 3 de `LLM08:2026` (`f76`, `f77`)** : écartés afin de ne pas déséquilibrer le panorama des 10 risques au profit du seul `LLM08`, qui fait l'objet d'une leçon entière au chapitre 3 (`fuite-prompt`).
- **Les détails RGPD/on-premise de la CNIL (`f55`, `f56`), les limites de périmètre de l'ANSSI (`f53`) et la structure interne du dépôt GitHub (`f60`, `f61`)** : écartés de cette leçon d'ensemble (les données personnelles et le déploiement seront traités en `donnees-perso-llm`, et `f13` couvre déjà les correspondances de cadres).
- **L'utilisation d'un exemple purement textuel (`langage: aucun`)** : écartée au profit d'un court script Python exécutable (~15 lignes) qui ancre directement la classification OWASP dans une pratique d'ingénieur et prépare les exercices automatisés du chapitre 1.

### Doutes
- **Longueur de la leçon lors de la rédaction** : couvrir les 10 risques `LLM01:2026` à `LLM10:2026`, la méthodologie 2026, les changements 2025 → 2026, les limites (AISVS, Top 10 Agentic) et les repères francophones (ANSSI/CNIL) dans la cible de 300 à 800 mots par notion (`docs/guide-pedagogique.md` § 2) sera serré. Il faudra veiller lors de la rédaction à utiliser un tableau synthétique très concis pour les 10 risques et à garder les parties 2 et 4 très brèves (quelques phrases chacune) pour ne pas noyer Awa.
- **Écart de version dans `05-securite/01-securite-llm/fiche.md`** : la fiche mentionne encore « édition 2025 » dans le tableau des ressources externes avec un `TODO(vérifier)` sur la version à jour. Le plan s'appuie sur l'édition 2026 officielle (prouvée par `sources.yaml`) ; il faudra que le mainteneur mette à jour `fiche.md` en conséquence.
- **Écart mineur de date de publication (3 août vs 4 août 2026)** : déjà relevé à l'extraction (`owasp-genai-llm-top10-2026` indique le 3 août 2026, le dépôt GitHub officiel `owasp-genai-llm-top10-github` indique le 4 août 2026). Dans le plan, j'ai retenu « août 2026 » ; à la rédaction, si un jour précis est mentionné, il faudra le raccorder explicitement à la source correspondante (`f9`, 4 août 2026).


## Rédaction — 2026-11-26

### Décisions
- **Suivre l'ordre exact de `plan.yaml` en gardant des phrases courtes et des paragraphes aérés** : problème de départ à Korhogo, présentation de l'OWASP (terme nouveau catégorie A) et spécificité des LLM, principe directeur 2026 suivi de l'analogie du guichet de mobile money, méthodologie et évolutions 2025 → 2026 (avec consigne explicite de toujours noter l'année dans le code), panorama des 10 risques regroupés en 3 zones applicatives, limites et périmètre (AISVS, sécurité classique, responsabilité sur modèle hébergé, Top 10 Agentic, correspondances NIST/MITRE ATLAS/CWE, guides ANSSI et CNIL), un seul encadré `<Attention>`, exemple Python autonome exécutable (`audit_owasp.py`), puis mini-exercice et solution.
- **Choisir une liste structurée en trois zones plutôt qu'un tableau large pour les 10 risques** : une liste par zone (« Entrées et contexte caché », « Données, modèles et vecteurs », « Actions, sorties et ressources ») évite les débordements horizontaux sur téléphone tout en conservant chaque identifiant officiel `LLM01:2026` à `LLM10:2026`.
- **Glosser chaque terme technique ou sigle dès sa première apparition** : **OWASP** (catégorie A), LLM, agent, RAG, prompt, fine-tuning, embeddings, hallucination, XSS, alignement, déterministe, ainsi que les sigles institutionnels français ANSSI (cybersécurité) et CNIL (données personnelles) pour qu'Awa à Bafoussam n'ait aucun jargon opaque.
- **Préserver chaque nuance et condition des sources** : « généralement plus dure à sécuriser » (`f7`), « ne protège pas automatiquement » (`f8`), « droits rarement repris » (`f34`), « reconstruction tentée » (`f35`), « pouvant… » (`f23`, `f29`, `f37`, `f58`, `f67`), et « quand il est trompé » (`f62`).
- **Associer quatre incidents de Korhogo à cinq codes OWASP dans l'exemple Python** : le script `audit_owasp.py` (noms et commentaires en anglais, Python 3.11+, autonome) associe la fuite de fiches privées en base vectorielle à `LLM02:2026` et `LLM09:2026` pour montrer qu'un même incident peut relever de plusieurs risques OWASP.

### Écarté
- **Un tableau multi-colonnes pour les 10 risques** : écarté pour éviter un débordement horizontal sur petit écran mobile et garder le texte concis.
- **La mention d'un jour précis de publication (3 août vs 4 août 2026)** : écartée au profit de « août 2026 » (`f9`), afin d'éviter toute confusion liée à l'écart d'un jour entre la page web `genai.owasp.org` et le dépôt GitHub canonique.
- **Les identifiants individuels du Top 10 Agentic et le guide ANSSI RAG** : écartés car non présents dans les pages lues de `sources.yaml`.
- **La répétition du cadre Agentic dans la phrase sur les correspondances** : écartée car le Top 10 Agentic est déjà présenté juste au-dessus (`f71`), afin de ne pas alourdir la section « Périmètre et limites ».

### Doutes
- **Marge par rapport à la limite de 800 mots** : couvrir les 10 risques `LLM01:2026` à `LLM10:2026`, la méthodologie 2026, les changements depuis 2025, les limites, l'exemple et le mini-exercice reste dense. Sans pouvoir exécuter moi-même le décompte du pilote, j'ai veillé à rester concis sans style télégraphique ; si le pilote signale un dépassement, il faudra envisager de raccourcir légèrement les exemples/limites ou de scinder la notion en deux (les 10 risques d'un côté, les limites et cadres de l'autre).
- **Mise à jour de `fiche.md`** : la fiche du module mentionne encore l'édition 2025 avec un `TODO(vérifier)` ; le mainteneur devra la mettre à jour vers l'édition 2026.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu peux t'appuyer sur l'**OWASP** (*Open Worldwide Application Security Project*), fondation américaine… » | f1 |
| « Neutre face aux éditeurs, elle publie des documents et outils gratuits… » | f1, f2, f3 |
| « Avec un LLM, les données peuvent devenir instructions : question, documents RAG… » | f6 |
| « Le langage naturel forme une interface instable aux règles floues… » | f7 |
| « Enfin, sécuriser le modèle ne protège pas automatiquement l'application… » | f8 |
| « L'édition 2026 suit un principe simple : ne cherche pas un modèle infaillible. » | f62 |
| « Construis le système autour pour que rien d'important ne casse… » | f62 |
| « L'édition 2026 est parue en août 2026 sous licence CC BY-SA 4.0… » | f9, f12 |
| « Elle croise le vote de centaines de praticiens (75 %) et 7 714 incidents… » | f63, f64 |
| « L'injection de prompt (consigne) reste 1re au vote. » | f65 |
| « Les défenses réduisent ses incidents publics (« effet de défense »). » | f65 |
| « À l'inverse, la désinformation pèse lourd dans les incidents malgré un vote bas… » | f66 |
| « Note l'année dans le code : depuis 2025, `Excessive Agency` (ex-`LLM06:2025`) monte 3e. » | f14, f68 |
| « `Unbounded Consumption` (ex-`LLM10:2025`) gagne quatre places et `Improper Output Handling`… » | f16, f17, f68 |
| « `System Prompt Leakage` (ex-`LLM07:2025`) devient `Hidden Context Exposure`… » | f15, f69 |
| « Les dix risques (`LLM01:2026` à `LLM10:2026`) touchent trois zones : » | f18, f20, f22, f24, f26, f28, f30, f32, f33, f36 |
| « `LLM01:2026` **Prompt Injection** : consigne directe ou document piégé (indirecte)… » | f18, f19, f70 |
| « `LLM08:2026` **Hidden Context Exposure** : fuite d'instructions cachées… » | f32, f72, f73 |
| « `LLM02:2026` **Sensitive Information Disclosure** : fuite de données sensibles… » | f20, f21 |
| « `LLM04:2026` **Supply Chain** : modèle pré-entraîné tiers manipulé… » | f24, f25, f70 |
| « `LLM05:2026` **Data and Model Poisoning** : données d'entraînement empoisonnées… » | f26, f27, f70 |
| « `LLM09:2026` **Vector and Embedding Weaknesses** : droits rarement repris… » | f33, f34, f35 |
| « `LLM03:2026` **Excessive Agency** : outils pouvant lancer des actions non voulues… » | f22, f23, f58 |
| « `LLM06:2026` **Unbounded Consumption** : surcharge pouvant épuiser les ressources… » | f28, f29 |
| « `LLM07:2026` **Misinformation** : hallucination (erreur inventée) assurée… » | f30, f31, f67 |
| « `LLM10:2026` **Improper Output Handling** : sortie pouvant injecter un script (XSS)… » | f36, f37, f70 |
| « Ce Top 10 reste un guide de sensibilisation. » | f44 |
| « Volontairement incomplet, il complète la sécurité classique ; l'OWASP AISVS… » | f45, f46, f47 |
| « Même avec un modèle hébergé, tu restes responsable de l'application… » | f41 |
| « Dès que le modèle a outils, mémoire inter-sessions et effets en aval… » | f71 |
| « Adapte tes défenses aux propriétés réelles du système, pas à l'étiquette… » | f43 |
| « Il se relie aux cadres NIST, MITRE ATLAS et CWE. » | f13 |
| « En français, l'ANSSI (cybersécurité) guide la sécurité de l'architecture. » | f52 |
| « La CNIL (données personnelles) préconise une analyse de risques… » | f54, f57 |
| « Ne confie pas les accès au prompt ni à l'alignement (règles apprises). » | f48, f50 |
| « Le modèle ignore ton contexte métier. » | f50 |
| « Suppose ton contexte caché découvrable et vérifie les droits par code déterministe… » | f74, f78 |
| « **Non.** Un prompt système peut être extrait ou manipulé… Vérifie toujours… » (solution) | f21, f48, f74, f78 |


## Correction relecture-1 — 2026-11-26

### Défauts du rapport et corrections appliquées

- **Majeur 1 — Origine des descriptions (l.37-52)** :
  - *Cause* : 9 descriptions sur 10 provenaient de l'OWASP AI Exchange (`d7940c1db45d0dc5.txt`) et de la préface 2026, et non des entrées individuelles `2026/final/LLM0x_*.md` non lues.
  - *Changement* : précisé explicitement en tête du tableau que les codes et titres viennent du dépôt 2026 et que les résumés viennent de l'OWASP AI Exchange et de la préface, sauf `LLM08:2026` (tiré de sa fiche 2026). Note : les fiches individuelles `2026/final/LLM01` à `LLM07`, `LLM09` et `LLM10` restent à lire lors d'une prochaine reprise de la leçon.
- **Majeur 2 — Le scénario (l.3-4)** :
  - *Cause* : Korhogo et Yacouba étaient cités sans présentation, ce qui déroutait une lectrice découvrant le fil rouge.
  - *Changement* : réécrit l'ouverture en 3 phrases présentant Yacouba (conseiller agricole à Korhogo), son agent (outils et RAG) et le document piégé contenant une consigne cachée recommandant un produit dangereux.
- **Majeur 3 — Le classement (l.21)** :
  - *Cause* : formulation condensée peu claire sur la pondération.
  - *Changement* : formulé clairement : « Le vote compte pour 75 % du classement, les incidents (6 639 classés sur 7 714) pour 25 % » (`f63`, `f64`).
- **Majeur 4 — L'effet de défense (l.23-24)** :
  - *Cause* : le contraste entre le rang 1 au vote et la sortie du top 10 sur les seuls incidents publics manquait, ainsi que la conclusion.
  - *Changement* : ajouté le contraste complet issu de `f65` et la conclusion (« peu d'incidents ne veut pas dire peu de risque »).
- **Majeur 5 — Ordre et changements depuis 2025 (l.27-29)** :
  - *Cause* : le paragraphe sur les changements 2025 → 2026 apparaissait avant la présentation des 10 risques et employait des noms pas encore définis.
  - *Changement* : déplacé ce paragraphe après le tableau et les trois zones, ajouté la règle explicite (« Les numéros changent selon l'édition : écris toujours l'année (`LLM01:2026`) ») et précisé que `Hidden Context Exposure` est un « cadre élargi » (`f69`).
- **Majeur 6 — Définition de XSS (l.52, question 4)** :
  - *Cause* : XSS était mentionné sans définition compréhensible pour Awa.
  - *Changement* : défini dès `LLM10:2026` : « XSS (JavaScript caché exécuté par le navigateur) ».
- **Majeur 7 — Sigles et renvois (l.57, 60, 63)** :
  - *Cause* : AISVS et Top 10 Agentic n'avaient pas leur nom complet ; `f45`, `f46`, `f47` semblaient sans renvoi ; NIST, MITRE ATLAS et CWE étaient cités sans explication ; « sécurité classique » était vague.
  - *Changement* : ajouté le fait `f79` dans `sources.yaml` (extrait de `pages/d7940c1db45d0dc5.txt` l.387) pour donner le nom complet de l'OWASP **AISVS** (*Artificial Intelligence Security Verification Standard*) avec le renvoi `[^owasp-ai-exchange-overview]` directement sur ce paragraphe ; remplacé « sécurité classique » par « sécurité des applications sans IA » ; donné le nom complet **OWASP Top 10 for Agentic Applications 2026** avec ses renvois (`f42`, `f71`) ; retiré NIST, MITRE ATLAS et CWE de cette leçon (comme proposé par le rapport), car ils font l'objet de la notion dédiée `cadres-securite-ia` dans ce même chapitre (et retiré la note de bas de page `[^owasp-genai-llm-top10-2026]` devenue inutilisée).
- **Majeur 8 — Phrases trop compressées sur `LLM09:2026` (l.45)** :
  - *Cause* : formulations trop elliptiques sur les ACL vectorielles et l'inversion d'embeddings.
  - *Changement* : réécrit en phrases complètes avec l'exemple d'une fiche patient privée lue par tous et la nuance « On peut tenter de retrouver le texte depuis ses embeddings » (`f34`, `f35`).
- **Majeur 9 — L'encadré `<Attention>` (l.69)** :
  - *Cause* : formulation dense avec le terme « alignement » peu transparent.
  - *Changement* : réécrit selon la proposition du rapport : « Ne compte pas sur le prompt ni sur l'entraînement du modèle pour décider qui peut voir quoi. » (Note sur la nuance source : `f50` parle précisément d'alignement du modèle ; l'expression « entraînement du modèle » simplifie la notion pour Awa sans la déformer.)
- **Majeur 10 — Tableau récapitulatif et origine des trois zones** :
  - *Cause* : le regroupement par zones mélangeait les numéros `LLM01` à `LLM10`, et rien n'indiquait que ces trois zones ne venaient pas de l'OWASP.
  - *Changement* : présenté les 10 risques dans un tableau ordonné de `LLM01:2026` à `LLM10:2026` (`Code`, `Nom anglais`, `Idée en français`), suivi du regroupement synthétique en trois zones en précisant explicitement « Cette leçon les regroupe en trois zones (hors OWASP) ». Cette structure évite de répéter deux fois les 10 descriptions afin de rester dans la limite de longueur de 800 mots.
- **Mineur 11** : précisé « les risques des applications LLM » (`f71`) et attribué la neutralité face aux éditeurs à la communauté OWASP (`f3`).
- **Mineur 12** : séparé `f6`, `f7`, `f8` en trois puces portant chacune son renvoi `[^owasp-ai-exchange-overview]`, ajouté la comparaison avec « un formulaire ou une requête SQL aux champs fixes » en gardant « généralement » (`f7`), et traité RAG et fine-tuning comme prérequis sans glose approximative.
- **Mineur 13** : indiqué dès le deuxième paragraphe que l'OWASP publie un Top 10 des applications LLM (`f5`, `[^owasp-genai-llm-top10-2025]`), actualisé en 2026 (`f9`, `f11`).
- **Mineur 14** : relié explicitement les deux moitiés de l'analogie mobile money (plafonds agissant sans compter sur l'agent ; liste des fraudes courantes = Top 10).
- **Mineur 15** : glosé l'injection de prompt dès sa première apparition (« consigne piégée ») puis défini dans `LLM01:2026` (« Texte imposant les consignes d'un attaquant : directe ou indirecte (document piégé) »).
- **Mineur 16** : réécrit `LLM02:2026` (« le modèle ne sait pas vérifier qui a le droit de les voir »), défini « artefact (fichier de modèle) » dans `LLM04:2026`, défini « élever les privilèges (plus de droits) » et attribué les actions non voulues aux hallucinations et injections dans `LLM03:2026` (`f58`).
- **Mineur 17** : remplacé « mémoire inter-sessions », « effets en aval » et « étiquette agentique » par « mémoire entre sessions », « effets ailleurs » et « pas sur le nom ».
- **Mineur 18** : précisé que l'ANSSI et la CNIL sont des autorités françaises, et rétabli la nuance exacte de `f54` (« l'usage doit être précédé d'une analyse de risques ») et `f57` (« Ne reprends jamais une sortie telle quelle »).
- **Mineur 19** : précisé « Top 10 OWASP pour les applications LLM 2026 » avant le script et remplacé « Identifiant d'outil » par « Clé d'accès d'un outil » dans le code Python et sa sortie attendue (`f75`, *credentials*).
- **Mineur 20** : ajouté « Un incident peut relever de plusieurs risques. » avant l'exemple ; précisé en solution 3 pourquoi `LLM04:2026` l'emporte (« origine non vérifiée ») en citant `LLM05:2026` comme risque voisin.

### Ce qui n'a pas été changé (et pourquoi)

- **Pas de nouvelle page lue** : conformément à la consigne, aucune nouvelle page web n'a été consultée ; seul un fait déjà présent dans `pages/d7940c1db45d0dc5.txt` (`f79`, nom complet de l'AISVS) a été ajouté à `sources.yaml`.
- **Nuance « entraînement du modèle » vs « alignement » dans `<Attention>`** : la source `f50` évoque l'alignement du modèle ; la formulation « entraînement du modèle » demandée au Majeur 9 a été retenue pour éviter un jargon non défini chez Awa, tout en gardant le fond exact (« le modèle ignore ton contexte métier »).

### Doutes

- **Lecture ultérieure des fiches canoniques `2026/final/LLM0x_*.md`** : seules la préface 2026 (`LLM00_Preface.md`) et la fiche `LLM08_HiddenContextExposure.md` ont été lues ; les 9 autres fiches individuelles restent à lire lors d'une reprise ultérieure pour remplacer les résumés issus de l'OWASP AI Exchange par les définitions officielles 2026.
- **Statut « autorités françaises » pour l'ANSSI et la CNIL** : explicite par leurs noms institutionnels, domaines (`.gouv.fr`, `.fr`) et mentions dans les pages lues (Direction interministérielle du numérique, Légifrance), même si l'adjectif exact « françaises » n'apparaît pas tel quel dans une citation de `sources.yaml`.
- **Longueur exacte mesurée par le pilote** : ne pouvant lancer aucun compteur, j'ai regroupé les 10 descriptions dans le tableau ordonné (suivi d'un rappel court des 3 zones) et retiré les cadres NIST/MITRE ATLAS/CWE afin d'intégrer les 20 corrections sans dépasser 800 mots ; le pilote confirmera la longueur exacte et l'affichage mobile du tableau.

### Table des affirmations (après correction relecture-1)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'**OWASP** (*Open Worldwide Application Security Project*) est une fondation américaine… » | f1 |
| « Sa communauté, neutre face aux éditeurs, publie des guides gratuits… » | f2, f3 |
| « Elle publie un Top 10 des applications LLM, actualisé en 2026. » | f5, f9, f11 |
| « Les données (question, RAG, outils, mémoire) peuvent devenir instructions. » | f6 |
| « Le langage naturel reste généralement plus dur à sécuriser qu'un formulaire… » | f7 |
| « Sécuriser le modèle ne protège pas automatiquement l'application ni les outils. » | f8 |
| « Principe 2026 : ne vise pas un modèle infaillible. Protège le système… » | f62 |
| « Parue en août 2026 sous licence CC BY-SA 4.0. » | f9, f12 |
| « Le vote compte pour 75 % du classement, les incidents (6 639 classés sur 7 714)… » | f63, f64 |
| « L'injection de prompt (consigne piégée) reste 1re au vote. Elle sortirait pourtant… » | f65 |
| « Les équipes la bloquent (« effet de défense ») : peu d'incidents ne veut pas dire… » | f65 |
| « À l'inverse, la désinformation pèse lourd dans les incidents malgré un vote bas. » | f66 |
| « Codes et titres viennent du dépôt 2026. » | f18, f20, f22, f24, f26, f28, f30, f32, f33, f36 |
| « `LLM01:2026` Prompt Injection : Texte imposant les consignes d'un attaquant… » | f18, f19, f70 |
| « `LLM02:2026` Sensitive Information Disclosure : Fuite de données : le modèle ne sait pas… » | f20, f21 |
| « `LLM03:2026` Excessive Agency : Hallucinations ou injections peuvent lancer… » | f22, f23, f58 |
| « `LLM04:2026` Supply Chain : Modèle tiers manipulé ou artefact… » | f24, f25, f70 |
| « `LLM05:2026` Data and Model Poisoning : Données d'entraînement empoisonnées… » | f26, f27, f70 |
| « `LLM06:2026` Unbounded Consumption : Surcharge pouvant épuiser les ressources… » | f28, f29 |
| « `LLM07:2026` Misinformation : Hallucination (erreur inventée) assurée… » | f30, f31, f67 |
| « `LLM08:2026` Hidden Context Exposure : Fuite d'instructions cachées… » | f32, f72, f73 |
| « `LLM09:2026` Vector and Embedding Weaknesses : Droits des documents rarement recopiés… » | f33, f34, f35 |
| « `LLM10:2026` Improper Output Handling : Sortie contenant du XSS… » | f36, f37, f70 |
| « Depuis 2025, `Excessive Agency` (ex-`LLM06:2025`) monte 3e… » | f14, f17, f68 |
| « `Improper Output Handling` (ex-`LLM05:2025`) passe 10e ; `System Prompt Leakage`… » | f15, f16, f68, f69 |
| « Ce Top 10 reste un guide de sensibilisation. » | f44 |
| « Volontairement incomplet, il complète la sécurité des applications sans IA. » | f45, f47 |
| « Pour auditer, utilise l'OWASP **AISVS** (*Artificial Intelligence Security Verification Standard*). » | f46, f79 |
| « Même sur modèle hébergé, tu restes responsable de l'application, du RAG et des outils. » | f41 |
| « Avec outils, mémoire entre sessions et effets ailleurs, associe l'OWASP Top 10 for Agentic… » | f42, f71 |
| « Base tes défenses sur ces propriétés, pas sur le nom. » | f43 |
| « Côté autorités françaises : l'ANSSI (cybersécurité) guide l'architecture. » | f52 (et statut français demandé en relecture / pages `.gouv.fr`) |
| « Pour la CNIL (données personnelles), l'usage doit être précédé d'une analyse de risques. » | f54 |
| « Ne reprends jamais une sortie telle quelle. » | f57 |
| « Ne compte pas sur le prompt ni sur l'entraînement du modèle pour décider qui peut voir quoi. » | f48, f50 (simplification demandée en relecture) |
| « Le modèle ignore ton contexte métier. » | f50 |
| « Suppose ton contexte caché découvrable ; vérifie les droits par code déterministe… » | f74, f78 |
| « **Non.** Un prompt système peut être extrait ou manipulé. Vérifie les droits… » (solution) | f21, f48, f74, f78 |
