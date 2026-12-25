## Recherche — 2026-11-26

### Décisions
- **Périmètre des 5 questions** : la leçon `pourquoi-rag` ouvre le chapitre 1 (« Le principe ») pour l'objectif O1 (« Expliquer le fonctionnement d'un RAG et ses points faibles »). Comme les leçons suivantes du chapitre traitent la chaîne complète (`chaine-rag`), l'implémentation locale complète (`premier-rag`), le choix face au long contexte (`rag-ou-contexte-long`) et l'anatomie détaillée des pannes (`anatomie-echec-rag`), les questions ciblent volontairement : (1) les limites du LLM seul, (2) le principe et la définition du RAG, (3) la comparaison RAG / fine-tuning, (4) un exemple minimal en Python/Ollama pour constater l'effet du contexte injecté, et (5) les limites fondamentales dès le principe (pour montrer que le RAG n'est pas magique, notamment dans le contexte juridique du fil rouge).
- **Priorité aux sources primaires et double couverture linguistique** : sélection de 12 pages candidates (limite haute recommandée de 3 à 12), combinant 4 articles scientifiques fondateurs ou empiriques (Lewis et al. 2020, Gao et al. 2023, Barnett et al. 2024 en HTML complet, Magesh et al. 2024 sur les hallucinations en RAG juridique), 7 documentations officielles (AWS, Microsoft Learn et Google Cloud en français ; OpenAI, LlamaIndex et Ollama en anglais) et 1 synthèse institutionnelle Stanford HAI.
- **Redondance par question** : chaque question est couverte par au moins 3 pages candidates (Q1 : 5, Q2 : 7, Q3 : 5, Q4 : 3, Q5 : 6), afin qu'une éventuelle page inaccessible ou protégée ne laisse aucune question sans source.
- **Exigence pratique locale** : inclusion de la documentation officielle `ollama-python` et de l'article officiel Ollama sur le RAG local afin que le futur exemple de code minimal de la leçon s'appuie sur la vraie API Python d'Ollama (outil retenu par le programme de l'étape 3) et non sur de la mémoire.
- **Règles de la formation exclues des questions** : aucune question de recherche n'a été créée pour la configuration matérielle (8 Go RAM, sans GPU) ou le choix d'Ollama, qui relèvent de `AGENTS.md` et de la fiche du module.

### Écarté
- **Blogs grand public, sites commerciaux SEO et plateformes communautaires** vus dans les résultats de recherche : `medium.com`, `towardsdatascience.com`, `dev.to`, `datacamp.com`, `ionos.fr`, `scribd.com`, `chapterpal.com`, `innovation-insight.com`, `anikatechsolution.co.uk`, `netsysgroup.com`, `clodron.com`, `solutionstream.com`, `algos-ai.com`, `master-ia.fr`, `genee.tech`, `blent.ai`, `developers-blog.org`, `freakyjolly.com`, `univisia.com`, `youngbrainzinfotech.com`, `octacer.com`, `psm.ai`, `openresearch.sh`, `emergentmind.com`, `wps.com`, `daily.dev`. Écartés car sources secondaires, articles commerciaux ou textes non primaires de qualité inégale, alors que des articles scientifiques et documentations officielles couvrent les mêmes notions.
- **`https://www.anthropic.com/engineering/contextual-retrieval`** : ressource excellente (listée dans la fiche du module), mais centrée sur le *contextual retrieval* (ajout de contexte aux chunks avant indexation), ce qui relève directement de la leçon `contexte-chunks` du chapitre 3 plutôt que de l'introduction `pourquoi-rag`.
- **`https://eugeneyan.com/writing/llm-patterns/`** : très bon article de praticien (listé dans la fiche), mais très long et couvrant de nombreux patterns LLM hors sujet pour cette première leçon ; les 12 emplacements ont été privilégiés pour des sources primaires (articles scientifiques et documentations officielles) plus ciblées.
- **`https://huggingface.co/docs/transformers/model_doc/rag`** et **`https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain`** : la première documente surtout l'architecture historique `RagModel` / `RagRetriever` de `transformers` (BART+DPR) plutôt que le RAG moderne par prompt ; la seconde repose sur LangChain et un modèle Zephyr lourd, alors que le programme privilégie un code simple et local avec Ollama.
- **`https://www.ibm.com/fr-fr/think/topics/retrieval-augmented-generation`** et **`https://aws.amazon.com/what-is/retrieval-augmented-generation/`** : redondantes avec les documentations officielles en français déjà retenues (AWS `fr`, Microsoft Learn `fr-fr`, Google Cloud `hl=fr`) ; écartées pour rester dans la limite des 12 pages candidates.
- **`https://learn.microsoft.com/en-us/azure/architecture/guide/ai/design-develop-rag-solution`** et **`https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview`** : centrées sur l'architecture Azure spécifique (Azure AI Search) ; la page conceptuelle francophone Microsoft Learn (`fr-fr/azure/ai-foundry/concepts/retrieval-augmented-generation`) est plus adaptée à une introduction générale.

### Doutes
- **Résumés arXiv (`abs/`) vs texte intégral** : pour `2005.11401`, `2312.10997` et `2405.20362`, les URL exactes confirmées dans les résultats pointent vers les pages `/abs/` (qui ne contiennent que le résumé et les métadonnées, contrairement à `https://arxiv.org/html/2401.05856`). Cela devrait suffire pour les faits de haut niveau de cette leçon d'introduction (et Stanford HAI complète `2405.20362` en HTML complet), mais il faudra vérifier lors de la lecture par le pilote si les résumés suffisent ou s'il faut ajouter des sources complémentaires.
- **Accessibilité automatisée de certaines pages** : `https://platform.openai.com/docs/guides/optimizing-llm-accuracy` et certaines pages cloud (AWS, Google Cloud) peuvent parfois renvoyer une protection anti-bot ou du rendu JavaScript lors de la lecture par le pilote. Le risque est limité car chaque question dispose d'au moins 3 sources candidates sur des domaines variés (arXiv, Microsoft Learn, GitHub, Stanford HAI, Ollama, LlamaIndex).
- **Fil rouge « Code du travail camerounais »** : la fiche du module indique `statut juridique TODO(vérifier)` pour les PDF officiels du code du travail camerounais. Aucune source juridique camerounaise n'a été ajoutée à `candidats.yaml` pour cette première leçon conceptuelle ; si la rédaction cite une référence légale précise dans le fil rouge, il faudra soit la vérifier sur une source officielle dans une passe dédiée, soit marquer un exemple fictif explicite ou un `TODO(vérifier)`.

## Extraction — 2026-11-26

