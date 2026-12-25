# Relecture expert 1 — 0.0/terminal (étape 8, 30 novembre 2026)

Fichier relu : `lecon.mdx` (avec `assets/terminal-schema.svg`, `sources.yaml`, `plan.yaml`, `journal.md`, `audits/tableau-faits.md`).

Contrôles relancés : `python outils/contenu.py lecon.mdx --lecon 00-fondations/00-preparer-son-pc terminal` → 0 bloquant, 0 alerte.
Exécutions faites sur Windows 10 (build 19045), Windows PowerShell 5.1.19041.6456, en anglais, le 30 novembre 2026 :
- `C:\Windows\System32\WHOAMI.EXE` (en majuscules) marche ; sortie au format `nompc\utilisateur`, tout en minuscules.
- `Get-Command GET-childitem` renvoie `Get-ChildItem` : PowerShell trouve les commandes sans tenir compte de la casse.
- `whoamy` affiche 7 lignes (message sur deux lignes, `At line:1 char:…`, la ligne fautive, le soulignement `~~~~~~`, `CategoryInfo`, `FullyQualifiedErrorId`).
Pas d'Ubuntu ni de Mac disponibles pour exécuter : voir la fin.

## Bloquant

- [bloquant] lecon.mdx:56 et :149 — « Les majuscules comptent. » et, dans « À retenir », « Tape les commandes en minuscules, comme dans le cours : les majuscules comptent. » — **Faux dans l'environnement de pratique du chapitre.** Dans Windows PowerShell, les noms de commandes ne tiennent pas compte de la casse : `WHOAMI` marche, `GET-childitem` est résolu en `Get-ChildItem` (exécuté le 30 novembre 2026, PowerShell 5.1). La source (f16) ne parle que de Linux (`PWD` / `pwd`), et le plan lui-même écrit « La casse compte sous Linux ». Awa, qui pratique dans PowerShell, peut taper `WHOAMI`, voir que ça marche et ne plus croire la leçon. La leçon précédente (`a-quoi-sert`, l. 64) promet en outre que « les leçons suivantes te diront ce qui change entre PowerShell et Ubuntu » : c'est justement une différence. — Correction : « Sous Linux, les majuscules comptent : … [f16]. PowerShell, lui, accepte `WHOAMI` comme `whoami` (relevé du 30 novembre 2026). Prends quand même l'habitude des minuscules : au chapitre 3, dans Ubuntu, la casse comptera. » Même correction dans « À retenir ». (Pour le Mac, la casse des commandes dépend du système de fichiers : sans source, n'en dis rien et écris seulement « sous Linux ».)

## Majeur

