# Journal de production — `0.2/sudo-apt`

## Plan

- **Décisions** : centrer la leçon sur l'installation sécurisée et économe en données de logiciels sous Ubuntu (WSL) : rôle et prudence de `sudo`, cycle `apt` (`update`, `search`, `show`, `install`, `remove`, `autoremove`), lecture systématique de la taille avant confirmation (crucial pour le forfait mobile d'Awa), et distinction claire entre `apt` (paquets système Ubuntu) et `pip` (packages Python dans un `venv` sans `sudo`).
- **Écarté** : les options avancées de `apt-get` pour les scripts, `dpkg -i`, les PPA tiers (déjà mentionnés au module 0.0 mais à éviter pour un débutant ici), et `apt full-upgrade`.
- **Doutes** : sous Git Bash (Windows), `sudo` et `apt` n'existent pas ; les exemples de commandes Linux sont donc rédigés en conformité avec les documentations officielles Ubuntu/Debian lues via `lire_page.py`, avec mention explicite de provenance et de date avant chaque bloc `text`.

## Rédaction

- **Structure** : Problème (Koffi & Aïcha à Lomé/Kara) -> Mécanisme `sudo` (superutilisateur, mot de passe sans étoiles, cache 15 min, prudence) -> Mécanisme `apt` (gestionnaire de paquets, index local, `sudo apt update`, `apt search`, `apt show`) -> Installer, vérifier la taille et supprimer (`sudo apt install`, confirmation de taille, `sudo apt remove`, `--purge`, `sudo apt autoremove`) -> Différence `apt` vs `pip` (tableau comparatif) -> Analogie de l'atelier de Kara et sa limite -> Schéma SVG (`assets/sudo-apt-schema.svg`) -> `<Attention>` -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `gestionnaire de paquets` (catégorie B), `purge` (catégorie B).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Seul le **superutilisateur** (*superuser*, *root*) possède les droits complets sur l'ensemble du système » | f1 |
| « Sur Ubuntu, la connexion directe au compte `root` est désactivée par défaut pour limiter les accidents » | f8 |
| « À la place, tu utilises **sudo** devant une commande précise » | f6 |
| « Ce mot permet à un utilisateur autorisé d'exécuter cette commande avec les privilèges administrateur » | f1, f6 |
| « Sur Ubuntu, le premier compte créé à l'installation fait partie du groupe `sudo` et dispose déjà de cette autorisation » | f7 |
| « Quand tu lances `sudo`, le terminal te demande ton propre mot de passe utilisateur, pas un mot de passe `root` séparé » | f6 |
| « Une fois validé, `sudo` garde ton autorisation en cache pendant 15 minutes dans ce terminal » | f2 |
| « Chaque commande lancée avec `sudo` peut être enregistrée dans les journaux du système » | f3 |
| « Évite aussi de lancer un shell complet comme `sudo sh`, car toutes les commandes tapées ensuite échappent au contrôle par commande de `sudo` » | f5 |
| « Sous Ubuntu, tu passes plutôt par un **gestionnaire de paquets** (*package manager*) officiel nommé **apt** » | f9 |
| « Un **paquet** (*package*) est une archive `.deb` préparée par Ubuntu qui contient un logiciel prêt à installer » | f9 |
| « Plutôt que de contacter internet à chaque recherche, `apt` maintient sur ton disque un **index des paquets** » | f10 |
| « Cet index est une base locale qui liste les logiciels disponibles dans les dépôts configurés sous `/etc/apt/sources.list.d` » | f10 |
| « Pour travailler sur des informations récentes, tu dois d'abord rafraîchir cet index avec `sudo apt update` » | f11, f16 |
| « Cette commande télécharge uniquement la liste des versions disponibles, sans installer ni mettre à jour aucun logiciel » | f16 |
| « Une fois l'index à jour, tu peux explorer le catalogue sans utiliser `sudo` » | f16 |
| « La commande `apt search` cherche un mot ou un motif dans la liste locale des paquets disponibles » | f17 |
| « Pour inspecter un paquet précis avant de l'installer, utilise `apt show` » | f18 |
| « Cette commande affiche la description du logiciel, ses **dépendances**, sa taille de téléchargement et sa taille installée sur le disque » | f18 |
| « Quand tu as trouvé le bon paquet, lance `sudo apt install <nom>` » | f9 |
| « Le gestionnaire `apt` vérifie alors de quels autres paquets ce logiciel a besoin pour fonctionner » | f23 |
| « Ces paquets requis sont aussi récupérés et installés automatiquement » | f23 |
| « Tu peux même installer plusieurs paquets d'un coup en les séparant par des espaces » | f12 |
| « Plus tard, si un logiciel ne te sert plus, tu le retires avec `sudo apt remove <nom>` » | f12 |
| « Par défaut, `apt remove` supprime le programme mais conserve ses fichiers de configuration modifiés » | f19 |
| « Elle ne touche jamais non plus aux fichiers de ton dossier personnel » | f19 |
| « Si tu veux effacer aussi la configuration système du paquet, ajoute `--purge`, avec prudence » | f13 |
| « La commande `sudo apt autoremove` supprime ces paquets devenus inutiles pour libérer de l'espace disque » | f20 |
| « Rassure-toi : les paquets que tu as installés toi-même avec `apt install` ne sont jamais retirés par `autoremove` » | f21 |
| « Le gestionnaire `apt` installe des outils système et des programmes complets pour tout ton Ubuntu, depuis les dépôts Ubuntu, avec `sudo` » | f9 |
| « De son côté, `pip` est l'installateur dédié aux **packages** Python, qu'il télécharge depuis **PyPI** » | f25 |
| « Tu utilises `pip` sans `sudo`, à l'intérieur d'un environnement virtuel (`venv`) propre à ton projet » | f26 |
| « L'outil `pip` ne se coordonne pas avec `apt`, et modifier le Python système avec `pip` peut laisser ton système dans un état incohérent » | f27 |