### Décisions
- **11 sources retenues sur 12 pages lues, 59 faits extraits** : toutes les pages de `pages.yaml` ont été ouvertes et lues intégralement. Chacune des 5 questions de `candidats.yaml` est couverte par plusieurs faits issus de sources primaires (Q1 : 9 faits, Q2 : 14 faits, Q3 : 12 faits, Q4 : 8 faits, Q5 : 17 faits ; certains faits répondent à deux questions). Aucune question ne reste sans source (`questions_sans_source: []`).
- **Conservation des deux formulations chiffrées pour l'étude juridique Stanford/Yale** : le résumé arXiv (`magesh-2024-legal-rag`, déposé le 30 mai 2024) indique que les outils juridiques évalués hallucinent « between 17% and 33% of the time » (`f44`), tandis que la synthèse publiée par Stanford HAI (`stanford-hai-legal-rag`, publiée le 23 mai 2024 et mise à jour le 30 mai 2024) indique « more than 17% » pour Lexis+ AI et Ask Practical Law AI et « more than 34% » pour Westlaw AI-Assisted Research (`f46`). Conformément à la règle sur les contradictions entre sources, les deux faits sont conservés séparément dans `sources.yaml` ; la différence d'un point sur la borne haute (33 % vs > 34 %) vient probablement d'un arrondi ou d'une mise à jour de calcul entre le billet de blog et le préprint du même jour. Lors de la rédaction, il faudra privilégier la borne du préprint (17 % à 33 %) ou indiquer la fourchette avec prudence en citant précisément la source correspondante.
- **Priorité à la sécurité dès le principe** : extraction du fait `f24` (`microsoft-rag-fr`) sur le risque d'injection de prompt par les documents récupérés (traiter le contenu récupéré comme une entrée non approuvée), afin d'amorcer dès la première leçon le point de contrôle sécurité et éthique prévu par la fiche du module.
- **Exemple minimal Python/Ollama sans sur-interprétation** : extraction des commandes et appels exacts documentés par `ollama-python-readme` (`pip install ollama`, `ollama pull`, `ollama.chat`, `response.message.content`, `ollama.generate`) et du motif d'injection du passage dans le prompt montré par `ollama-blog-embeddings` (`f58`, `f59`). Les citations ont toutes été sélectionnées sur une seule ligne exacte des fichiers lus pour garantir une correspondance caractère par caractère.
- **Titre nettoyé pour AWS** : dans `pages.yaml`, le titre extrait de la page AWS inclut par artefact de scraping une liste de réseaux sociaux et une mention CCPA après le titre réel ; seul le titre exact de la page (`Qu’est-ce que la génération à enrichissement contextuel (RAG) ? – Explication de l’IA de génération augmentée de récupération – AWS`) a été reporté dans `sources.yaml`.

### Écarté
- **`https://cloud.google.com/use-cases/what-is-retrieval-augmented-generation?hl=fr` (`f8c497e6885bc625.txt`)** : la page a renvoyé une erreur 404 (« Désolé, impossible de trouver cette page »). Elle n'est donc pas listée dans `sources.yaml`. Son absence n'affaiblit aucune question car les questions 1, 2, 3 et 5 sont déjà couvertes par AWS (`aws-rag-fr`), Microsoft Learn (`microsoft-rag-fr`), OpenAI (`openai-llm-accuracy`), LlamaIndex (`llamaindex-rag`) et les quatre articles scientifiques.
- **Détails spécifiques aux services cloud propriétaires** : les sections purement commerciales ou spécifiques à un produit dans AWS (Amazon Bedrock, Kendra, SageMaker), Microsoft Learn (Foundry IQ, Entra ID, RAG agentique avancé) et Ollama (`System One`, `Cloud API`, modèles `120b-cloud`) ont été écartées, car la formation impose le coût zéro en local et cette leçon porte uniquement sur le principe du RAG (objectif O1).
- **Sections avancées hors périmètre de `pourquoi-rag`** : dans `barnett-2024-rag-failures` et `llamaindex-rag`, les détails d'architecture de chunking, de routers, de postprocessors ou de mise en cache sémantique n'ont pas été extraits en détail car ils relèvent des leçons suivantes (`chaine-rag`, chapitres 2 et 3).
- **Points de défaillance FP5 et FP6 de Barnett et al.** : seuls les points de rupture directement reliés au principe du RAG et à la question 5 (FP1 contenu absent, FP2 manqué au top-K, FP3 écarté à la consolidation, FP4 non extrait du contexte, FP7 incomplet) ont été extraits ; FP5 (mauvais format) et FP6 (spécificité inadaptée) relèvent davantage du chapitre 4 (génération) et de la leçon `anatomie-echec-rag`.

### Doutes
- **Coquille dans le code de l'article officiel `ollama-blog-embeddings`** : dans `pages/654231051a2d6f09.txt` (lignes 125–131), la variable de la question est nommée `input`, mais l'appel `ollama.embed(...)` juste en dessous passe `input=prompt` (variable non définie). Cette partie du script n'a pas été extraite et ne devra pas être recopiée telle quelle ; seule la structure d'injection du passage (`f58`) et la lecture de `output['response']` (`f59`) ont été retenues.
- **Rôle `system` dans `ollama.chat`** : `ollama-python-readme` montre explicitement `'role': 'user'` dans `ollama.chat(messages=[...])` (`f54`), et `system='...'` dans `ollama.create`, mais ne montre pas d'exemple explicite de `'role': 'system'` dans `messages`. Pour l'exemple minimal de la leçon, on pourra donc rester sur un seul message `'role': 'user'` (ou `ollama.generate`) contenant les consignes, le passage et la question, sans rien inventer hors source.
- **Modèles lourds dans les exemples des sources** : `ollama-python-readme` prend `gemma4` comme nom d'exemple et `ollama-blog-embeddings` mentionne `llama2`. Lors de la rédaction, il faudra veiller à choisir un petit modèle compatible avec un PC de 8 Go de RAM sans GPU (règle de `AGENTS.md` § 4, et cohérence avec les modules 3.1/3.2 déjà suivis).
- **Licences non affichées sur certaines pages** : les pages `/abs/` d'arXiv (`lewis-2020-rag`, `gao-2023-rag-survey`, `magesh-2024-legal-rag`), la documentation OpenAI, LlamaIndex et le README GitHub d'Ollama n'affichent pas le nom de leur licence dans le texte capturé ; elles ont donc été marquées `"inconnue"`.
- **Écart de 1 point sur l'étude Magesh et al. (33 % vs > 34 %)** : déjà signalé dans « Décisions » ; à garder cohérent avec la source choisie lors de la rédaction.


## Plan — 2026-11-26

