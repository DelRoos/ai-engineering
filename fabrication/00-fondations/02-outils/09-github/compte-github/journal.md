# Journal de fabrication — `0.2/compte-github`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « docs.github.com creating an account on GitHub sign up verify email », « GitHub docs configuring two-factor authentication TOTP app GitHub Mobile recovery codes », « GitHub docs about mandatory two-factor authentication contribute code », « créer un compte GitHub sécuriser authentification à deux facteurs tutoriel », « "Username may only contain alphanumeric characters or single hyphens" GitHub docs ».
- Règle commune 18 : seules les pages `docs.github.com/en/…` sont citées ; aucune page `docs.github.com/fr/…`. Licence des docs de GitHub : CC BY 4.0, lue dans `github.com/github/docs/blob/main/LICENSE` (cache du 25 décembre 2026, « Attribution 4.0 International »). Conditions d'utilisation : CC0, indiqué sur la page.
- Pages lues avec `lire_page.py` le 26 décembre 2026 : création de compte (redirigée vers `account-and-profile/how-tos/account-management/…`), 2FA (configuration, obligation, présentation, méthodes de récupération, récupération du compte, pays du SMS), mot de passe fort, plans, politique des noms d'utilisateur, référence des noms, adresses e-mail (concepts et référence), blocage des push, vérification de l'adresse, profil (concepts et tutoriel), GitHub Mobile, conditions d'utilisation, Pro Git fr 6.1, page de téléchargement de KeePassXC ; `git-scm.com/docs/pretty-formats/2.53.0` (page de redirection vide).
- Pages déjà en cache, ouvertes et citées avec leur date de lecture : « Setting your commit email address » (lue le 2026-12-01, déjà citée par 0.0 ; je ne l'ai pas rafraîchie pour ne pas changer le texte que vérifie la leçon de 0.0), `git-config/2.53.0`, `git-commit/2.53.0`, `git-log/2.53.0` (lues le 2026-12-26 vers 5 h par une autre leçon). Règle commune 17 : ces trois pages sont les pages versionnées 2.53.0 (pas de redirection).

### Écarté
- Toutes les pages `docs.github.com/fr/…` (règle 18) et les pages Enterprise Server / Enterprise Cloud (autre produit).
- Règles de caractères du nom d'utilisateur : la seule page officielle trouvée (« Username considerations for external authentication ») vaut pour les comptes gérés d'entreprise ; la phrase « single hyphens » vient d'un paquet npm tiers. La leçon ne donne donc pas de règle de caractères : elle reprend le conseil de la politique des noms (chiffre, tiret, autre orthographe).
- Billet de blog de GitHub de mars 2023 sur la 2FA : la page de la doc donne le même fait, en version à jour.
- `github.com/signup` : non lue, pour rester loin de toute action sur GitHub (règle 19) ; la doc suffit.
- Tutoriels tiers (Packt, Microsoft Learn, cours universitaires) : la doc officielle suffit.
- GitHub Mobile : la page cite Copilot Chat ; la leçon présente seulement GitHub Mobile comme seconde méthode de 2FA (étape 0, aucun assistant d'IA recommandé).

### Doutes
- Deux pages de GitHub se contredisent sur l'adresse non vérifiée : « Email addresses » dit qu'une adresse non vérifiée « does not affect most actions » (f9), « Email addresses reference » liste ce qu'on ne peut pas faire sans elle (créer un dépôt, faire un fork, ouvrir une issue ou une pull request, f7). La leçon suit la liste précise (f7) et dit de vérifier l'adresse tout de suite : le conseil vaut dans les deux lectures.
- Pas de taille de téléchargement publiée pour KeePassXC (page lue) : `TODO(vérifier)` dans la leçon. Les applications TOTP pour téléphone ne sont pas nommées (aucune page lue ne donne une application gratuite pour téléphone avec sa taille) : la leçon dit que la taille dépend de l'application.

## Extraction — 2026-12-26

### Décisions
- 22 sources, 96 faits (f1 à f96), chaque citation recopiée du cache ; `sources.py` : 0 bloquant sur les citations.
- f49 cite un extrait de la liste des pays (« Tanzania Togo Trinidad and Tobago ») : le Togo y est. L'absence du Cameroun et du Burkina Faso ne peut pas se citer ; je l'ai constatée en lisant toute la liste le 26 décembre 2026 (tous les pays relevés dans le journal de travail : ni Cameroon, ni Burkina Faso, ni Gabon, ni Morocco, ni Tunisia, ni Niger).
- Faits gardés pour la trace mais non utilisés dans la version finale : f1, f5, f6, f9 (contradiction, voir Doutes), f13, f16, f17, f20, f30, f33, f44, f46, f48, f50, f73, f82, f86, f87, f88, f96. Les autres sont dans la table des affirmations.

### Écarté
- Passkeys, clés de sécurité, jetons d'accès, clés SSH comme moyen de récupération : hors périmètre ou réservés à 9.2 ; GitHub Mobile seulement en seconde méthode.
- Détails des 45 jours et 7 jours de grâce : remplacés dans la leçon par « reste bloqué jusqu'à l'activation » (faute de place).

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Une seule notion : créer et sécuriser le compte, en six étapes numérotées, identiques dans le texte et dans le schéma (défaut 14).
- Analogie : le compte mobile money (numéro public, code secret, puce). Sa limite porte le point le plus grave de la leçon : pas d'agence chez GitHub, donc les codes de récupération sont vitaux (f52, f59).
- Terme du glossaire : `docs/glossaire.md` a déjà « double authentification (la) », catégorie B, *two-factor authentication*, 2FA (module 0.0). La fiche du module prévoit « authentification à deux facteurs (2FA) (A) ». J'ai suivi le glossaire (priorité 3, et cohérence avec 0.0). L'intégrateur peut aligner la fiche.
- Trois termes nouveaux en gras : **TOTP** (A), **codes de récupération** (B), **adresse noreply** (A). « nom d'utilisateur (*username*) » reste sans gras pour ne pas dépasser trois termes.
- Libellés d'interface : en anglais, entre « », comme dans les leçons de 0.0, et pas en gras, pour que le gras garde un seul sens (terme du glossaire) ; datés une fois (règle 21).
- Dépôt d'essai au début (règle 3), même si Git ne sert qu'à l'étape 5 : son commit, fait avec l'adresse actuelle, est justement le cas que l'exemple 1 corrige.
- Exemples : 1) Koffi lit l'adresse avec `%ae`, passe à l'adresse noreply, constate que le commit n'a pas changé (f61), puis le refait avec `--amend --reset-author --no-edit` ; 2) piège : le réglage `--local` d'Aïcha l'emporte (déjà vu au chapitre 6), diagnostiqué avec `--show-origin` et retiré avec `git config unset --local`.
- Erreurs : téléphone perdu (codes de récupération) ; `--amend` sans `--reset-author` garde l'auteur (f78).

### Écarté
- Une erreur « Awa recopie `ID+ton-pseudo` » : remplacée par l'erreur `--amend` sans `--reset-author`, relevée en vrai et plus fréquente ; le risque de recopie est couvert par « Copie ton adresse exacte depuis la page Emails » et « Mets entre guillemets l'adresse de ta page Emails ».
- Numéro inventé dans l'adresse noreply (comme `12345678+…`) : un vrai compte peut porter ce numéro. J'ai gardé le modèle de la doc, `ID+USERNAME`, et la leçon dit que `ID` remplace le numéro de Koffi et d'Aïcha.
- `git config --unset` (forme ancienne, marquée « deprecated » dans la doc 2.53) : remplacée par `git config unset --local`.

### Doutes
- Le message exact que GitHub affiche quand « Block command line pushes that expose my email » bloque un push : aucune page lue ne le donne. La leçon dit seulement que GitHub bloque l'envoi (règle 20 : pas de ligne `remote:` inventée).

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026 vers 13 h 15 (heure de Lomé), dans le dossier temporaire `ch9-compte-github/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`, `\r` retirés), `LANG=C LC_ALL=C TZ=Africa/Lome GIT_CONFIG_NOSYSTEM=1`.
- La leçon porte sur `git config --global`. Pour le relever sans toucher au vrai `~/.gitconfig` (règle 19), chaque script fixe `HOME` sur un dossier du relevé (`home-koffi`, `home-aicha`, `home-koffi-err`) : `--global` y écrit un `.gitconfig` jetable, qui contient aussi `color.ui = never` et `core.pager = cat`. Identités : Koffi Mensah <koffi@example.com> et Aïcha Diallo <aicha@example.com> (règle 4) ; leurs adresses noreply suivent le modèle `ID+koffi-kara-exemple@users.noreply.github.com` (comptes fictifs, règle 22). Aucun nom réel, aucun nom de machine dans les sorties.
- Un seul lancement final de `tout.sh` (ex1, ex2, mini2, err2) : tous les hash de la leçon en viennent (`a492e6d` → `bde0cb0`, `e9eee65`, `fcd66ed`). Transcription complète, chemins remplacés par `/home/awa`, dans `audits/releves/releve-complet.txt` ; scripts dans `audits/releves/scripts/` (dossier temporaire remplacé par `<dossier-temporaire>`). Les lignes `Initialized empty Git repository…` et les sorties des commits de préparation ne sont pas montrées.
- Exemple 2 et mini-exercice 2 : les blocs montrent une partie du relevé (diagnostic, puis correction), dans l'ordre réel. La ligne `file:/home/awa/.gitconfig` vient du `HOME` du relevé, remplacé par `/home/awa` ; la leçon dit qu'Awa verra son dossier personnel.
- Erreur 2 : la ligne ` Date: Sat Dec 26 12:15:31 2026 +0000` est celle du relevé (Lomé, UTC+0) ; la leçon dit qu'Awa verra son nom et sa date.
- Schéma `assets/compte-github-schema.svg` : six boîtes numérotées, mêmes titres que les sections « Étape 1 » à « Étape 6 ». Les étapes 1 et 6 ont un cadre en pointillés **et** la mention « visible de tous » (le sens ne repose pas sur la couleur). Texte à 28 px dans un `viewBox` de 720 de large (14 px à 360 px), rendu vérifié avec `rsvg-convert -w 360`. 3,3 Ko.
- Longueur : la première version faisait 2 721 mots (bloquant). J'ai coupé sans style télégraphique : analogie en deux paragraphes, mandat de la 2FA en un paragraphe, contrôle de 28 jours retiré, profil privé et README de profil retirés, exemples et mini-exercices resserrés. Mesure finale (fonctions de `contenu.py`) : 1 996 mots, juste sous le plafond. Le périmètre de 9.1 est large (compte, 2FA, codes, adresse privée, Git, profil) : toute correction qui ajoute du texte devra en retirer ailleurs. Si la place manque, couper la leçon en deux (« compte et 2FA », « adresse noreply dans Git ») est une décision du mainteneur.
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` pour savoir comment il compte les mots (prose de la notion, sans code, sans balises, sans texte alternatif) et refaire ce calcul par section ; et `outils/production/tableau_faits.py`, qui liste le gras comme termes du glossaire : d'où les libellés d'interface entre « » plutôt qu'en gras.
- `contenu.py` signalait « carte bancaire exigée ? » sur la phrase « Tu n'as besoin d'aucune carte bancaire ». La phrase ne demandait pas de carte, au contraire ; je l'ai réécrite (« Tu n'as rien à payer ni aucun moyen de paiement à enregistrer ») parce qu'elle dit la même règle sans ambiguïté. La règle de fond (AGENTS.md § 6) est respectée.
- Alertes `fait-sans-renvoi` restantes (4) : la date de l'interface (règle 21, pas de source), la phrase « Depuis mars 2023… » (son renvoi est à la fin du paragraphe, sur la phrase suivante, même source), et deux dates de mes relevés.

### Écarté
- Nommer une application TOTP pour téléphone : aucune page lue ne donne une application gratuite avec sa taille ; GitHub conseille de chercher « TOTP app » avec « free » ou « open source » (f34), ce que dit la leçon.
- Montrer la sortie complète du `git commit` de préparation : sans intérêt pour l'objectif.

### Doutes
- Libellés d'interface (« Settings », « Access », « Password and authentication », « Enable two-factor authentication », « setup key », « Verify the code from the app », « Save your recovery codes », « Download », « I have saved my recovery codes », « Emails », « Keep my email addresses private », « Block command line pushes that expose my email », « Public profile », « More options », « 2FA recovery code », « Verify », « View », « Recovery codes », « Generate new recovery codes », « Print ») : repris de la doc de GitHub du 26 décembre 2026 (1er décembre pour « Emails » et « Keep my email addresses private »), non vus à l'écran (règle 19).
- La phrase « on peut en déduire qu'un commit plus ancien passerait » (case « Block command line pushes… ») est une déduction de f71 (« we'll check the most recent commit »), écrite comme telle.
- La 2FA obligatoire : la doc dit « As of March 2023, GitHub required all users who contribute code… » puis précise que seuls les groupes avertis y étaient obligés (f24, f25). La leçon dit « certains contributeurs, choisis d'après leurs actions » pour garder cette condition.
- Version de Git d'Awa (Git 2.53 d'après la règle commune 6) : `git config unset` existe dans la page 2.53.0 (f77) ; la ligne ` Author:` après `--amend` n'a été relevée qu'avec Git 2.54.

### Table des affirmations

Mise à jour après la relecture 1 (26 décembre 2026) : elle décrit la leçon actuelle.

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le compte sert à faire un fork ou à envoyer tes commits » | f10 |
| « C'est ton identité sur GitHub, avec un nom d'utilisateur et un profil » | f4 |
| « ne donne jamais ton mot de passe, même à un collaborateur » | f19 |
| « Il faut avoir au moins 13 ans, davantage si la loi de ton pays l'exige. Un seul compte gratuit par personne » | f15, f104 |
| « GitHub n'a pas d'agence : sans tes moyens de secours, son support ne peut pas te rendre ton compte » | f52 |
| « Les boutons sont cités en anglais… (interface décrite… décembre 2026) » | règle commune 21 |
| « Chaque mot du schéma est expliqué à son étape » | constat sur la leçon (mineur 8 de la relecture) |
| « Ouvre `https://github.com/signup`… GitHub te demande de vérifier ton adresse e-mail » | f2, f3 |
| « sans adresse vérifiée, tu ne peux créer ni dépôt, ni fork, ni pull request » | f7 |
| « elle sert à réinitialiser ton mot de passe » | f28 |
| « Le premier qui prend un nom le garde. S'il est pris, ajoute un chiffre ou un tiret » | f11, f12 |
| « Pars de ton prénom et de ton nom, sans surnom ni date de naissance » | conseil de la formation (pas de source) |
| « Ici, Koffi a pris `koffi-kara-exemple`… des comptes fictifs » | règle commune 22 |
| « GitHub conseille au moins 15 caractères, réservés à GitHub. Un gestionnaire… » | f18 |
| « GitHub Free, donne des dépôts publics et privés sans limite (offre relevée le 26 décembre 2026). Les privés ont moins de fonctions » | f21 ; date exigée par AGENTS.md § 6 |
| « il suffit pour tout le parcours, sans rien payer ni enregistrer de moyen de paiement » | règle de la formation (AGENTS.md § 4.3, § 6) |
| « Il faut alors ton mot de passe et un code de ton téléphone (ou de ton PC) » | f22 ; f29 (KeePassXC, sur ordinateur) |
| « Depuis mars 2023, GitHub l'exige de certains contributeurs, prévenus par e-mail. Sans elle, ils ne peuvent plus entrer sur GitHub » | f23, f24, f25, f102, f27 |
| « Règle de la formation : active-la dès aujourd'hui » | règle de la formation (règle commune 24) |
| « elle affiche 6 chiffres, renouvelés toutes les 30 secondes » | f38, f43 |
| « Toute application TOTP convient. La doc de GitHub mentionne FreeOTP, une application libre publiée par Red Hat. Si FreeOTP parle de paramètres faibles, GitHub conseille d'ignorer ce message » | f34 ; f113, f114 ; f115 |
| « Regarde sa taille dans la boutique avant de l'installer. Si possible, prends une connexion… » | règle de la formation (`commun.md`, règle 13) |
| « GitHub déconseille le SMS : il peut être intercepté, et n'existe pas partout » | f32, f45 |
| « Le 26 décembre 2026, sa liste de pays comptait le Togo, mais pas le Cameroun » | f49 (Togo) ; absence du Cameroun constatée sur la page lue |
| « Sans smartphone, GitHub recommande KeePassXC » | f29 |
| « Son installeur pour Windows (version 2.8.0) pèse 66,2 Mo (relevé le 26 décembre 2026) » | f100 |
| « Il s'installe dans Windows, pas dans Ubuntu » | f100 (fichier `.msi`, installeur Windows) ; déduction |
| « Sa page dit qu'il demande aussi le « MSVC Redistributable », sans en donner la taille » | f101 ; absence de taille constatée sur la page |
| « Dans KeePassXC, crée une base, puis une entrée… clic droit… « TOTP », « Set up TOTP… »… « OK ». Le code s'affiche dans l'aperçu » | f108, f109, f110, f111 |
| « Son guide conseille une base séparée de celle où est ton mot de passe GitHub » | f112 |
| Liste « Voici le chemin » (étapes 2 à 8) | f35, f36, f37, f38, f39, f40, f41, f42 ; « Sur ordinateur… setup key » : f39 |
| « GitHub recommande au moins deux méthodes… Décide-la avant de commencer. Au point 5 de la liste ci-dessous… » | f56 ; ordre demandé par la relecture élève |
| « scanne le QR code avec deux appareils, ou prends une application qui sauvegarde ses codes en ligne » | f97, f98, f99 |
| « GitHub Mobile, installé sur le même téléphone, disparaîtrait avec lui » | déduction (relecture 1, majeur 1) |
| « Si tu perds ton téléphone, un code remplace celui de l'application » | f51 |
| « Tu en as 16, chacun à usage unique » | f54 |
| « Le fichier s'appelle par défaut `github-recovery-codes.txt` » | f57 |
| « S'ils ont fuité, remplace-les… « View »… « Generate new recovery codes » : les anciens ne valent plus rien » | f94, f93 |
| « Si tu utilises un gestionnaire de mots de passe, comme KeePassXC, GitHub conseille d'y garder ces codes. Ne les partage jamais » | f107 ; f53, f55 |
| « Règle de la formation : garde aussi une copie recopiée à la main sur papier… N'ouvre jamais ce fichier sur un PC partagé… jamais dans un dépôt Git » | règle de la formation (règle commune 24, relecture 1, majeur 3) ; leçon `gitignore` du chapitre 6 |
| « supprime le fichier téléchargé, puis vide la Corbeille » | conseil de la formation (ordre sûr, défaut 6) |
| « Chaque commit porte ton adresse e-mail (module 0.0), et GitHub s'en sert pour le relier à ton compte » | f60 ; rappel de 0.0 |
| « Une fois le commit publié dans un dépôt public, tout le monde peut la lire » | déduction (dépôt public, chapitre 9 leçon 1) |
| « L'adresse noreply est une adresse que GitHub te fournit dans tes réglages, pour tes commits » | f63 |
| « Pour un compte créé après le 18 juillet 2017, elle s'écrit `ID+USERNAME@…` » | f64 |
| « Dans « Settings », ouvre « Emails », dans « Access » : copie ton adresse noreply exacte » | f105, f63 |
| « Keep my email addresses private : pour les commits que tu fais sur le site » | f106 |
| « Block command line pushes… : GitHub regarde ton commit le plus récent… refuse le push et t'avertit que ton adresse serait exposée » | f71, f72 (message exact non trouvé dans une page officielle : décrit, pas cité) |
| « on peut en déduire qu'un commit plus ancien passerait. Avant ton premier push, vérifie… Si un push est refusé, règle Git (étape 5), puis refais ce commit… avec `--reset-author` » | déduction de f71, écrite comme telle ; f78, f79 |
| « La case « Keep my email addresses private » ne règle que le site. Au terminal, c'est le réglage de Git qui compte » | f62 |
| « `--global` écrit dans `~/.gitconfig`, pour tous tes dépôts » | f74 |
| « Seuls tes futurs commits prendront cette adresse : les anciens gardent la leur » | f61 |
| Exemple 1, « `%an` donne le nom de l'auteur, et `%ae` son adresse » | f81 |
| Exemple 1, « `--amend` ajouterait au commit le contenu de la staging area » | leçon `messages-commit` (chapitre 7, Pro Git) |
| Exemple 1, « `--reset-author` fait de toi l'auteur du commit refait, et `--no-edit` garde le message. Sans `--reset-author`, `--amend` garderait l'ancienne adresse » | f79, f80, f78 ; relevé de `err2.sh` (ligne ` Author:`) |
| Exemple 1, « Ne refais jamais ainsi un commit déjà envoyé : il garde son adresse. C'est pourquoi le module 0.0… » | leçon `messages-commit` (chapitre 7) ; f61 ; 0.0, `03-installer-tes-outils.mdx` (« une adresse que tu acceptes de voir publique ») |
| Exemple 2, « Un réglage `--local`… l'emporte sur `--global` : `git config --list --show-origin` le montre (chapitre 6) » | leçon `config-git` (rappel, règle commune 25) ; f75 |
| Exemple 2, « Aïcha le retire avec la sous-commande `unset` » | f76, f77 ; relevé |
| « Ton profil est ta vitrine… Tous les utilisateurs de GitHub le voient » | f83, f84 |
| « Les réglages sont sur la page « Public profile »… Seul le nom est obligatoire… La bio fait 160 caractères au plus » | f89, f90, f91, f92 |
| « Règle de la formation : ni téléphone, ni adresse, ni date de naissance » | règle de la formation (données personnelles, AGENTS.md § 6) ; f84 |
| Erreur 1, « le secret lu dans le QR code n'était que sur l'ancien téléphone, sans second appareil ni sauvegarde » | f39 ; f97, f98 ; déduction du cas |
| Erreur 1, « sous « More options »… « 2FA recovery code »… « Verify » » | f58 |
| Erreur 1, « il reconfigure la 2FA… sans la désactiver : ses autres codes restent valables » | f95 |
| Mini-exercice 1, « le Cameroun n'est pas dans la liste des pays du SMS » | page gh-pays-sms lue le 26 décembre 2026 (absence constatée, déjà dite à l'étape 2) |
| Mini-exercice 1, « Junior en génère de nouveaux (étape 3) : les anciens ne valent plus rien » | f93 |
| Mini-exercice 1, « la case ne règle que le site » | f62, f106 |
| Mini-exercice 2, « `-1` garde le dernier commit » | leçon `historique` (`-n`) ; relevé |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/releve-complet.txt` |

## Corrections (relecture 1) — 2026-12-26

Rapport : `audits/relecture-1-expert.md` (0 bloquant, 5 majeurs, 18 mineurs). Version d'avant gardée dans `brouillons/v1.mdx`. Décisions de l'intégrateur suivies pour les majeurs 2 à 5.

### Majeurs (tous appliqués)
- **Second moyen de secours (l. 69)** : la phrase sur GitHub Mobile devient : la seconde méthode doit survivre à la perte du téléphone ; scanner le QR code avec deux appareils, ou prendre une application qui sauvegarde ses codes en ligne ; GitHub Mobile, sur le même téléphone, disparaîtrait avec lui. Faits ajoutés : f97 (« scan the QR code using each device at the same time or save the "setup key" »), f98 (« Many TOTP apps support the secure backup… »), f99 (« We recommend using cloud-based TOTP apps. »). La cause de l'erreur 1 y renvoie (« sans second appareil ni sauvegarde »).
- **KeePassXC (l. 56)** : le `TODO(vérifier)` est remplacé par la taille de l'installeur : 66,2 Mo pour `KeePassXC-2.8.0-x64.msi` (f100, source `keepassxc-versions`, page `1ff55a0d42671329.txt`, publiée le 21 octobre 2026). Ajout de « Il s'installe dans Windows, pas dans Ubuntu. » Le « MSVC Redistributable » est cité sans chiffre (f101, source `keepassxc-telechargement`). **Doute** : aucune page lue ne donne la taille de ce composant de Microsoft, ni ne dit s'il est souvent déjà présent sur un Windows 10 à jour. Je n'ai pas ajouté de `TODO` : la leçon n'affirme aucun chiffre à son sujet, et KeePassXC n'est qu'une voie de secours sans smartphone.
- **Codes de récupération (l. 44 et 77)** : « Tu as vu ce gestionnaire au module 0.0. » est retiré. « ou de les imprimer (« Print ») » est retiré : la source ne conseille que le gestionnaire (f53). Règle de la formation ajoutée : une copie recopiée à la main sur papier, rangée chez toi ; jamais d'ouverture du fichier sur un PC partagé (cybercafé) ; jamais dans un dépôt Git. Le risque d'un seul fichier KeePassXC qui contiendrait tout (déduction de l'expert) est couvert par la copie papier.
- **Offre gratuite datée (l. 46)** : « (offre relevée le 26 décembre 2026) » est dans la phrase, avec son renvoi.
- **Exemple 2 réduit** : trois phrases, un renvoi au chapitre 6 pour le réglage `--local` et `--show-origin` (règle commune 25), et seulement `git config unset --local user.email` puis `git config user.email`, avec la dernière ligne du relevé (inchangée). L'exemple se passe désormais dans « un dépôt plus ancien » d'Aïcha (mineur 12). Les autres lignes du relevé de l'exemple 2 restent dans `audits/releves/releve-complet.txt`.

### Mineurs
Appliqués :
- l. 52 : e-mail de prévenance, puis « il ne peut plus entrer sur GitHub jusqu'à l'activation » (f102). Les durées (45 jours, 7 jours de grâce) ne sont pas citées, faute de place ; « à temps » les couvre.
- l. 26 : « au moins 13 ans, davantage si la loi de ton pays l'exige » (f104).
- l. 50 : « un code de ton téléphone (ou de ton PC) ».
- l. 54 : « Regarde sa taille dans la boutique avant de l'installer. »
- l. 64 : « Sur ordinateur, ou si le scan échoue, clique sur « setup key » et tape la clé affichée » (f39).
- l. 77 : « puis vide la Corbeille ».
- l. 81 : « publié dans un dépôt public ».
- l. 85 et 34 : la définition de l'adresse noreply est remontée avant la liste des deux cases ; après le schéma, « Chaque mot du schéma est expliqué à son étape. »
- l. 88 : geste ajouté : « Avant ton premier push, vérifie donc l'adresse de tous tes commits avec `git log --format="%ae"`. »
- l. 97-101 : la consigne de remplacer `ID+ton-pseudo@…` est placée avant le bloc (règle commune 22).
- l. 144 : « il garde son adresse. C'est pourquoi le module 0.0 t'a fait choisir une adresse que tu acceptes publique » (vérifié : `00-preparer-son-pc/cours/03-installer-tes-outils.mdx`, ligne 792).
- l. 222 : cas 3 du mini-exercice 1 : « Son `user.email` est encore son adresse personnelle. »
- Notes `gh-adresse-commit` et `gh-creer-compte` : la source `gh-adresse-commit` (lue le 1er décembre, URL redirigée) est retirée avec ses faits f66 à f70. Les libellés qu'elle appuyait viennent maintenant de `gh-bloquer-push`, lue le 26 décembre (f105 « In the "Access" section of the sidebar, click Emails. », f106 « select Keep my email addresses private »). `gh-creer-compte` est relue à son URL finale (`…/how-tos/account-management/creating-an-account-on-github`), citée en note.
- Singulier ou pluriel : `gh-adresses` et `gh-adresses-reference` écrivent « Keep my email address private », les pages de procédure « Keep my email addresses private ». La leçon suit les procédures ; la phrase « Si l'un d'eux a bougé, cherche le même mot » couvre l'écart.
- Schéma : titres alignés sur les sections (« Créer ton compte », « Ranger tes codes de récupération », « Rendre ton adresse privée », « Dire à Git ton adresse noreply », « Soigner ton profil public »). Les noms des deux cases ne tiennent pas en entier dans 600 px à 28 px : le schéma garde « Keep private, Block pushes », et le texte alternatif (leçon et `desc` du SVG) dit qu'il abrège. Rendu vérifié à 360 et 720 px de large avec `rsvg-convert`.

Non appliqués, faute de place (2 000 mots au plus) ; tous deux marqués facultatifs par l'expert :
- Erreur 1, branche « l'ancien téléphone marche encore » : de plus, la page « Changing your two-factor authentication method » n'a pas été lue ; je n'ai pas voulu décrire la reconfiguration sans elle.
- Contrôle des 28 jours : f103 est dans `sources.yaml` mais pas dans la leçon.

Refusé : aucun.

### Longueur
Le recomptage à la méthode exacte de `contenu.py` (titres compris) donnait 2 065 mots après les corrections. Mon outil de comptage par section ne comptait pas les titres : il annonçait 1 994 quand `contenu.py` en voyait 2 047. Coupes faites sans style télégraphique : phrase « Il te servira à publier… », « Cloner un projet public n'en demande pas », « Une adresse jetable ne peut pas être vérifiée », « Grâce au numéro, tes commits restent liés au compte… » (f65 reste dans `sources.yaml`), « Tu pourras y épingler tes meilleurs dépôts », redite du support dans l'étape 3 et l'erreur 1, « et la présidente pourra lire le README », « À Bafoussam, Awa prendra donc une application » (le constat sur le Cameroun reste), raccourcis dans l'analogie et dans le raisonnement du mini-exercice 2. Résultat : **1 989 mots** (`contenu.py`).

### Contrôles après corrections
- `contenu.py --lecon 0.2 compte-github --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 3 alertes `fait-sans-renvoi` (date de l'interface, règle 21, sans source ; deux dates de mes relevés).
- `tableau_faits.py` : 48 renvois mis face à leurs citations, 3 termes hors glossaire (ceux de « Glossaire proposé »), 0 sortie sans date.

## Corrections (relecture élève) — 2026-12-26

Rapport : `../relecture-eleve-chapitre-9.md`, points 1 à 6, 12 et 13 pour cette leçon (lignes du chapitre assemblé). Version d'avant gardée dans `brouillons/v2.mdx`. Pages lues en plus le 26 décembre 2026 : guide de KeePassXC (`https://keepassxc.org/docs/KeePassXC_UserGuide`), site de FreeOTP (`https://freeotp.github.io/`), article du blog GitHub « Private emails, now more private » (2017, lu pour chercher le message de refus ; non cité).

### Appliqué
- **Gênant 1 (exemple 1)** : le bloc ne contient plus `git config --global user.email "ID+koffi-…"`. Il ne garde que `git config --global user.email` (lecture) et `git log`, présentés comme des commandes qui ne font que lire, à taper une fois l'étape 5 faite. Tapées telles quelles, elles ne changent rien chez Awa. Le second bloc (`git status`, `--amend --reset-author`, `git log`) agit sur son dépôt et son propre réglage : sans danger. La sortie n'a pas été relevée à nouveau : dans `scripts/ex1.sh`, le réglage (`git config --global user.email "ID+…"`) est suivi directement de la lecture puis du `git log`. Les deux lignes montrées sont donc exactement celles du relevé, dans le même ordre et le même état (hash `a492e6d` inchangé). Seule la première ligne du relevé (le `git log` d'avant le réglage) n'est plus montrée.
- **Gênant 2 (application TOTP)** : la doc de GitHub ne recommande aucune application pour téléphone. Elle mentionne FreeOTP, avec un avertissement à ignorer (f113, f114). La leçon nomme FreeOTP, « application libre publiée par Red Hat » (f115, licence Apache 2.0 du code d'après son site). Elle garde le message sur l'avertissement et « Regarde sa taille dans la boutique ». **Doute** : aucune page lue ne donne la taille de FreeOTP, ni ne dit si elle sauvegarde ses codes en ligne. Avec FreeOTP sur un seul téléphone, Awa doit donc scanner le QR code avec un second appareil (paragraphe de la seconde méthode).
- **Gênant 3** : le paragraphe sur la seconde méthode est placé avant la liste, avec « Décide-la avant de commencer » et « Au point 5 de la liste ci-dessous » (plus de « à l'étape 5 »).
- **Gênant 4 (KeePassXC)** : quatre phrases courtes, tirées du guide officiel. Créer une base, puis une entrée (« Entries », « New Entry »). Clic droit, « TOTP », « Set up TOTP… », coller la « setup key », « OK ». Le code s'affiche dans l'aperçu (f108 à f111). S'y ajoute le conseil du guide : une base séparée de celle du mot de passe (f112). Le guide signale aussi que l'heure du PC doit être synchronisée ; ce point n'est pas dans la leçon, faute de place.
- **Gênant 5** : « GitHub conseille de les garder dans un gestionnaire » devient « Si tu utilises un gestionnaire de mots de passe, comme KeePassXC, GitHub conseille d'y garder ces codes » (f107). La ligne 30 du chapitre assemblé (« Tu as un gestionnaire de mots de passe », dans `<Prerequis>`) est dans le cadre du chapitre, pas dans ma leçon : à corriger par l'intégrateur.
- **Gênant 6** : la régénération des codes est dans le corps de l'étape 3 (« View », « Generate new recovery codes », les anciens ne valent plus rien : f94, f93). La solution de la question 2 du mini-exercice 1 y renvoie (« étape 3 »).
- **Mineur 12** : Fanta à Ouagadougou devient Brice à Douala. Le Cameroun est absent de la liste des pays du SMS, et l'étape 2 le dit déjà.
- **Mineur 13** : « GitHub refuse le push et t'avertit que ton adresse serait exposée » (f71 : « we will block the push and warn you about exposing your private email »). **Message exact non cité** : la page officielle ne le donne pas. On le trouve dans des billets de la communauté (code `GH007`), que je n'ai pas lus avec `lire_page.py` ni retenus comme source. La correction est reliée au geste : « Si un push est refusé, règle Git (étape 5), puis refais ce commit comme à l'exemple 1, avec `--reset-author` ».

### Coupes pour tenir sous 2 000 mots (2 067 après les ajouts)
- L'erreur « Après --amend, le commit garde l'ancienne adresse » est retirée. Son idée tient en une phrase à la fin de l'exemple 1 : « Sans `--reset-author`, `--amend` garderait l'ancienne adresse ». Le relevé `err2.sh` reste dans `audits/releves/`.
- Le paragraphe de la 2FA obligatoire est condensé : prévenus par e-mail, sans elle plus d'accès. « choisis d'après leurs actions (publier une version) » et « les critères peuvent changer » sont retirés (f23 à f27 restent dans `sources.yaml`).
- D'autres phrases sont retirées :
  - « Un code par e-mail ne compte pas… » ;
  - « Tu pourras en changer, mais GitHub ne redirigera pas les mentions de l'ancien nom » (la note `gh-changer-nom` est retirée avec elle ; la source reste dans `sources.yaml`) ;
  - « Sans eux ni autre méthode, l'accès est perdu pour de bon » (déjà dit par la limite de l'analogie) ;
  - « sans attendre d'être choisie » ;
  - la première puce de « À retenir » (le compte gratuit et le nom sobre).
- Résultat : **1 999 mots** (`contenu.py`).

### Refusé
Aucun.

### Contrôles
- `contenu.py --lecon 0.2 compte-github --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 4 alertes `fait-sans-renvoi`. Ce sont la date de l'interface (règle 21) et trois phrases de mes relevés.
- `tableau_faits.py` : 0 terme hors glossaire, 0 sortie sans date.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| adresse noreply (l', f.) | A | *noreply email address* | Adresse fournie par GitHub (`ID+USERNAME@users.noreply.github.com`) à mettre dans `git config user.email` pour que tes commits ne montrent pas ta vraie adresse | « no-ri-plaï » | 0.2 |
| codes de récupération (les, m.) | B | *recovery codes* | Codes de secours à usage unique (16 sur GitHub), donnés à l'activation de la double authentification, qui remplacent le second facteur si tu le perds | — | 0.2 |
| TOTP (le) | A | *time-based one-time password*, mot de passe à usage unique basé sur le temps | Code à usage unique calculé par une application à partir de l'heure ; pour GitHub, 6 chiffres renouvelés toutes les 30 secondes | « té-o-té-pé » | 0.2 |
