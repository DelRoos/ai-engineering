# Relecture expert 1 — 0.0/a-quoi-sert (30 novembre 2026)

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Base : `audits/tableau-faits.md`, `sources.yaml`, pages `pages/1354915ed60fad4b.txt` (WSL), `981d759bbed0add4.txt` (terminal VS Code), `b54adbe3821709be.txt` (Ubuntu), page « Rudiments de Git », fiche 0.0, `docs/glossaire.md`.

Bilan : 0 bloquant, 6 majeurs, 11 mineurs. Les 28 phrases sourcées du tableau des faits disent la même chose que leur citation, sauf les écarts listés ci-dessous. Aucun interdit du § 6 enfreint (pas d'assistant IA recommandé, pas de dépense).

## Bloquants

Aucun.

## Majeurs

- [majeur] lecon.mdx:54 — « Chaque fois que tu enregistres l'état de ton projet, Git en prend une photo complète, un instantané. » — Le verbe « enregistrer » sert aussi, aux lignes 82 et 106, à « enregistrer le fichier » dans VS Code. Awa comprendra que chaque Ctrl+S crée une version Git. La source dit « À chaque fois que vous **validez** ou enregistrez l'état du projet **dans Git** » (Pro Git, Rudiments, l. 452) : c'est une action explicite. Même risque dans l'exemple 2 (l. 90 « elle enregistre une version »). — Correction : dire que Git n'enregistre une version que quand tu le lui demandes, par une commande (le *commit*, vu au module 0.2), et qu'enregistrer le fichier dans VS Code ne crée pas de version.

- [majeur] lecon.mdx:28 — « On peut aussi lui ajouter des extensions, des modules qui lui apprennent de nouvelles choses. » — Homonyme non signalé. La leçon précédente (`fichiers-dossiers`, 29 occurrences) et la ligne 26 de celle-ci emploient « extension » au sens de fin du nom de fichier (`.py`), seul sens au glossaire (`docs/glossaire.md`, l. 30). Deux sens à deux lignes d'écart. — Correction : ajouter « Attention : rien à voir avec l'extension d'un fichier, comme `.py`. » et prévoir une ligne de glossaire « extension (VS Code) » (la fiche la place dans `installer-vscode`), ou dire « modules complémentaires » ici et garder le mot pour le chapitre 3.

- [majeur] lecon.mdx:36 — « On l'appelle aussi ligne de commande, console, *shell* ou *prompt*. » — Fidèle à la source Ubuntu (« Often referred to as the shell, terminal, console, prompt »), mais trompeur pour la suite. (1) *prompt* est au glossaire avec un autre sens, central dans la formation : « Texte qu'on envoie à un LLM » (l. 134, catégorie A, module 3.2). (2) Le *shell* n'est pas le terminal : PowerShell, que la leçon appelle « le terminal » (l. 64), est un *shell*. (3) *shell* n'est pas au glossaire. — Correction : garder « ligne de commande » et « console » ; retirer *prompt* ou le présenter comme « l'invite, le petit texte qui attend ta commande » en signalant l'autre sens au module 3.2 ; définir le *shell* comme « le programme qui lit tes commandes (PowerShell, Bash) » et l'ajouter au glossaire (catégorie A).

- [majeur] lecon.mdx:36 — « Pour suivre des instructions trouvées en ligne, il suffit de coller leurs commandes : le terminal devient alors souvent indispensable. » — Deux écarts. (1) Plus fort que la source : « may be essential » devient « souvent indispensable ». (2) « il suffit de coller » invite à coller des commandes trouvées en ligne, alors que la mise en garde est renvoyée au chapitre 5, et que la leçon `terminal-bases` (chapitre 2) et tout le chapitre 3 font coller des commandes. Risque de sécurité pour une débutante. — Correction : « une commande se recopie : pour suivre des instructions en ligne, le terminal peut devenir indispensable » ; ajouter dès maintenant une règle courte : « Ne colle que des commandes de la formation ou d'un site officiel ; le chapitre 5 te dira pourquoi. »

- [majeur] assets/a-quoi-sert-schema.svg et lecon.mdx:20 (texte alternatif) — « Un cadre en pointillés entoure les quatre étapes : sous Windows, elles se passent dans Ubuntu, grâce à WSL. » — Inexact pour l'étape 1 : VS Code s'installe et s'exécute sous Windows, et se connecte à WSL par son extension WSL (ressource de la fiche « VS Code et WSL » : « Ouvrir un projet Linux depuis VS Code sous Windows »). Contredit aussi la l. 64 : au chapitre 2, le terminal est PowerShell, hors d'Ubuntu. — Correction : faire entourer par le cadre WSL seulement les étapes 2 à 4 (ou écrire « tes fichiers et tes commandes sont dans Ubuntu ; VS Code, sous Windows, s'y connecte »), et préciser dans la légende « à partir du chapitre 3 ». Adapter `<desc>` et le texte alternatif.

- [majeur] lecon.mdx:133 — Mini-exercice 2 : « Modifie-le pour qu'il affiche ta propre ville. » — Infaisable au moment de la leçon : VS Code et Python ne sont installés qu'au chapitre 3 (notions `installer-python`, `installer-vscode`). La solution montre une sortie (« Bonjour depuis Bafoussam ») qu'Awa ne peut pas obtenir. Même décalage, moins grave, dans l'exemple 3 (« Awa ouvre VS Code »), présenté comme une scène vécue. — Correction : « Sur papier ou dans le Bloc-notes, sans l'exécuter : réécris la ligne… Tu le lanceras vraiment au chapitre 3. » et écrire l'exemple 3 au futur ou au conditionnel (« Au chapitre 3, si tu écris… »).

## Mineurs

- [mineur] lecon.mdx:60 — « Pas besoin de machine virtuelle à part » — Fidèle à « sans avoir besoin d'une machine virtuelle distincte », mais la même page dit que WSL 2, le type par défaut, « utilise la technologie de virtualisation pour exécuter un noyau Linux à l'intérieur d'une machine virtuelle utilitaire légère » (`1354915ed60fad4b.txt`, l. 89). Au chapitre 3, Awa devra peut-être activer la virtualisation, et la fiche conseille 8 Go sous Windows. Le terme « machine virtuelle » n'est pas défini. — Correction : « WSL utilise en coulisse une petite machine virtuelle, gérée par Windows : tu n'as pas à en installer une toi-même. »

- [mineur] lecon.mdx:118 — Mini-exercice 1, item 5 : « Jean-Baptiste veut taper les mêmes commandes Linux… » — « taper » fait penser au terminal (item 2). Deux réponses défendables. — Correction : « Jean-Baptiste, sous Windows, veut avoir Linux sur son PC pour travailler comme ses camarades. »

- [mineur] lecon.mdx:44 — « il n'y a pas d'étape de compilation avant de lancer le programme » — « compilation » n'est pas défini pour une débutante ; et CPython compile en *bytecode* de façon automatique. — Correction : « tu n'as pas d'étape de traduction (compilation) à faire toi-même avant de lancer ton programme ».

- [mineur] lecon.mdx:44 — « Python marche sous Windows, macOS et Unix. » — « Unix » n'est pas défini ni relié à Linux. — Correction : « Unix (la famille dont fait partie Linux) ».

- [mineur] lecon.mdx:54 — « Git en prend une photo complète » — La source ajoute aussitôt : « si les fichiers n'ont pas changé, Git ne stocke pas le fichier à nouveau, juste une référence » (Rudiments, l. 453). « Complète » peut faire craindre un dépôt qui grossit vite. — Correction : ajouter « Les fichiers qui n'ont pas changé ne sont pas recopiés. »

- [mineur] lecon.mdx:54 — « Il est libre et open source. » — « libre » et « open source » ne sont pas définis, et « open source » n'est pas au glossaire. — Correction : « son code est public et chacun peut l'utiliser gratuitement », ou définir et ajouter au glossaire.

- [mineur] lecon.mdx:62 — « tu installes une distribution Linux, comme Ubuntu » — Le terme est au glossaire (« Variante de Linux »), mais la leçon ne le définit pas. — Correction : « une distribution Linux, c'est-à-dire une variante de Linux, comme Ubuntu ».

- [mineur] lecon.mdx:64 — « PowerShell, le terminal déjà fourni avec Windows » — Vrai (Windows PowerShell 5.1 est livré avec Windows 10), mais sans renvoi ; et PowerShell est un *shell*, pas une fenêtre de terminal (voir le majeur l. 36). — Correction : renvoi Microsoft Learn, ou « PowerShell, déjà présent dans Windows ; la leçon suivante te montre comment l'ouvrir ».

- [mineur] lecon.mdx:36 et 30 — « c'est une raison pour laquelle on l'utilise encore autant » ; « il marche très bien sans elles » — légèrement plus forts que « still widely used » et « You can also use VS Code without AI features ». « Un PC modeste le fait tourner sans peine » est une déduction sans renvoi. — Correction : « encore beaucoup » ; « il marche sans elles » ; présenter la déduction comme telle (« donc »).

- [mineur] lecon.mdx:90 — « Mardi, elle retrouve la bonne version dans l'historique » — Ambigu : on comprend qu'elle cherche mardi, alors qu'elle cherche la version qui marchait mardi. — Correction : « Elle retrouve dans l'historique la version de mardi et compare les changements. »

- [mineur] lecon.mdx:166 (note `ubuntu-ligne-commande`) — La page indique « This tutorial has been updated and replaced by The Linux command line for beginners in the Ubuntu product documentation » (`b54adbe3821709be.txt`, l. 68), comme le note le journal. — Correction : lire et citer la version de la documentation Ubuntu.

Hors leçon : `docs/glossaire.md` l. 71 place « interpréteur » au module 0.1, alors que le terme est défini ici (module 0.0) ; mettre 0.0. « Ton PC de développeuse » (l. 11) présume le genre du lecteur ; acceptable avec la persona Awa, à varier dans le chapitre.

## Faits non vérifiés

- Tailles de téléchargement promises pour le chapitre 3 (TODO de la fiche, hors de cette leçon).
- Le réglage exact qui masque les fonctions d'IA de VS Code : citation f31 lue, réglage renvoyé à `installer-vscode`.
- Gratuité d'Ubuntu, implicite dans « tous ces outils sont gratuits » (l. 66) : déduction sans page lue.
- Pas de recherche web : la leçon ne cite ni prix ni version.
- `contenu.py` lancé sur `lecon.mdx` seul signale des sections de chapitre absentes (fragment de chapitre) : non retenu, ces sections relèvent de l'assemblage.