- [majeur] lecon.mdx:91 et :136 — « Sous Linux, le message contient « Command not found » » (texte et solution du mini-exercice 2). — Plus fort que la source et faux sur le Linux le plus probable. Red Hat (f21) nomme l'erreur « "Command not found" error », mais le message réel de bash est en minuscules : `nmap: command not found` (même page Red Hat, ligne 493 du `.txt`). Sur Ubuntu avec le paquet `command-not-found` (installé par défaut sur Ubuntu Desktop), le message est du type `Command 'whoamy' not found, did you mean:` suivi d'une suggestion (`command 'whoami' from deb coreutils`) : la chaîne « Command not found » n'y apparaît pas d'un bloc (format connu, confirmé en partie par les rapports Launchpad du paquet ; non exécuté ici, pas d'Ubuntu). Un apprenant sous Linux qui cherche la phrase exacte ne la trouvera pas. — Correction : « Sous Linux, le message dit que la commande est introuvable (*command not found*). Ubuntu peut même te proposer la bonne commande (*did you mean…*). » ; dans la solution, « le message contient *not found* ». Idéalement, relever le message sur l'Ubuntu de WSL au chapitre 3, sinon `TODO(vérifier)`.

- [majeur] lecon.mdx:85-87 — Bloc du message d'erreur PowerShell (une seule ligne). — Sortie incomplète, donc trompeuse pour une débutante. Dans Windows PowerShell 5.1, le message est en rouge et suivi de lignes techniques. Relevé du 30 novembre 2026, version anglaise (la ligne `At line:1 char:1` vaut pour une commande tapée seule) :

      whoamy : The term 'whoamy' is not recognized as the name of a cmdlet, function, script file, or operable program.
      Check the spelling of the name, or if a path was included, verify that the path is correct and try again.
      At line:1 char:1
      + whoamy
      + ~~~~~~
          + CategoryInfo          : ObjectNotFound: (whoamy:String) [], CommandNotFoundException
          + FullyQualifiedErrorId : CommandNotFoundException

  Awa verra un bloc rouge de sept lignes, pas une ligne. L'exemple veut lui apprendre à ne pas paniquer devant un message : il faut lui montrer ce qu'elle verra vraiment. — Correction : soit montrer le bloc complet relevé (en anglais, daté) à côté de la phrase française de Le Crabe Info, soit au minimum ajouter : « Le message s'affiche en rouge. Il est suivi de quelques lignes techniques (`Au caractère…`, `CategoryInfo…`) : ignore-les pour l'instant, lis la première phrase. » Le soulignement `~~~~~~` sous le mot fautif mérite d'être signalé : il montre où est l'erreur.

- [majeur] lecon.mdx:134 — Solution du mini-exercice 2 : « Avec `whoami`, tu obtiens ton nom d'utilisateur, […] C'est aussi le nom de ton dossier personnel. » — Généralisation non sourcée, contredite par la leçon précédente. `fichiers-dossiers` (l. 65) prévient que le dossier personnel peut s'appeler `awa.n` au lieu de `Awa` ; le nom du dossier ne suit pas non plus un renommage du compte. L'apprenante dont les deux noms diffèrent croira s'être trompée. — Correction : « C'est souvent aussi le nom de ton dossier personnel, mais pas toujours (voir la leçon sur les fichiers). » Dans l'exemple 1 (l. 68), la phrase sur Awa peut rester : c'est son cas.

## Mineur

- [mineur] lecon.mdx:70-75 — « Sous Ubuntu, la documentation montre cet échange » puis `user@computer:~$ whoami`. — La page Ubuntu montre `user@computer:/etc$` (ligne 471 du `.txt`), pas `~$`. Le bloc est adapté, pas cité. — Correction : « Sous Ubuntu, l'échange ressemble à ceci (adapté de la documentation) ».

- [mineur] lecon.mdx:47 — « il regarde dans une liste de dossiers réservés aux programmes » — « réservés » est plus fort que la source (f21 : « all directories listed in your PATH variable »). — Correction : « une liste de dossiers où sont rangés les programmes ».

- [mineur] lecon.mdx:56 — « une mauvaise casse » — « casse » n'est pas défini (mot d'imprimerie inconnu d'Awa). — Correction : « une erreur de casse (majuscule au lieu de minuscule) ».

- [mineur] lecon.mdx:54 — « elle donne le domaine et le nom d'utilisateur. Sur un PC personnel, le domaine est en général le nom de ton ordinateur. » — « domaine » n'est pas défini ; la seconde phrase n'a pas de renvoi (le relevé de l'exemple 1 la confirme). — Correction : définir en une demi-phrase (réseau d'entreprise qui gère les comptes) et rattacher la seconde phrase au relevé daté.

- [mineur] lecon.mdx:27 — « Au module 3, tu croiseras un autre sens du mot *prompt* » — Il n'y a pas de « module 3 » : le programme parle d'« étape 3 » (le glossaire place *prompt* LLM au module 3.2). Même raccourci dans `docs/glossaire.md`, entrée `invite`. — Correction : « À l'étape 3 », et corriger le glossaire de même.

- [mineur] lecon.mdx:17 — « Au chapitre 2, chaque système utilise son propre terminal. » — La leçon est dans le chapitre 2. — Correction : « Dans ce chapitre, … ».

- [mineur] lecon.mdx:23-27 — L'application « Invite de commandes » arrive quatre lignes avant « l'**invite** (*prompt*) ». Homonyme non signalé, alors que la leçon traite avec soin « interpréteur » et *prompt*. — Correction : à la l. 27, « Ne confonds pas avec l'application « Invite de commandes » : l'invite, c'est la ligne d'attente, dans n'importe quel terminal. »

- [mineur] lecon.mdx:19 — Ouverture de PowerShell. Dans la recherche du menu Démarrer de Windows 10 apparaissent aussi « Windows PowerShell ISE » et « Windows PowerShell (x86) » ; le menu `Win+X` propose « Windows PowerShell (admin) ». Rien n'aide Awa à choisir ni ne repère une fenêtre ouverte en administrateur par erreur. — Correction : « Choisis « Windows PowerShell », sans « ISE » ni « (x86) » » ; et « Si le titre de la fenêtre commence par « Administrateur : », ferme-la. » (comportement connu de Windows 10, à relever avant d'écrire, sinon `TODO(vérifier)`).

