# Relecture expert 1 — 0.0/installer-git (1er décembre 2026)

Relecteur : sous-agent `relecteur-expert`. Base : `audits/tableau-faits.md`, pages sources
(`pages/5c07ad807f56ca5f`, `b54bb2dc5dfc3c1b`, `a2ab70f9fbeab011`, `521ece93d3cc4c8e`,
`9d2e40d2e8c3526f`), `../releves-1-decembre-2026.md`, et des essais refaits le 1er décembre 2026
dans Ubuntu 26.04.1 LTS sous WSL (git 2.53.0), avec un `HOME` temporaire et
`GIT_CONFIG_NOSYSTEM=1` (la configuration réelle n'a pas été touchée).

Bilan : 2 bloquants, 8 majeurs, 8 mineurs.

## Bloquants

- [bloquant] lecon.mdx:49 — « Git n'a rien signalé. » est faux dans l'usage normal. — Essai
  refait : avec `user.name` configuré et sans `user.email`, `git commit -m test` réussit mais
  affiche « Committer: Awa Diop <awa@…localdomain> / Your name and email address were
  configured automatically based on your username and hostname. Please check that they are
  accurate. … git commit --amend --reset-author ». Le message ne disparaît qu'avec
  `git commit -q` : le relevé a sans doute été fait avec `-q`, ou la fin de la sortie n'a pas
  été capturée. Autre cas, le plus probable pour Awa (rien configuré, champ « nom complet » du
  compte vide, comme le crée `wsl-setup`) : Git **refuse** le commit, avec « Author identity
  unknown / *** Please tell me who you are. … fatal: empty ident name (for
  <awa@…localdomain>) not allowed » (code 128). — Correction : réécrire le paragraphe. Si rien
  n'est configuré, Git refuse le commit et donne les deux commandes. Si seul le nom l'est, Git
  invente une adresse (nom d'utilisateur + nom du PC + `.localdomain`). Il fait le commit et
  affiche un avertissement en anglais, facile à manquer. Refaire et dater le relevé, et corriger
  la ligne « Git » de `releves-1-decembre-2026.md` (« sans avertissement » est faux).
- [bloquant] lecon.mdx:139-143 (mini-exercice 2) — La solution repose sur la même erreur :
  « Git n'a rien signalé ». — Même preuve. — Correction : changer la réponse attendue. « Non. Sans
  nom ni adresse, Git refuse le commit. Avec un nom seul, il invente une adresse et prévient en
  anglais, en une ligne qui passe vite. Le plus sûr : configurer les deux avant le premier
  commit. »

## Majeurs

- [majeur] lecon.mdx:100-118 — Il n'y a que 2 `<Erreur>`. `contenu.py` alerte : 3 au moins
  attendues. L'erreur la plus probable chez Awa manque : « Author identity unknown / Please
  tell me who you are ». Le plan la prévoyait (`plan.yaml`, erreurs[0]). Le journal l'a retirée
  sur la foi du relevé erroné. — Preuve : essai du cas « rien configuré » ci-dessus. —
  Correction : ajouter cette `<Erreur>`, avec la sortie relevée et datée. Cause : nom et adresse
  non configurés. Correction : les deux commandes `git config --global`, puis refaire le commit.
- [majeur] lecon.mdx:106 (correction de l'erreur « prénom seul ») — Cette correction échoue si
  un nom était déjà configuré. Le `Traoré` sans guillemets est alors lu comme un motif de valeur,
  et Git ajoute une deuxième ligne `user.name`. — Essai : après `user.name "Awa Diop"` puis
  `user.name Moussa Traoré`, `--list` montre `user.name=Awa Diop` et `user.name=Moussa`. Puis
  `git config --global user.name "Moussa Traoré"` répond « warning: user.name has multiple
  values / error: cannot overwrite multiple values with a single value » (code 5). Avec
  `git config --global --replace-all user.name "Moussa Traoré"`, il ne reste qu'une ligne,
  correcte. — Correction : dans la correction, dire de vérifier avec `--list`. S'il y a deux
  lignes `user.name`, utiliser `--replace-all`.
- [majeur] lecon.mdx:64 et 72 — Cette phrase est vraie pour un nom de deux mots seulement :
  « Sans guillemets, Git ne garde que le premier mot » et « Aucun message d'erreur ne
  prévient ». Avec trois mots (`git config --global user.name Jean Baptiste Kouassi`), Git
  répond « error: no action specified » (code 129) et n'enregistre rien. Le mécanisme réel
  manque aussi : le deuxième mot devient un argument de plus pour Git. — Correction : écrire
  « avec deux mots, Git garde le premier sans rien dire ; avec trois, il refuse ». Expliquer en
  une phrase que chaque mot devient un argument séparé.
- [majeur] lecon.mdx:45, 47, 143, 151 et le schéma (« pour toujours ») — Formulation plus forte
  que le nécessaire, et contredite par Git lui-même. Le message de Git propose
  `git commit --amend --reset-author` pour corriger l'auteur d'un commit. Avant l'envoi sur
  GitHub, un commit se corrige. Pro Git dit « indélébile » (f7), dans le sens où l'information
  est inscrite dans le commit. — Correction : garder l'idée (« le nom et l'adresse sont inscrits
  dans le commit ; une fois tes commits publiés, ils restent visibles, et changer ta
  configuration ne les modifie pas » : f7 et f11). Retirer « pour toujours » des phrases
  absolues, ou le limiter aux commits déjà envoyés.
- [majeur] lecon.mdx:39-41 — Il y a une contradiction et une déduction présentée comme un fait.
  « Installer les deux poserait un vrai problème » contredit « Si Git for Windows est déjà
  installé […] garde-le : il ne gêne pas ». « Il ne gêne pas » n'est pas sourcé. Le scénario
  (« Tes commits porteraient alors un nom ou une adresse que tu n'as pas choisis ») est une
  déduction : le journal le reconnaît, la leçon l'écrit comme un fait. Il est aussi douteux : un
  Git non configuré refuse souvent le commit (voir le bloquant). — Correction : le problème vient
  de l'usage des deux, pas de leur installation. Écrire : « Si tu utilisais les deux, chacun
  aurait ses propres réglages : il faudrait te présenter deux fois. » Puis : « Si Git for Windows
  est déjà installé, tu peux le garder, mais tape toujours tes commandes Git dans Ubuntu. »
  Retirer « il ne gêne pas ».
- [majeur] lecon.mdx:12-25 — Le coût en données n'est pas annoncé (AGENTS § 4.6 ; défaut 6 de
  redaction.md). (a) `sudo apt update` télécharge des index. Le relevé donne 35,7 Mo au premier
  passage, moins ensuite, mais jamais zéro. Pourtant « Ta commande n'a rien coûté » (l. 25)
  couvre les deux commandes. (b) Si Git manque, la taille du paquet n'est pas donnée. Le plan la
  marquait « taille relevée », mais aucun relevé n'existe puisque Git était déjà là. —
  Correction : écrire que `sudo apt update` est inutile si tu l'as lancé le jour même (leçon
  « mettre à jour le système »). Sinon, annoncer son coût. Pour l'installation, relever la taille
  (`apt-get install --download-only`, ou `apt-cache show git` avec ses dépendances) dans une
  Ubuntu sans Git, ou écrire `TODO(vérifier)`. Remplacer « n'a rien coûté » par « n'a rien
  installé ».
- [majeur] lecon.mdx:35 — Un `TODO(vérifier)` sur la taille des Command Line Tools reste dans le
  texte de l'apprenante. `contenu.py` alerte : à lever avant « relu ». Recherche web du
  1er décembre 2026 : pas de chiffre officiel d'Apple. Les estimations non officielles vont de
  « moins de 1 Go » à « 1 à 2 Go », selon la version de macOS. — Correction : faire un relevé sur
  un Mac (`softwareupdate --list` affiche la taille), ou écrire, sans chiffre inventé, « plusieurs
  centaines de Mo, souvent plus ; la taille dépend de ta version de macOS ». Cette phrase n'a pas
  de source et doit donc rester marquée `TODO(vérifier)` tant qu'elle n'est pas prouvée.
  Signaler au mainteneur que la leçon ne peut pas passer « relu » en l'état.
- [majeur] lecon.mdx:80 — « `~/.gitconfig` (relevé) » : ce relevé n'apparaît pas dans
  `releves-1-decembre-2026.md`. — La source existe pourtant : Pro Git, page
  `521ece93d3cc4c8e`, l. 448-449 : « Fichier ~/.gitconfig : Spécifique à votre utilisateur. Vous
  pouvez forcer Git à lire et écrire ce fichier en passant l'option --global ». — Correction :
  mettre le renvoi `[^progit-premiere-utilisation]` (et ajouter ce fait à `sources.yaml`) au lieu
  de « (relevé) », ou ajouter le relevé au fichier.

## Mineurs

- [mineur] lecon.mdx:110-116 — Le titre « git: command not found » n'est pas le message d'Ubuntu.
  Avec `command-not-found` (installé par défaut), Ubuntu répond « Command 'git' not found, but can
  be installed with: sudo apt install git ». C'est le même format que le relevé `python`, et
  l'essai avec une commande absente le confirme. PowerShell répond « The term 'git' is not
  recognized… ». — Correction : citer les deux messages réels, chacun daté.
- [mineur] lecon.mdx:25 — « attend ton `y` » : apt affiche « Continue? [Y/n] » (relevé `apt
  upgrade`). `Y` est la réponse par défaut, donc Entrée suffit. — Correction : « attend ta
  réponse : tape `y` ou Entrée ».
- [mineur] lecon.mdx:86 — Une précision utile manque, et elle est dans la source déjà lue. Page
  `9d2e40d2e8c3526f` : l. 202 « Keep my email addresses private », l. 130 « Block push with
  personal email ». — Correction : une phrase, au moment de créer le compte GitHub (renvoi
  possible au module 0.2) : cocher ces deux options.
- [mineur] lecon.mdx:39 — « l'application officielle » : la source le dit (page
  `a2ab70f9fbeab011`, l. 482 « L'application officielle est disponible au téléchargement sur le
  site web de Git »), mais le renvoi pointe sur f13, qui ne contient pas ce mot. — Correction :
  ajouter ce fait à `sources.yaml`. « avec son propre terminal » n'est pas sourcé : retirer ces
  mots ou les sourcer.
