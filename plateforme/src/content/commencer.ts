/**
 * Page « Par où commencer » : tous les modules du parcours unique, dans l'ordre.
 * Source de vérité : docs/programme.md (titres et contenus repris du programme).
 * Espaces insécables ( ) avant ? : ! comme en typographie française.
 */

export const intro = {
  title: "Par où commencer ?",
  lead: "Par le début. Un seul parcours, 7 étapes, du premier code jusqu'au métier. En 0.0, seul le diagnostic compte. Tu maîtrises déjà un autre module ? Passe son QCM et son exercice clé : s'ils sont réussis, passe au suivant.",
  status: "Les cours sont en cours de rédaction et seront publiés module par module.",
};

/** `capstone` : le projet final, numéroté 6.1 mais compté à part (docs/programme.md). */
export type Module = { id: string; title: string; content: string; capstone?: boolean };

export type Etape = {
  n: number;
  title: string;
  project: string;
  modules: Module[];
};

export const etapes: Etape[] = [
  {
    n: 0,
    title: "Fondations",
    project: "Un outil en ligne de commande qui analyse un dataset public local",
    modules: [
      {
        id: "0.0",
        title: "Préparer son PC",
        content: "Installer Python, Git et VS Code (avec WSL sous Windows), télécharger le dépôt de la formation et vérifier que tout fonctionne.",
      },
      { id: "0.1", title: "Python pour l'ingénieur", content: "Types, fonctions, classes, modules, fichiers, exceptions, environnements virtuels, typage, PEP 8." },
      { id: "0.2", title: "Outils du développeur", content: "Terminal Linux, Git et GitHub, VS Code, Markdown." },
      { id: "0.3", title: "Code de qualité", content: "Tests avec pytest, débogage, lisibilité, documentation, bases d'algorithmique." },
      { id: "0.4", title: "Maths pour l'IA", content: "Vecteurs et matrices, dérivées et gradient, probabilités et statistiques, avec NumPy." },
      { id: "0.5", title: "Données et API", content: "JSON, CSV, appels HTTP, SQL de base." },
      { id: "0.6", title: "Théorie de l'apprentissage et statistiques inférentielles", content: "Entropie, biais-variance, intervalles de confiance, tests d'hypothèses, taille d'échantillon, causalité." },
      { id: "0.7", title: "Optimisation", content: "Descente de gradient, momentum, Adam et AdamW, learning rate schedules, régularisation, initialisation." },
      { id: "0.8", title: "Systèmes et réseaux", content: "TCP/IP, DNS, TLS, processus Linux, conteneurs, stockage, mémoire, diagnostic de pannes." },
    ],
  },
  {
    n: 1,
    title: "Données et machine learning",
    project: "Un modèle de prédiction entraîné en partie sur des données que tu as collectées",
    modules: [
      { id: "1.1", title: "Développement assisté par IA", content: "Assistants de code, décrire une tâche, relire et tester le code généré, limites et risques." },
      { id: "1.2", title: "Manipulation de données", content: "pandas, nettoyage, valeurs manquantes, jointures, agrégations, visualisation." },
      { id: "1.3", title: "Données terrain : collecte et annotation", content: "Formulaires mobiles, consentement, anonymisation, annotation, contrôle qualité." },
      { id: "1.4", title: "Fondements du ML", content: "Supervisé ou non, surapprentissage, biais et variance, découpage des données, fuite de données." },
      { id: "1.5", title: "Algorithmes essentiels", content: "Régressions, arbres, random forest, gradient boosting, k-means, PCA." },
      { id: "1.6", title: "Évaluation et optimisation", content: "Métriques, validation croisée, hyperparamètres, classes déséquilibrées." },
      { id: "1.7", title: "Feature engineering, pipelines et séries temporelles", content: "Encodage, normalisation, pipelines scikit-learn, prévision, SHAP." },
      { id: "1.8", title: "Communiquer les résultats", content: "Rapport d'analyse, tableau de bord Streamlit, présentation non technique." },
      { id: "1.9", title: "Benchmarking rigoureux et méthodologie de mesure", content: "Warm-up, répétitions, biais de mesure, intervalles de confiance, comparer deux implémentations." },
    ],
  },
  {
    n: 2,
    title: "Deep learning",
    project: "Un classifieur de maladies des plantes, optimisé pour mobile",
    modules: [
      { id: "2.1", title: "Réseaux de neurones de zéro", content: "Perceptron, couches denses, activations, rétropropagation, fonctions de perte." },
      { id: "2.2", title: "PyTorch", content: "Tenseurs, autograd, Dataset et DataLoader, boucle d'entraînement sur processeur." },
      { id: "2.3", title: "Vision par ordinateur", content: "CNN, augmentation de données, transfer learning avec des modèles légers." },
      { id: "2.4", title: "Séquences et Transformers", content: "Embeddings, attention, architecture Transformer, tokenisation, Hugging Face." },
      { id: "2.5", title: "Entraîner efficacement", content: "Régularisation, suivi d'expériences, quantification, distillation, export ONNX." },
      { id: "2.6", title: "Entraînement distribué", content: "DDP, sharding, budget mémoire et budget temps, mixed precision, avec une expérience réduite sur processeur." },
      { id: "2.7", title: "Performance engineering et profilage", content: "Profilage CPU et GPU, flame graphs, goulots, optimisation du DataLoader et de la mémoire." },
    ],
  },
  {
    n: 3,
    title: "LLM, RAG et agents",
    project: "Un assistant RAG sur des documents officiels et un agent avec outils, utilisables hors ligne",
    modules: [
      { id: "3.1", title: "Comprendre les LLM", content: "Pré-entraînement, tokens, contexte, température, coûts, modèles fermés et ouverts." },
      { id: "3.2", title: "Prompt engineering et sorties structurées", content: "Instructions, exemples, raisonnement, JSON validé, function calling." },
      { id: "3.3", title: "Embeddings et recherche vectorielle", content: "Similarité, bases vectorielles légères en local, recherche hybride." },
      { id: "3.4", title: "RAG en profondeur", content: "Découpage, reranking, citations, réponses « je ne sais pas », PDF et tableaux." },
      { id: "3.5", title: "Évaluation des systèmes LLM", content: "Jeux de test, fidélité, pertinence, LLM-as-a-judge, non-régression." },
      { id: "3.6", title: "Agents et outils", content: "Boucle agent, appels d'outils, MCP, mémoire, garde-fous, évaluation des agents." },
      { id: "3.7", title: "Fine-tuning", content: "Quand fine-tuner, LoRA et QLoRA, préparation des données, évaluation." },
      { id: "3.8", title: "IA en local et sur appareil", content: "Choix du modèle selon le matériel, quantification, Ollama, llama.cpp, RAG 100 % local." },
      { id: "3.9", title: "Langues africaines peu dotées", content: "Tokenisation, jeux de données existants, traduction, reconnaissance vocale, évaluation." },
      { id: "3.10", title: "Multimodal, voix et génération d'images", content: "Vision et texte, reconnaissance et synthèse vocales, génération d'images." },
      { id: "3.11", title: "Théorie des LLM", content: "Scaling laws, tokenisation, quantification, attention, architectures modernes, inférence, alignement." },
      { id: "3.12", title: "Multimodal avancé", content: "Modèles vision-langage, vidéo, audio en streaming, 3D, world models, RAG multimodal." },
      { id: "3.13", title: "Interprétabilité mécaniste", content: "Probing, cartes d'attention, circuits, superposition, sparse autoencoders." },
    ],
  },
  {
    n: 4,
    title: "Production",
    project: "La mise en production de l'assistant de l'étape 3",
    modules: [
      { id: "4.1", title: "Travailler comme en entreprise", content: "Tickets, commits et pull requests propres, auto-revue, contribution open source." },
      { id: "4.2", title: "Construire une API", content: "FastAPI, validation, authentification, async, streaming des réponses LLM." },
      { id: "4.3", title: "Conteneurs", content: "Docker, images légères, docker-compose, secrets et variables d'environnement." },
      { id: "4.4", title: "Déploiement cloud", content: "Offres gratuites ou peu chères, notions AWS, GCP, Azure, serverless." },
      { id: "4.5", title: "Pipelines de données", content: "ETL, orchestration, qualité des données, Parquet, DuckDB." },
      { id: "4.6", title: "CI/CD et qualité", content: "GitHub Actions, tests, évaluations LLM dans la CI, versionnage des modèles." },
      { id: "4.7", title: "Observabilité", content: "Logs, métriques, traces, suivi des appels LLM, dérive, alertes." },
      { id: "4.8", title: "Performance et coûts", content: "Cache, batching, routage entre modèles, mode dégradé, faible bande passante." },
      { id: "4.9", title: "Architecture de systèmes d'IA", content: "Files de tâches, bases de données, montée en charge, compromis." },
      { id: "4.10", title: "Systèmes distribués pour l'IA", content: "Files et streams, cohérence, consensus, idempotence, capacity planning, tracing." },
      { id: "4.11", title: "Inférence à grande échelle : mathématiques de capacité", content: "Cache KV, prefill et decode, throughput, latence, nombre de GPU, coût par utilisateur." },
      { id: "4.12", title: "Performance engineering à l'échelle", content: "Mesurer un serveur LLM sous charge, trouver le goulot et le point de saturation, optimiser." },
    ],
  },
  {
    n: 5,
    title: "Sécurité et éthique",
    project: "L'audit de sécurité et de biais d'un système d'IA existant",
    modules: [
      { id: "5.1", title: "Sécurité des applications LLM", content: "Injection de prompt, fuite de données, outils dangereux, permissions minimales." },
      { id: "5.2", title: "Biais, équité, fiabilité", content: "Mesurer les biais, hallucinations, explicabilité, supervision humaine." },
      { id: "5.3", title: "Données, droit et gouvernance", content: "Lois sur les données personnelles, RGPD, AI Act, licences, model cards." },
      { id: "5.4", title: "Alignement et oversight scalaire", content: "RLHF, DPO, GRPO, reward hacking, Constitutional AI, place de l'humain dans la boucle." },
      { id: "5.5", title: "Sûreté des agents", content: "Sandbox, moindre privilège, monitoring comportemental, kill switch, red teaming d'agents." },
      { id: "5.6", title: "Green AI et IA durable", content: "Mesurer l'empreinte d'un modèle, la réduire, choisir entre petit et grand modèle." },
    ],
  },
  {
    n: 6,
    title: "Capstone et carrière",
    project: "Ta solution complète, utilisée par un utilisateur réel et présentée en anglais en vidéo",
    modules: [
      { id: "6.1", title: "Projet capstone", content: "Cadrage, prototype, industrialisation, deux semaines d'usage par un utilisateur réel, itération, livraison.", capstone: true },
      { id: "6.2", title: "Produit et entrepreneuriat", content: "Choisir un problème, UX d'un produit d'IA, coût, prix, financements." },
      { id: "6.3", title: "Carrière", content: "Portfolio, anglais technique, entretiens, visibilité, réseau." },
      { id: "6.4", title: "Cartographie des frontières 2026–2036", content: "AI for science, robotique, calcul confidentiel, économie de l'IA, réglementation, recherche ouverte." },
    ],
  },
];