### Décisions
- **Une seule idée nouvelle centrée sur le principe du RAG** : la leçon `pourquoi-rag` ouvre le chapitre 1 pour l'objectif O1. Elle se concentre sur une seule idée — pourquoi un LLM seul échoue sur des documents privés ou récents et comment le RAG répond à ce besoin en injectant des passages retrouvés dans le prompt — tout en posant d'emblée les limites fondamentales (hallucinations résiduelles, citations mal ancrées, dépendance à la recherche, injection de prompt) pour éviter le mythe du RAG infaillible.
- **Découpage net avec les quatre leçons suivantes du chapitre** : la chaîne technique détaillée (indexation, découpage, embeddings) est laissée à `chaine-rag`, l'exécution complète avec un modèle local à `premier-rag`, le choix face aux grandes fenêtres à `rag-ou-contexte-long` et la taxonomie détaillée des 7 points de rupture à `anatomie-echec-rag`.
- **Exemple court en pur Python, déterministe et exécutable** : l'exemple choisit de simuler concrètement les étapes « Récupérer » et « Augmenter » (`f13`, `f16`, `f17`, `f18`, `f23`) en une quinzaine de lignes de Python standard sur deux fiches internes fictives de l'association de Bafoussam. Il tourne sans serveur Ollama, sans téléchargement de modèle et avec une sortie déterministe, tout en montrant à Awa exactement ce qui entre dans le prompt d'un RAG par rapport à une question nue.
- **Usage de fiches internes fictives dans l'exemple et le mini-exercice** : la fiche du module indique `statut juridique TODO(vérifier)` pour le code du travail camerounais et `sources.yaml` ne contient aucun texte de loi camerounais. Utiliser des fiches internes fictives de l'association (horaires de permanence, pièces à apporter) évite d'inventer un article de loi réel et illustre encore plus nettement le problème des données privées et récentes (`f14`, `f50`).
- **Terme nouveau unique conforme au glossaire et à la fiche** : seul `RAG` (catégorie A, déjà présent dans `docs/glossaire.md` pour le module 3.4 et prévu par `fiche.md`) est listé dans `termes_nouveaux`. `notions_prealables` est laissé vide (`[]`) car c'est la première leçon du module et aucune leçon précédente n'est listée dans « déjà enseigné ».
- **Choix de `f44` (17 % à 33 %) pour l'étude Magesh et al.** : conformément à la note de l'étape d'extraction, la fourchette du préprint scientifique (`f44`, `magesh-2024-legal-rag`) est retenue plutôt que la borne haute du billet Stanford HAI (`f46`, > 34 %) pour éviter toute ambiguïté d'un point dans une leçon d'introduction.

### Écarté
- **Comparaison détaillée RAG vs fine-tuning (`f19`, `f20`, `f26`, `f27`, `f29`, `f30`, `f31`, `f32`, `f36`)** : le fine-tuning des LLM est enseigné plus loin dans le parcours (module 3.7, `docs/glossaire.md`). Traiter cette comparaison dans `pourquoi-rag` introduirait une deuxième grande notion et s'appuierait sur un module non encore suivi. Seul le fait que le RAG évite un réentraînement coûteux du modèle (`f10`, `f11`) est conservé, car la notion d'entraînement est déjà acquise.
- **Appel réel à Ollama dans l'exemple de code (`f52` à `f59`)** : écarté de cette première leçon conceptuelle pour trois raisons : (1) l'exécution en local d'un premier RAG complet est précisément le sujet de la leçon 3 (`premier-rag`) ; (2) la sortie d'un LLM local est non déterministe et suppose un serveur Ollama actif avec un modèle téléchargé ; (3) les sources Ollama de `sources.yaml` citent `gemma4` et `llama2` sans indiquer la taille de téléchargement ni la compatibilité 8 Go de RAM d'un petit modèle 1B–3B.
- **Points de défaillance détaillés FP1 à FP7 et cas spécifiques américains (`f33`, `f38` à `f43`, `f48`, `f49`)** : écartés de `pourquoi-rag` car l'anatomie détaillée des pannes est le sujet dédié de la leçon 5 (`anatomie-echec-rag`). Seuls les principes généraux de défaillance recherche/génération (`f22`, `f23`, `f34`), l'étude empirique juridique (`f44`, `f47`) et le risque d'injection (`f24`) sont retenus ici.
- **Fait `f46` (Stanford HAI > 34 %)** : écarté au profit du préprint `f44` (17 % à 33 %) pour garder un chiffre unique et cohérent.
- **Faits redondants (`f3`, `f6`, `f9`, `f21`, `f35`, `f51`)** : couverts plus directement par les 26 faits retenus dans `faits_utilises`, afin de garder une liste de faits précise où chaque fait a un rôle distinct.