- [mineur] lecon.mdx:16 et 49 — `contenu.py` signale 2 phrases de plus de 20 mots : « Dans
  Ubuntu 26.04.1 sous WSL… » et « Il a inventé une adresse… ». — Correction : couper chacune en
  deux.
- [mineur] assets/installer-git-schema.svg — Les traits entre les boîtes n'ont pas de pointe de
  flèche, donc le sens de lecture n'est pas marqué. La boîte 3 dit « pour toujours » (voir le
  majeur ci-dessus). — Correction : ajouter un `marker-end`, puis aligner le texte de la boîte 3
  sur la nouvelle formulation.
- [mineur] audits/tableau-faits.md — Le tableau est périmé. Il cite « **Sur Mac** » en gras et
  « Tu peux aussi lancer . » (proximité 0 %), alors que le gras a disparu de la leçon. La phrase
  sur `xcode-select --install` est bien sourcée (page `b54bb2dc5dfc3c1b`, l. 68-70 « You can
  install this via: $ xcode-select --install »), mais pas par la citation de f3. — Correction :
  ajouter cette citation à f3 et relancer `tableau_faits.py`.
- [mineur] lecon.mdx:9 — « sous Linux » : la commande donnée ne vaut que pour Debian ou Ubuntu.
  — Correction : préciser « Sous un autre Linux, utilise le gestionnaire de paquets de ta
  distribution », ce qui est déjà sourcé par f2.