/**
 * La section finale du parcours : les grands projets, rangés par familles (09-projets/).
 * Chaque famille est un module, chaque projet un chapitre, chaque étape d'expert une leçon.
 */
export const grandsProjets: Etape = {
  n: 9,
  title: "Les grands projets",
  project: "Ton portfolio : des projets réels dans plusieurs familles",
  modules: [
    { id: "9.1", title: "Assistants documentaires", content: "Citer la loi, lire des scans, respecter les droits d'accès, répondre aux questions globales, interroger des chiffres, fonctionner hors ligne." },
    { id: "9.2", title: "Agents opérationnels", content: "Un back-office, un serveur MCP, des dossiers traités sur plusieurs sessions, un navigateur, un bac à sable de code." },
    { id: "9.3", title: "Systèmes multi-agents", content: "Une équipe de recherche, un support à plusieurs spécialistes, une centrale d'achat qui négocie, un agent ou plusieurs tranché par la mesure." },
    { id: "9.4", title: "Commercial et relation client", content: "Un commercial virtuel, un support WhatsApp, une recommandation de produits, une qualification de prospects." },
    { id: "9.5", title: "Modèles sur mesure", content: "Fine-tuning LoRA, distillation, GRPO, DPO, retriever adapté, traduction en langue locale." },
    { id: "9.6", title: "IA locale et embarquée", content: "Un assistant confidentiel sur PC, un diagnostic sur téléphone sans réseau, un serveur de PME, un parc de tablettes." },
    { id: "9.7", title: "Voix, vision et contenu", content: "Un studio multilingue, un serveur vocal, des reçus lus par la vision, des comptes rendus, des visuels de marque." },
    { id: "9.8", title: "Données et prédiction", content: "Prévoir la demande, scorer un crédit, arrêter la fraude, trier une récolte par la vision." },
    { id: "9.9", title: "Plateformes à grande échelle", content: "100 000 utilisateurs, une passerelle LLM, l'évaluation continue, 5 millions de documents, 300 clients sur une plateforme." },
    { id: "9.10", title: "IA de confiance", content: "Test d'intrusion, garde-fous, audit de biais, mise en conformité." },
    { id: "9.11", title: "Collecte et veille", content: "Un observatoire des prix, un agrégateur immobilier, une veille de l'emploi, une veille concurrentielle, un corpus en langues africaines." },
    { id: "9.12", title: "Automatisation d'entreprise", content: "Une société de livraison, la facturation d'un cabinet, les courriels d'un transitaire, une école, les processus RH." },
  ],
};