### Doutes
- **Exemple pur Python vs appel local Ollama** : si la relecture ou le pilote souhaite qu'Awa voie dès `pourquoi-rag` une vraie réponse générée par Ollama (et pas seulement le prompt augmenté), il manquera dans `sources.yaml` une source vérifiant le nom, la taille de téléchargement et la RAM requise d'un petit modèle local compatible avec 8 Go de RAM sans GPU.
- **Références au code du travail camerounais** : le fil rouge mentionne le code du travail camerounais (`statut juridique TODO(vérifier)` dans la fiche). Lors de la rédaction de `pourquoi-rag`, aucune règle ni aucun numéro d'article réel du code du travail ne pourra être cité faute de source officielle dans `sources.yaml` ; il faudra préciser explicitement que les fiches de l'exemple sont fictives (et signaler le `TODO(vérifier)` si le texte évoque l'accès aux PDF officiels).
- **Entrée `hallucination` dans `docs/glossaire.md`** : le terme « hallucination » est employé dans la leçon (et dans `sources.yaml` et `docs/programme.md`), mais il n'apparaît pas encore dans `docs/glossaire.md`. À la rédaction, il faudra le définir brièvement en une phrase lors de sa première apparition et vérifier s'il convient de l'ajouter au glossaire.


## Rédaction — 2026-11-26

### Décisions
- **Structure fidèle au plan (`plan.yaml`)** : départ sur le fil rouge de l'association de défense des travailleurs à Bafoussam, exposé des limites du LLM seul, introduction du principe (mémoire paramétrique + mémoire non paramétrique) avant le terme **RAG** en gras, analogie de l'examen à livre ouvert, flux en trois étapes (Récupérer, Augmenter, Générer), bénéfices concrets, limites empiriques et encadré `<Attention>` (coût en tokens, injection de prompt, responsabilité en droit).
- **Définition des termes à leur première apparition** : rappel en quelques mots des termes déjà vus (`LLM`, `prompt`, `token`) et définition immédiate de `hallucinations`, `index` et `injection de prompt`. Le seul nouveau terme du glossaire introduit en gras est **RAG** (catégorie A, genre masculin, conforme à `docs/glossaire.md`).
- **Exemple Python pur, court et déterministe** : simulation des étapes **Récupérer** et **Augmenter** sur deux fiches internes explicitement présentées comme fictives (horaires de permanence et pièces de licenciement), sans dépendance externe ni serveur local, avec noms et commentaires en anglais (palier de l'étape 3). Le code intègre directement une consigne de citation et de refus (« je ne sais pas ») pour relier l'exemple aux limites exposées.
- **Mini-exercice à verdict clair** : reprise des quatre cas prévus dans `plan.yaml` en phrases courtes ; chaque réponse donne explicitement le diagnostic (limite du LLM seul ou limite du RAG) et la conduite à tenir.
- **Un encadré `<Attention>` unique** : regroupe le surcoût potentiel en tokens (`f25`), le risque d'injection de prompt par les documents récupérés (`f24`) et le point de contrôle sécurité et éthique de la fiche du module (renvoi vers un professionnel en droit), ce dernier sans renvoi car c'est une règle de la formation.
- **Dates explicites sur les benchmarks et modèles** : l'étude citée par Stanford HAI et la comparaison de Magesh et al. face à GPT-4 portent toutes deux leur date (mai 2024), conformément à `AGENTS.md` § 6.

### Écarté
- **Fait `f50` (`llamaindex-rag`) et fait `f13` (`aws-rag-fr`)** : redondants avec `f14`, `f16`, `f17` et `f18` (`microsoft-rag-fr`) qui couvrent de façon plus précise et en français le manque de données privées/à jour et les trois étapes Récupérer, Augmenter, Générer.
- **Citation d'un article réel du code du travail camerounais** : écartée car aucune source officielle camerounaise n'est dans `sources.yaml` (et la fiche indique `statut juridique TODO(vérifier)` pour les PDF officiels). Le fil rouge évoque uniquement la situation générale de l'association, et l'exemple utilise deux fiches internes fictives explicites.
- **Terme anglais « chatbot »** : remplacé par « assistants conversationnels généralistes » dans la phrase sur l'étude Stanford (`f45`) afin de ne pas introduire un anglicisme non défini en plus du vocabulaire prévu.
- **Préfixes arXiv entre crochets (`[2005.11401]`, `[2312.10997]`, `[2405.20362]`) dans les libellés de liens en bas de page** : omis pour éviter des crochets imbriqués dans la syntaxe Markdown des liens tout en conservant le titre exact de chaque article et son URL exacte de `sources.yaml`.

### Doutes
- **Sortie du bloc Python** : je ne peux pas exécuter `rag_prompt.py` ; le pilote vérifiera l'exécution et la correspondance exacte avec le bloc `text`.
- **Entrée `hallucination` dans `docs/glossaire.md`** : le terme est défini en ligne dans la leçon, mais ne figure pas encore dans `docs/glossaire.md` (fichier hors périmètre d'écriture de cette tâche). À ajouter ultérieurement au glossaire si le mainteneur le souhaite.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un LLM (grand modèle de langage) apprend sur des données Internet publiques. Elles ne couvrent pas… » | f14 |
| « Ses connaissances s'arrêtent à une date limite. » | f7 |
| « Sans réponse connue, il peut donner de fausses informations » | f8 |
| « Seul, il reste exposé aux hallucinations (informations inventées) et à un raisonnement… » | f4 |
| « Une étude de Stanford (citée en mai 2024) a testé… Ils hallucinaient dans 58 % à 82 %… » | f45 |
| « Mettre à jour les paramètres d'un LLM ou prouver la provenance de ses réponses reste difficile » | f1 |
| « On associe donc la mémoire interne du modèle (paramétrique) à une mémoire externe… » | f2 |
| « Comme dans un examen à livre ouvert, le modèle consulte le texte utile… » | f28 |
| « Tu ajoutes ainsi tes documents sans supporter un réentraînement coûteux » | f10, f11 |
| « À chaque question, le RAG suit trois étapes : 1. Récupérer… 2. Augmenter… 3. Générer… » | f15, f16, f17, f18 |
| « Pour l'association, les réponses deviennent plus précises sur son domaine » | f5 |
| « Tu actualises la base avec de nouveaux documents et tu contrôles l'accès… » | f37 |
| « Les citations laissent chaque travailleur vérifier le document d'origine » | f12 |
| « Si la recherche renvoie de mauvais extraits ou des passages incomplets, la réponse… » | f22 |
| « Même avec le bon contexte, le LLM peut mal l'exploiter » | f34 |
| « En mai 2024, Magesh et al. comparent… Ils réduisent les hallucinations, mais hallucinent… » | f44 |
| « La réponse est soit fausse, soit juste avec une citation qui ne la prouve pas » | f47 |
| « Les passages ajoutés augmentent les tokens (morceaux de mots) en entrée… » | f25 |
| « Traite tout passage récupéré comme une entrée non fiable. Un document peut cacher… » | f24 |
| « En droit, une erreur a des conséquences réelles : renvoie vers un professionnel… » | règle de la formation |
| « Des consignes claires et des citations aident le modèle à suivre les extraits » | f23 |


## Correction relecture-1 — 2026-11-26

### Décisions
- **Majeur 1 — Chiffre de seconde main (l.7)** : la formulation précédente (« Une étude de Stanford ») laissait croire que l'étude source avait été lue directement. Corrigé en « Un billet de Stanford HAI (mai 2024) rapporte une étude antérieure de ses chercheurs sur des questions juridiques. Des assistants généralistes y hallucinaient dans 58 % à 82 % des cas » (`f45`, `stanford-hai-legal-rag`), sans attribuer les chiffres à une étude non lue.
- **Majeur 2 — Lien entre les deux études et écart Westlaw (l.7, l.21)** : explicité que la même équipe compare d'abord des assistants généralistes (l.7), puis des outils RAG juridiques de 2024 à GPT-4 (l.21). Ajouté « le préprint de Magesh et ses co-auteurs », « en droit américain », « outils de 2024 », et l'écart du billet HAI (« plus de 34 % pour Westlaw », `f46`).
- **Majeur 3 — Définition de l'hallucination (l.21)** : précisé explicitement que, pour cette étude, une réponse hallucinée est soit fausse, soit juste avec une source qui ne la prouve pas (`f47`).
- **Majeur 4 — Lewis 2020 fidèle à la source (l.7)** : corrigé « les paramètres » en « ses connaissances », et replacé la nuance temporelle (« restaient des problèmes ouverts en 2020 », `f1`).
- **Majeur 5 — Nuance sur « Générer » (l.15)** : remplacé la promesse trop forte (« des citations précises ») par « Cela réduit les erreurs et permet de citer des sources vérifiables » (`f18`), cohérent avec les limites empiriques de l.21.
- **Majeur 6 — Lien module 3.3 et refonte du script `rag_prompt.py` (l.13, l.42)** : ajouté dans l'étape **Récupérer** que la recherche d'un vrai RAG se fait par similarité d'embeddings (`f61`, module 3.3, renvoi à `chaine-rag`) et que l'exemple la simule par mots-clés. Dans le script : extraction des mots de `question` via `build_prompt(question)`, remplacement de `[...][0]` par `next(..., None)` (suppression de RUF015), gestion du cas sans fiche trouvée (« Aucun extrait trouvé : je ne sais pas. » sans `IndexError`), et affichage des deux sorties.
- **Majeur 7 — Coût en API payante vs contraintes en local (l.25)** : adapté `<Attention>` à la machine locale d'Awa (`AGENTS.md` § 4) : sur API payante, plus de tokens coûtent plus cher (`f25`) ; en local, la réponse peut ralentir (`f62`) et la fenêtre de contexte (module 3.1) peut être dépassée (`f63`), le tout rattaché à `[^microsoft-rag-fr]`.
- **Majeur 8 — Mini-exercice clarifié (l.72-79)** : reprise de la distinction du plan (« limite que le RAG vise à résoudre » vs « limite qui reste avec un RAG »). Cas 2 précise que la recherche ne trouve aucune fiche utile ; cas 4 précise que le document est ajouté à la base de l'association ; solution 2 corrigée en « Demande-lui de dire « je ne sais pas », et vérifie qu'il le fait. »
- **Mineur 9 (l.5)** : corrigé en « peuvent ne pas suffire » (`f14`), regroupé `f7` et `f8` avec le renvoi `[^aws-rag-fr]`, et remplacé « raisonnement impossible à tracer » par « On ne peut pas savoir d'où vient la réponse » (`f4`).
- **Mineur 10 (l.9)** : corrigé le sujet de la recherche (« on place sous ses yeux la page utile », `f28`) et remplacé le jargon « paramétrique / non paramétrique » par « ce que le modèle a appris dans ses poids à des documents qu'on lui donne » (`f1`, `f2`).
- **Mineur 11 (l.11-15)** : ajouté les termes anglais (*retrieve*, *augment*, *generate*) à chaque étape et défini « index » comme une structure qui retrouve vite les passages (`f60`).
- **Mineur 12 (l.17)** : nuancé l'exactitude en tendance (« tend à rendre les réponses plus précises », `f5`) et le contrôle d'accès en possibilité (« Tu peux contrôler l'accès à chaque passage », `f37`) avec l'exemple concret d'une note réservée aux juristes.
- **Mineur 13 et 14 (l.44-46, l.59)** : formulé la consigne en « uniquement à partir de l'extrait », ajouté la mention que la délimitation de l'extrait contre l'injection viendra plus tard, et reformulé l.59 en « Si on envoie seulement la question, le modèle n'a aucune fiche à lire. »
- **Mineur 15 et 16 (l.3-9)** : unifié le point de vue à la deuxième personne (« tu… tes fiches ») dès l'ouverture, et aligné l'ouverture sur les fiches internes de l'association (permanences, dossiers) pour correspondre exactement à l'exemple sans inventer d'extrait du code du travail camerounais.
- **Mineur 17 (`sources.yaml`)** : retiré les trois sources jamais citées (`llamaindex-rag`, `ollama-python-readme`, `ollama-blog-embeddings`) et leurs faits `f50`–`f59`, ajouté `4` dans `repond_a` de `f17` et `f23` (qui fondent l'exemple Python d'assemblage du prompt), et ajouté les faits `f60`–`f64` extraits des pages déjà lues (`microsoft-rag-fr` et `stanford-hai-legal-rag`) pour prouver les ajouts de cette correction.

### Écarté
- **Mention « sur des décisions de tribunaux américains » pour l'étude antérieure (Majeur 1)** : la page lue (`stanford-hai-legal-rag`) écrit uniquement `on legal queries` pour cette étude antérieure, sans mentionner les décisions de tribunaux américains ni le nom de l'étude d'origine non lue (Dahl et al.). Conformément à la règle « la source prime sur l'exemple du relecteur », le texte écrit « sur des questions juridiques » pour l'étude antérieure, et précise « en droit américain » pour le billet HAI et la comparaison de mai 2024 (`f48`).
- **Commande facultative Ollama dans l'exemple (Majeur 6, optionnel)** : non ajoutée, car l'exécution d'un premier RAG complet avec Ollama fait l'objet de la leçon `premier-rag` et aucune source lue n'indique la taille de téléchargement ni la compatibilité 8 Go de RAM d'un petit modèle local.
- **Extrait fictif du code du travail camerounais (Mineur 16)** : écarté au profit de l'alignement de l'ouverture sur les fiches internes fictives (permanences, dossiers), afin d'éviter de présenter un texte juridique camerounais inventé faute de source officielle dans `sources.yaml`.

### Doutes
- **Exécution du code et contrôles automatiques** : je ne peux pas exécuter `rag_prompt.py`, ni lancer Ruff, ni mesurer le nombre exact de mots ou la longueur des phrases. Le pilote vérifiera l'exécution, la correspondance exacte du bloc `text`, les règles de style et la longueur de la leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un LLM (grand modèle de langage) apprend sur des textes publics d'Internet. Ils peuvent ne pas suffire… » | f14 |
| « Ses connaissances s'arrêtent à une date limite ; sans réponse, il peut donner de fausses informations » | f7, f8 |
| « Seul, il risque des hallucinations (informations inventées). On ne peut pas savoir d'où vient la réponse » | f4 |
| « Un billet de Stanford HAI (mai 2024) rapporte une étude antérieure… Des assistants généralistes y hallucinaient dans 58 % à 82 %… » | f45 |
| « Mettre à jour ses connaissances et prouver la provenance de ses réponses restaient des problèmes ouverts en 2020 » | f1 |
| « On associe donc ce que le modèle a appris dans ses poids à des documents qu'on lui donne » | f1, f2 |
| « Comme dans un examen à livre ouvert, on place sous ses yeux la page utile » | f28 |
| « Tu ajoutes tes documents sans réentraînement coûteux » | f10, f11 |
| « À chaque question, le RAG suit trois étapes : 1. Récupérer… index… similarité d'embeddings… 2. Augmenter… 3. Générer… » | f15, f16, f17, f18, f60, f61 |
| « Le RAG tend à rendre les réponses plus précises sur ton domaine » | f5 |
| « Tu actualises la base en ajoutant des documents. Tu peux contrôler l'accès à chaque passage… » | f37 |
| « Les citations laissent chacun vérifier le document d'origine » | f12 |
| « Si la recherche renvoie de mauvais extraits ou des passages incomplets, la réponse peut rester inexacte » | f22 |
| « Même avec le bon contexte, le LLM peut mal l'exploiter » | f34 |
| « En mai 2024, le préprint de Magesh et ses co-auteurs compare… Ces outils de 2024 hallucinent moins, mais encore dans 17 % à 33 %… » | f44 |
| « Le billet HAI de la même équipe, en droit américain, indique plus de 34 % pour Westlaw. Pour cette étude, une réponse hallucinée… » | f46, f47, f48, f64 |
| « Les passages ajoutés augmentent les tokens… sur API payante, cela coûte plus cher. En local, la réponse ralentit et la fenêtre de contexte… » | f25, f62, f63 + règle de la formation |
| « Traite tout extrait comme une entrée non fiable. Un document peut cacher une injection de prompt… » | f24 |
| « En droit, une erreur a des conséquences réelles : renvoie vers un professionnel si besoin. » | règle de la formation |
| « Des consignes claires aident le modèle à suivre les extraits » | f23 |


## Plan (reprise) — 2026-11-27

### Décisions
- **Refonte complète du plan au nouveau format (1 200 à 2 000 mots, guide pédagogique § 1.4)** : reprise à partir des acquis de la v1 relue (relecture 1) en développant le cœur explicatif (`mecanisme` en 7 étapes), l'analogie avec sa limite explicite, un schéma SVG en 7 éléments, deux exemples Python progressifs, trois erreurs fréquentes structurées (symptôme / cause / correction), deux mini-exercices et la section « À retenir ».
- **Explication du *pourquoi* à chaque étape du mécanisme** : au lieu d'enchaîner des faits sourcés, le mécanisme relie explicitement la cause et l'effet — pourquoi le LLM seul échoue (`f1`, `f4`, `f7`, `f8`, `f9`, `f14`, `f45`), pourquoi le RAG évite un réentraînement coûteux et facilite mises à jour et droits d'accès (`f2`, `f5`, `f10`, `f11`, `f37`), comment les trois étapes (Récupérer par l'application via un index d'embeddings du module 3.3, Augmenter le prompt, Générer) réduisent les hallucinations en plaçant les faits directement dans le contexte d'entrée (`f3`, `f12`, `f13`, `f15`, `f16`, `f17`, `f18`, `f28`, `f60`, `f61`), pourquoi le RAG reste faillible côté recherche et côté génération (`f22`, `f23`, `f33`, `f34`, `f38`, `f39`, `f42`, `f44`, `f46`, `f47`, `f48`, `f64`), et quels sont ses impacts en coût, latence locale, fenêtre de contexte (module 3.1) et sécurité (`f24`, `f25`, `f62`, `f63` + règle de la formation).
- **Conservation stricte des acquis de la relecture 1** : attribution exacte du chiffre 58 % à 82 % au billet Stanford HAI (mai 2024) rapportant une étude antérieure sur des questions juridiques (`f45`), sans l'attribuer à une étude non lue ; mention de l'étude Magesh et al. en droit américain (`f44`, `f48`, `f64`), de l'écart avec « plus de 34 % pour Westlaw » (`f46`) et de la définition bimodale de l'hallucination (`f47`) ; fidélité à Lewis 2020 (`f1`) ; nuance sur « Générer » (`f18`) ; distinction nette entre API payante (`f25`) et exécution locale (`f62`, `f63`) ; renvoi lisible vers « la leçon sur la chaîne du RAG, plus loin dans ce module » au lieu du slug brut `chaine-rag`.
- **Deux exemples Python progressifs, déterministes et exécutables** : l'exemple 1 compare le prompt sans RAG (question nue) et le prompt augmenté sur deux fiches fictives de l'association de Bafoussam ; l'exemple 2 passe à trois fiches fictives pour illustrer concrètement deux cas d'échec réalistes — absence de fiche gérée proprement par `next(..., None)` et mot commun qui fait remonter la mauvaise fiche dans le prompt. Tous deux restent sous 40 lignes, sans dépendance externe ni serveur Ollama.
- **Trois erreurs fréquentes conformes au retour de reprise** : le plan inclut explicitement les trois confusions demandées par la note de reprise (croire que le modèle cherche lui-même, croire qu'un RAG ne se trompe plus, injecter trop de passages et saturer la fenêtre de contexte), chacune avec symptôme, cause sourcée et correction actionnable.
- **Deux mini-exercices complémentaires** : le premier reprend le classement des quatre cas déjà validé à la relecture 1 ; le second fait appliquer le mécanisme sur l'exemple 2 (prévoir à la main ce que le prompt contient sur deux nouvelles questions et localiser l'erreur à l'étape **Récupérer**).
- **Schéma lisible sur mobile** : 7 éléments (sous le plafond de 8) retraçant Question → 1. Récupérer (application) ↔ Index → Passages → 2. Augmenter (prompt) → 3. Générer (LLM) → Réponse avec citation.
- **Sujet unique vérifié** : la notion traite un seul sujet — le principe du RAG (pourquoi il existe, comment ses trois étapes réduisent les hallucinations et où il échoue encore) — sans empiéter sur l'architecture détaillée (`chaine-rag`), l'implémentation Ollama (`premier-rag`), la comparaison au long contexte (`rag-ou-contexte-long`) ni la taxonomie FP1–FP7 (`anatomie-echec-rag`).

### Écarté
- **Ajout de nouveaux faits dans `sources.yaml`** : inutile pour cette reprise ; les 38 faits retenus dans `faits_utilises` (déjà tous présents dans `sources.yaml` avec leurs citations exactes) couvrent l'ensemble du mécanisme, des limites et des erreurs fréquentes. Le fait `f50` (retiré lors de la relecture 1) n'a pas été repris.
- **Comparaison approfondie RAG vs fine-tuning (`f19`, `f20`, `f26`, `f27`, `f29`–`f32`, `f36`)** : toujours écartée, car le fine-tuning n'est enseigné qu'au module 3.7 (`docs/glossaire.md`). Le plan explique uniquement pourquoi le RAG évite de réentraîner le modèle (`f10`, `f11`, `f37`), notion déjà acquise.
- **Appel réel à un modèle Ollama dans les exemples** : écarté de cette leçon conceptuelle ; l'exécution d'un premier RAG en local est le sujet dédié de la leçon 3 (`premier-rag`), et comparer les prompts en pur Python suffit pour montrer concrètement l'effet d'Augmenter et d'une mauvaise récupération de manière 100 % déterministe.
- **Taxonomie complète FP1–FP7 (`f40`, `f41`, `f43`, `f49`)** : réservée à la leçon 5 (`anatomie-echec-rag`) ; seuls les principes fondamentaux utiles dès le début (`f38`, `f39`, `f42`) sont retenus.
- **Mention « en droit américain » collée directement sur le chiffre 58 % à 82 % (`f45`)** : la page lue (`stanford-hai-legal-rag`) écrit `on legal queries` pour l'étude antérieure (`f45`) et `In the American legal system` pour le contexte juridique analysé dans le billet de mai 2024 (`f48`). Conformément à la règle « le renvoi prouve la phrase », `f45` reste formulé « sur des questions juridiques » et « en droit américain » reste rattaché à l'évaluation de mai 2024 (`f44`, `f46`, `f48`).

### Doutes
- **Nombre d'encadrés `<Erreur>` à la rédaction** : le guide pédagogique § 1.4 recommande « un ou deux encadrés `<Erreur>` » par notion et le gabarit de `plan.yaml` indique `# 1 ou 2 erreurs fréquentes`, tandis que la note de reprise liste trois erreurs précises (croire que le modèle cherche lui-même ; croire qu'un RAG ne se trompe plus ; mettre trop de passages). Les trois figurent dans `erreurs:` du plan pour répondre intégralement à la note de reprise ; il faudra vérifier lors du contrôle du plan et de la rédaction si trois `<Erreur>` passent sans alerte ou s'il vaut mieux en regrouper une dans le corps de texte / `<Attention>`.
- **Statut juridique du code du travail camerounais** : la fiche du module indique toujours `TODO(vérifier)` et `sources.yaml` ne contient aucun texte officiel camerounais. Les exemples et mini-exercices restent donc explicitement fondés sur des fiches internes fictives de l'association de Bafoussam.
- **Entrée `hallucination` dans `docs/glossaire.md`** : déjà signalé précédemment ; le terme sera défini en ligne à sa première apparition faute d'entrée dans le glossaire (hors périmètre de cette tâche).


## Rédaction (reprise) — 2026-11-27

### Décisions
- **Respect intégral du plan repris (`plan.yaml`) et du déroulé du guide pédagogique § 1.4** : ouverture sur le fil rouge de l'association de défense des travailleurs de Bafoussam, exposé des limites du LLM seul, introduction du principe avant le terme **RAG** en gras, analogie de l'examen à livre ouvert avec sa limite explicite, schéma SVG des trois étapes, mécanisme expliqué pas à pas en montrant *pourquoi* le RAG réduit les hallucinations et où il reste faillible, encadré `<Attention>` unique (coût API, latence/fenêtre de contexte en local, injection de prompt, renvoi vers un professionnel), deux exemples Python progressifs, trois erreurs fréquentes, deux mini-exercices avec solutions raisonnées, puis `#### À retenir`.
- **Conservation stricte des acquis de la relecture 1** : chiffre 58 % à 82 % attribué au billet Stanford HAI (mai 2024) rapportant une étude antérieure sur des questions juridiques (`f45`), sans citer une étude non lue ; préprint de Magesh et al. en droit américain (17 % à 33 %, `f44`), écart avec « plus de 34 % pour Westlaw » dans le billet HAI (`f46`) et définition bimodale de l'hallucination (`f47`) ; fidélité à Lewis 2020 (`f1`) ; nuance sur « Générer » (`f18`) ; recherche assurée par l'application via similarité d'embeddings du module 3.3 (`f60`, `f61`) avec renvoi lisible (« la leçon sur la chaîne du RAG, plus loin dans ce module ») ; distinction API payante (`f25`) vs exécution locale sur 8 Go sans GPU (`f62`, `f63` + règle de la formation).
- **Schéma SVG minimal et lisible sur mobile (`assets/pourquoi-rag-schema.svg`)** : 7 éléments conformes au plan, `viewBox="0 0 460 516"`, tailles de police 19 et 20 unités SVG (environ 14,9 px et 15,7 px une fois réduit à 360 px de large), couleurs moyennes sans noir ni blanc purs (`#0d9488`, `#2563eb`, `#b45309`, `#64748b`) avec fonds translucides (`fill-opacity="0.12"`), différenciation par formes (pilules pour entrées/sorties, rectangles pleins numérotés pour les trois étapes, rectangle pointillé avec double flèche pour l'index), sans script ni lien externe.
- **Deux scripts Python autonomes, déterministes et complémentaires** : `rag_compare.py` compare la question envoyée seule et le prompt augmenté sur deux fiches fictives ; `rag_pitfalls.py` ajoute une troisième fiche fictive (`Fiche-03`) et montre le refus propre d'une question hors sujet via `next(..., None)` ainsi qu'un piège de mot commun (« lettre » dans `Fiche-02` au lieu de `Fiche-03`). La question piège de l'exemple 2 (« lettre de réclamation ») est volontairement distincte de celle du mini-exercice 2 (« fiche de paie manquante ») pour que l'apprenant applique réellement le raisonnement à un cas nouveau.
- **Trois encadrés `<Erreur>`** : repris tels que prévus dans `plan.yaml` et dans la note de reprise (croire que le LLM cherche lui-même, croire qu'un RAG ne se trompe plus, injecter trop de passages), chacun structuré en Symptôme / Cause / Correction.
- **Vocabulaire et définitions en ligne** : seul **RAG** est introduit comme terme nouveau en gras (catégorie A, masculin, conforme à `docs/glossaire.md`) ; les termes déjà vus ou notions de soutien (`LLM`, `poids`, `hallucinations`, `index`, `embeddings`, `prompt`, `tokens`, `API`, `fenêtre de contexte`, `injection de prompt`) sont brièvement redéfinis à leur première apparition.

### Écarté
- **Comparaison détaillée RAG vs fine-tuning et appel réel à Ollama** : déjà écartés au plan (le fine-tuning est au module 3.7 ; le premier RAG local avec Ollama est la leçon `premier-rag`).
- **Mot « demander » dans le libellé de `Fiche-03` de l'exemple 2** : écarté car le mot « demande » de la question hors sujet (« Où déposer une demande de passeport ? ») aurait correspondu par sous-chaîne à « demander » ; remplacé par « procédure de réclamation écrite » pour garantir le retour `None` attendu sur le cas hors sujet.
- **Citation d'un article réel du code du travail camerounais** : écartée faute de source officielle camerounaise dans `sources.yaml` (la fiche indique `statut juridique TODO(vérifier)`). Les fiches des exemples sont explicitement annoncées comme fictives.

### Doutes
- **Exécution des scripts Python, lint Ruff et mesure exacte des mots et phrases** : je ne peux lancer aucune commande ; le pilote vérifiera l'exécution de `rag_compare.py` et `rag_pitfalls.py`, la correspondance exacte des blocs `text`, le respect de la fourchette 1 200 à 2 000 mots, la longueur des phrases (20 mots au plus) et le rendu visuel du schéma SVG.
- **Trois encadrés `<Erreur>`** : déjà signalé au plan ; le guide pédagogique § 1.4 indique « un ou deux encadrés `<Erreur>` », tandis que la note de reprise et `plan.yaml` en demandent trois. À ajuster si le contrôle automatique ou la relecture préfère n'en garder que deux.
- **Entrée `hallucination` dans `docs/glossaire.md`** : déjà signalé précédemment ; défini en ligne dans la leçon, non ajouté au glossaire (hors périmètre de cette tâche).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un LLM apprend sur des données publiques d'Internet disponibles lors de son entraînement. Ces textes peuvent ne pas suffire… » | f14 |
| « Ses données d'entraînement restent figées et imposent une date limite à ses connaissances. » | f7 |
| « Quand tu attends une réponse précise et actuelle, il peut rester vague ou dépassé. » | f9 |
| « S'il ne connaît pas la réponse, il peut aussi présenter de fausses informations » | f8 |
| « Un LLM stocke ses connaissances dans ses poids… Il peine à y accéder avec précision. Mettre à jour ses connaissances… » | f1 |
| « Utilisé seul, le modèle reste exposé aux hallucinations… Tu ne peux pas non plus savoir d'où vient sa réponse » | f4 |
| « En mai 2024, un billet de Stanford HAI rapporte une étude antérieure… 58 % à 82 % des cas » | f45 |
| « On associe ce qu'il a appris dans ses poids à une base externe modifiable… » | f2 |
| « Pense à un examen à livre ouvert » | f28 |
| « Grâce au RAG, tu ajoutes tes documents sans réentraîner le modèle. Ses poids restent intacts, ce qui évite les coûts… » | f10, f11 |
| « Quand une permanence change, tu corriges ou ajoutes simplement une fiche dans ta base » | f5 |
| « Tu peux aussi contrôler qui accède à chaque passage, par exemple une note réservée aux juristes » | f37 |
| « À chaque question d'un travailleur, un système RAG suit trois étapes dans un ordre précis » | f16, f17, f18 |
| « 1. Récupérer (retrieve) : c'est ton application qui cherche, jamais le LLM » | f13 |
| « À partir de la question, elle interroge un index… Dans un vrai RAG, cette recherche compare des embeddings… » | f16, f60, f61 |
| « 2. Augmenter (augment) : ton application construit un seul prompt… données d'ancrage… consignes strictes… » | f15, f17, f23 |
| « 3. Générer (generate) : le LLM reçoit ce prompt augmenté… réduit les inexactitudes et permet de citer des sources… » | f15, f18 |
| « Il s'appuie sur sa mémoire en contexte : les faits utiles sont placés directement dans son entrée » | f28 |
| « Les réponses deviennent ainsi plus précises et plus factuelles qu'avec un modèle seul » | f3 |
| « Elles gagnent en crédibilité sur ton domaine précis » | f5 |
| « Grâce aux citations, chaque travailleur peut aussi ouvrir la fiche d'origine et vérifier la réponse lui-même » | f12 |
| « Il cumule les faiblesses d'un moteur de recherche et celles d'un LLM » | f38 |
| « Si l'application renvoie des passages hors sujet ou incomplets, la réponse peut rester fausse ou incomplète » | f22 |
| « En droit américain, des textes proches par le sens peuvent rester inapplicables selon la juridiction ou la période » | f48 |
| « Si la réponse manque dans tes fiches, un sujet proche peut tromper le système… Trop de bruit ou de contradictions… » | f39, f42 |
| « Trop d'extraits hors sujet noient l'information utile. Même avec le bon contexte sous les yeux, le LLM peut encore mal l'exploiter » | f33, f34 |
| « En mai 2024, le préprint de Magesh et ses co-auteurs compare… 17 % à 33 % des cas » | f44 |
| « Le billet de Stanford HAI de la même équipe, en droit américain, indique plus de 34 % pour Westlaw. Une réponse hallucinée y est… » | f46, f47, f48, f64 |
| « Les extraits ajoutés augmentent le nombre de tokens… API payante… interroger l'index ajoute du calcul… fenêtre de contexte » | f25, f62, f63 + règle de la formation |
| « Traite toujours chaque passage récupéré comme une entrée non fiable. Un document peut cacher une injection de prompt… » | f24 |
| « En droit, une mauvaise réponse a des conséquences réelles… Ton assistant doit donc renvoyer vers un juriste… » | règle de la formation |
| « En réalité, il lit seulement les passages que ton application a extraits et placés dans le prompt » (Erreur 1) | f16, f17 |
| « Même avec le bon extrait, le LLM peut mal l'exploiter » (Erreur 2) | f34 |
| « Il peut aussi produire une citation qui ne prouve pas son affirmation » (Erreur 2) | f47 |
| « impose des consignes strictes de citation et de refus » (Erreur 2) | f23 |
| « Vérifie toujours la fiche citée » (Erreur 2) | f12 |
| « Les extraits inutiles noient la bonne réponse » (Erreur 3) | f33 |
| « et peuvent vite saturer la fenêtre de contexte » (Erreur 3) | f63 |


## Correction 1 — 2026-11-27

### Décisions
- **Bloquant `phrase-tres-longue` (texte alternatif du schéma SVG, l. 23)** :
  - *Cause* : le texte alternatif de `pourquoi-rag-schema.svg` décrivait les trois étapes en une seule phrase reliée par des points-virgules (57 mots mesurés par le pilote, limite à 20 mots).
  - *Changement* : découpage en cinq phrases complètes et courtes séparées par des points, tout en conservant la description intégrale des sept éléments du schéma (`Question du travailleur`, `1. Récupérer`, `Index des documents`, `Passages pertinents`, `2. Augmenter`, `3. Générer`, `Réponse avec citation`).
- **Alerte `fait-sans-renvoi` n° 1 (billet Stanford HAI, l. 9)** :
  - *Cause* : la date « mai 2024 » apparaissait dans la phrase introductive, tandis que le renvoi `[^stanford-hai-legal-rag]` n'était posé que sur la phrase suivante contenant « 58 % à 82 % ».
  - *Changement* : regroupement de la date (« mai 2024 ») et de la fourchette chiffrée (« 58 % à 82 % des cas ») dans la phrase qui porte directement `[^stanford-hai-legal-rag]` (`f45`), sans répéter le même renvoi dans le paragraphe et en gardant les acquis de la relecture 1 (billet rapportant une étude antérieure sur des questions juridiques, sans l'attribuer à une étude non lue).
- **Alerte `fait-sans-renvoi` n° 2 (préprint Magesh et al., l. 39)** :
  - *Cause* : la date « mai 2024 » et le nom de modèle « GPT-4 » figuraient dans la première phrase sans renvoi, alors que `[^magesh-2024-legal-rag]` était sur la deuxième phrase (« 17 % à 33 % »).
  - *Changement* : la première phrase présente l'évaluation sans date ni nom de modèle, et la seconde porte ensemble la date (« mai 2024 »), la comparaison à GPT-4, la fourchette « 17 % à 33 % des cas » et le renvoi `[^magesh-2024-legal-rag]` (`f44`).
- **Alerte `fait-sans-renvoi` n° 3 (billet Stanford HAI, Westlaw > 34 %, l. 39–41)** :
  - *Cause* : la phrase portant le chiffre « plus de 34 % pour Westlaw » précédait la phrase de définition de l'hallucination qui seule portait `[^stanford-hai-legal-rag]`.
  - *Changement* : isolement du billet Stanford HAI dans un paragraphe dédié : présentation du billet, définition exacte de l'hallucination reprise de la relecture 1 (`f47`), puis phrase finale regroupant « en droit américain » (`f48`), la date (« mai 2024 »), « plus de 34 % pour Westlaw » (`f46`) et le renvoi `[^stanford-hai-legal-rag]`.
- **Alerte `action-refusee` du rapport précédent** :
  - *Cause* : lors de la passe précédente, un appel `read_file` avait visé un chemin tronqué ou inexistant (`versions/v2/lecon.m`).
  - *Changement* : aucun accès à un chemin supposé ou inexistant dans cette passe ; seuls les fichiers présents et vérifiés ont été ouverts.

### Écarté
- **Répétition d'un même renvoi `[^id]` sur deux phrases consécutives d'un même paragraphe** : écartée pour respecter la règle de lisibilité (« ne répète pas le même renvoi dans un même paragraphe ») tout en garantissant que chaque phrase datée ou chiffrée porte son renvoi.
- **Modification du reste de `lecon.mdx` (exemples Python, sorties, erreurs fréquentes, mini-exercices, notes de bas de page) et de `assets/pourquoi-rag-schema.svg`** : laissés inchangés car déjà validés sans erreur ni alerte par les contrôles du pilote.

### Doutes
- **Mesure exacte des phrases modifiées et nombre total de mots** : je ne peux lancer aucune commande ; le pilote vérifiera le nouveau décompte de mots, la longueur de chaque phrase modifiée (notamment les cinq phrases du texte alternatif) et l'absence d'alerte `fait-sans-renvoi`.

### Table des affirmations (phrases modifiées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un billet de Stanford HAI rapporte une étude antérieure de ses chercheurs… Ce billet de mai 2024 indique que des assistants généralistes y hallucinaient dans 58 % à 82 % des cas » | f45 |
| « Le préprint de Magesh et ses co-auteurs évalue des outils RAG juridiques commerciaux. En mai 2024, ces outils hallucinent moins que GPT-4, mais encore dans 17 % à 33 % des cas » | f44 |
| « Le billet de Stanford HAI de la même équipe précise ce qui compte comme hallucination. Une réponse hallucinée y est soit fausse… En droit américain, ce billet de mai 2024 indique plus de 34 % pour Westlaw » | f46, f47, f48, f64 |