## Conformité et licences

- `contenu.py` signale 17 bloquants de front matter et de sections (`<Objectifs>`, `<Vocabulaire>`…).
  C'est attendu pour une leçon isolée, qui sera assemblée dans le cadre du chapitre. À revérifier
  après assemblage.
- 1 600 mots environ hors code : dans la fourchette.
- Glossaire : `commit`, `Git`, `apt`, `shell`, `WSL`, `paquet` sont présents. Les deux termes
  « absents » listés par le tableau ne sont plus en gras dans la leçon.
- Pro Git est sous licence CC BY-NC-SA 3.0, incompatible avec CC BY-SA 4.0 pour une reprise de
  texte. La leçon ne reprend que des faits reformulés : conforme.
- Sécurité et vie privée : la règle « adresse que tu acceptes de voir publique » et l'exemple de
  Kofi sont justes et sourcés (f9, f11). Le relevé masque bien le nom du PC.

## Faits non vérifiés

- La taille de téléchargement des Xcode Command Line Tools (aucune source officielle trouvée
  le 1er décembre 2026).
- La taille du paquet `git` et de ses dépendances dans une Ubuntu 26.04.1 sans Git.
- Le comportement de Git for Windows non configuré lors d'un commit (refus ou adresse
  inventée), sur lequel repose la ligne 41.
- « macOS te propose de l'installer » sur les versions récentes de macOS : la source (Pro Git)
  parle de « Mavericks (10.9) ou postérieur » et n'a pas pu être testée sur un Mac.