/** Grande section 7 : devenir expert en collecte de données, scraping et automatisation, avec l'IA. */
export const collecte: Etape = {
  n: 7,
  title: "Collecte de données et automatisation avec IA",
  project: "Les projets de la famille 9.11 « Collecte et veille »",
  modules: [
    { id: "7.1", title: "Le web vu par un scraper", content: "HTTP, HTML et DOM, sélecteurs CSS et XPath, outils du développeur, API cachées, pages dynamiques, comment les sites voient les robots." },
    { id: "7.2", title: "Extraire proprement", content: "httpx, parseurs, paginations, tableaux, PDF et tableurs, données propres et validées, stockage, historique, tests." },
    { id: "7.3", title: "Scraper à grande échelle", content: "Scrapy, asynchrone, politesse, stratégies de crawl, crawl incrémental, planification, surveillance, Common Crawl et corpus." },
    { id: "7.4", title: "Automatiser un navigateur", content: "Playwright, interception réseau, sessions et fichiers, démarches sur des portails, tests et surveillance de sites." },
    { id: "7.5", title: "L'IA au service de la collecte", content: "Extraction par LLM vérifiée, scrapers qui se réparent, vision sur captures, agents navigateur, veille intelligente." },
    { id: "7.6", title: "Automatiser des tâches", content: "Excel, PDF, courriels, WhatsApp, API et webhooks, paiements mobiles, planification, Prefect, RPA, fiabilité." },
    { id: "7.7", title: "Collecter dans les règles", content: "Conditions d'utilisation, droit d'auteur et bases de données, données personnelles, robots.txt, documentation, vendre la collecte." },
    { id: "7.8", title: "Le scraping responsable : protections, accès et IA", content: "Comment les systèmes anti-robots détectent un robot, la ligne rouge juridique, les accès légitimes (robots vérifiés, requêtes signées, paiement à la collecte), les robots et agents d'IA, protéger un site." },
    { id: "7.9", title: "Architecture distribuée de collecte", content: "Leader et workers, files de messages, partage par domaine, verrous, idempotence, backpressure, reprise après panne." },
    { id: "7.10", title: "Déduplication et crawl incrémental à l'échelle", content: "Doublons exacts, quasi-doublons et doublons sémantiques, requêtes conditionnelles, comparaison de versions, politiques de recrawl." },
    { id: "7.11", title: "Stockage, lineage et versionnage", content: "Stockage objet, Parquet, Iceberg et Delta Lake, DVC, origine de chaque donnée, évolution de schéma, compaction." },
    { id: "7.12", title: "Dimensionner, chiffrer, construire ou acheter", content: "Coût par page, coûts cachés, capacité, modèle financier, construire ou acheter, recommandation à un client." },
    { id: "7.13", title: "Empreintes, détection et blocage : comprendre pour se défendre", content: "Empreintes TLS et navigateur, automatisation détectée, comportement, réputation des IP, défis, diagnostic d'un blocage." },
    { id: "7.14", title: "Défendre son propre site", content: "Rate limiting, pare-feu applicatif, honeypots, vérification des robots, surveillance, réponse à incident, faux positifs." },
    { id: "7.15", title: "Qualité, contrats et tests de données à l'échelle", content: "Contrats de données, tests, profilage, anomalies, datasheets, alertes, quarantaine et remédiation." },
    { id: "7.16", title: "Extraction avancée", content: "Données structurées, tableaux complexes, documents, images, encodages, modèles de document, mesure de la qualité et du coût." },
    { id: "7.17", title: "Collecter pour l'IA : corpus d'entraînement", content: "Common Crawl et corpus ouverts, licences, filtrage, décontamination, données synthétiques, empoisonnement, langues peu dotées." },
    { id: "7.18", title: "Maintenir une flotte de scrapers", content: "Détection de casse, observabilité, réparation assistée, tests par rejeu, incidents, post-mortems, SLA, runbooks." },
    { id: "7.19", title: "Se spécialiser : choisir un domaine de collecte", content: "E-commerce, immobilier, emploi, recherche, finance, presse, données publiques ou santé : sources, pièges, droit et économie." },
    { id: "7.20", title: "Éthique appliquée et pratiques responsables", content: "Charge des serveurs, consentement, souveraineté, impact social, alternatives, transparence, charte et audit." },
    { id: "7.21", title: "L'écosystème de la collecte, 2026-2036", content: "Robots d'IA, décisions de justice, marchés de données, protocoles d'agents, web fédéré, régulation, méthode de veille." },
  ],
};