- [mineur] lecon.mdx:21 — Linux : seul `Ctrl+Alt+T` est donné ; la source dit « most Linux systems » et donne d'abord un autre chemin. Cas sans verdict si le raccourci ne marche pas. — Correction : « Sinon, sur Ubuntu, clique sur Activités en haut à gauche et tape « terminal » » (page Ubuntu, ligne 279 du `.txt`).

- [mineur] lecon.mdx:130-138 — Mini-exercice 2 : tout le monde tape `whoamy`, Mac compris, mais la solution ne couvre que Windows en français et Linux. Ni le Mac (zsh) ni le Windows en anglais (« Check the spelling of the name ») n'ont de verdict. — Correction : ajouter la partie utile du message anglais (relevée) ; pour le Mac, « un message qui dit que la commande est introuvable » (le message zsh n'est pas sourcé dans le dossier).

- [mineur] lecon.mdx:147 — « Une sortie ou un silence veulent en général dire que la commande a marché. » — Un message d'erreur est aussi du texte affiché. — Correction : « Une réponse normale ou un silence… ».

- [mineur] assets/terminal-schema.svg — Juste, lisible, cohérent avec le texte et le texte alternatif. Seule remarque : « Le shell cherche un programme de ce nom » simplifie PowerShell, qui cherche aussi cmdlets, fonctions et alias (son message d'erreur le dit : « applet de commande, fonction, fichier de script ou programme exécutable »). Acceptable à ce niveau ; une demi-phrase dans l'exemple 2 éviterait la contradiction apparente.

## Points vérifiés et conformes

- Fidélité : lignes 1, 2, 4 à 8, 10, 12 à 16, 18 à 22, 26 et 27 du tableau des faits conformes ; vérifié dans les `.txt` : icône de Spotlight dans la barre des menus, `PS C:\>`, `michael@MacBook-Pro ~ %`, `exit` puis Retour, f15 « usually means the command succeeded ».
- Sécurité : règle « jamais en administrateur » posée et justifiée ; aucune commande dangereuse ; noms réels remplacés dans la sortie relevée, et annoncé.
- Format : `<Notion>`, `<Exemple>`, `<Erreur>`, `<MiniExercice>`/`<Solution>` corrects ; notes complètes (éditeur, titre, langue, date) ; texte alternatif fidèle au schéma.
- Glossaire : `shell` (A), `commande` (B), `invite` (B) présents et employés conformément ; les gras « Linux », « PowerShell », « Ubuntu » et les titres d'étapes signalés par le tableau ne sont pas des termes.
- Licences : citations courtes (Apple, Le Crabe Info) ; Ubuntu CC BY-SA 3.0 compatible ; rien de recopié au-delà.
- Profondeur : environ 1 550 mots ; mécanisme expliqué, analogie avec sa limite, trois exemples, un cas d'échec. « PowerShell en administrateur » et « Invite de commandes au lieu de PowerShell » pourraient devenir des `<Erreur>`.

## Faits non vérifiés

- Message exact d'Ubuntu (`command-not-found`) pour `whoamy` : non exécuté (pas d'Ubuntu) ; format connu, confirmé en partie par Launchpad (recherche web du 30 novembre 2026).
- Message de zsh sur Mac pour une commande inconnue : non vérifié (pas de Mac).
- Lignes techniques du message français de PowerShell 5.1 (`Au caractère Ligne:1 : 1`…) : non relevées sur un Windows en français.
- Titre « Administrateur : Windows PowerShell » et entrées « ISE » / « (x86) » du menu Démarrer : non relevés pendant cette relecture.
- Raccourci du menu Démarrer sous Windows 11 (ouverture dans Windows Terminal, dossier de départ) : le relevé ne porte que sur Windows 10.

Sources de la recherche web (30 novembre 2026) : [Launchpad, bug 1761275 du paquet command-not-found](https://bugs.launchpad.net/ubuntu/+source/command-not-found/+bug/1761275), [wiki Ubuntu, CommandNotFoundMagic](https://wiki.ubuntu.com/CommandNotFoundMagic).