/** Grande section 8 : l'automatisation no code, de l'audit de processus à la vente de services. */
export const noCode: Etape = {
  n: 8,
  title: "Automatisation no code",
  project: "Les projets de la famille 9.12 « Automatisation d'entreprise »",
  modules: [
    { id: "8.1", title: "Penser une automatisation", content: "Processus métier, déclencheurs et actions, données, erreurs et doublons, no code ou code, accès et données personnelles." },
    { id: "8.2", title: "n8n en profondeur", content: "Nœuds et expressions, webhooks, sous-workflows, gestion d'erreurs, auto-hébergement Docker, sauvegardes, versionnage, licence." },
    { id: "8.3", title: "Les autres plateformes", content: "Make, Zapier, Power Automate, Apps Script, outils ouverts, coût selon le volume, recommander une plateforme." },
    { id: "8.4", title: "L'IA dans le no code", content: "Modèles dans un workflow, documents et courriels, agents, MCP, RAG sans code, évaluation et sécurité." },
    { id: "8.5", title: "Les outils d'une PME", content: "Tableurs, bases no code, formulaires et KoboToolbox, CRM, factures, mobile money, WhatsApp Business." },
    { id: "8.6", title: "Vendre de l'automatisation", content: "Trouver des clients, auditer, chiffrer le gain, devis, livraison, maintenance, freelance ou agence." },
  ],
};

/** Les grandes sections qui suivent les 7 étapes du parcours, dans l'ordre. */
export const grandesSections: Etape[] = [collecte, noCode, grandsProjets];

/** Modules où, pour sauter, un mini-projet s'ajoute au QCM et à l'exercice clé (docs/programme.md, « Sauter un module »). */
export const avecMiniProjet = new Set(["3.5", "3.8", "4.11", "5.4", "5.5", "7.9", "7.12", "7.13", "7.17", "7.18"]);

/** Consolidations, placées après ces étapes (numéro de l'étape → ce qu'on y fait, docs/programme.md). */
export const consolidations: Record<number, string> = {
  2: "reproduire un papier de recherche récent, rattrapage, révisions",
  4: "proposer une contribution open source majeure, rattrapage, révisions",
};

/** Nombre de modules d'une étape, capstone non compris. */
export const countModules = (etape: Etape) => etape.modules.filter((m) => !m.capstone).length;

/** Modules transversaux et spécialisations. `n` : numéro du dossier (10-transversaux, 11-specialisations). */
export type Complement = { n: number; slug: string; label: string; title: string; intro: string; modules: Module[] };

export const complements: Complement[] = [
  {
    n: 10,
    slug: "transversaux",
    label: "Tout au long du parcours",
    title: "Modules transversaux",
    intro: "Quatre modules à suivre en parallèle des étapes. Les preuves se publient au fil du parcours.",
    modules: [
      { id: "T.1", title: "Lire, reproduire, contribuer", content: "Lire un papier, reproduire un résultat sur ta machine, contribuer à un projet open source." },
      { id: "T.2", title: "Écrire un benchmark, un papier", content: "Méthode de mesure, rédaction scientifique, publication, relecture." },
      { id: "T.3", title: "Veille scientifique structurée", content: "Choisir ses sources, filtrer, lire vite, écrire des synthèses utiles." },
      { id: "T.4", title: "Anglais technique C1", content: "Lire, écrire, écouter et défendre ses choix techniques en anglais." },
    ],
  },
  {
    n: 11,
    slug: "specialisation",
    label: "Après l'étape 4",
    title: "Spécialisation",
    intro: "Un track au choix parmi cinq, avec des papiers à lire, des benchmarks à battre et un projet substantiel.",
    modules: [
      { id: "A", title: "Agents et plateformes", content: "Multi-agents, MCP en profondeur, tâches longues, évaluation, gouvernance." },
      { id: "B", title: "Inférence et performance", content: "vLLM, SGLang, quantification avancée, capacity planning, profilage." },
      { id: "C", title: "Sécurité et sûreté", content: "Red teaming avancé, sandboxing, alignement, audit de systèmes d'IA." },
      { id: "D", title: "Multimodal et edge", content: "Vision-langage, audio en streaming, mobile, Raspberry Pi, mesure de l'énergie." },
      { id: "E", title: "Data et collecte à l'échelle", content: "Collecte à grande échelle, dédoublonnage, curation, licences, pipelines distribués." },
    ],
  },
];
