# Relecture expert (étape 8) : QCM des chapitres 1 et 2 du module 0.2

Relu le 27 décembre 2026. Aucun fichier modifié.
- 00-fondations/02-outils/qcm/01-le-terminal.yaml (q001 à q014)
- 00-fondations/02-outils/qcm/02-traiter-du-texte-au-terminal.yaml (q015 à q026)

**Bilan : 0 bloquant.** Les 26 clés de réponse sont justes, et une seule réponse (ou exactement les réponses marquées) est défendable. Deux défauts de fond touchent les deux banques :
- presque toutes les questions recopient un exemple, une erreur ou un mini-exercice de la leçon ;
- au chapitre 2, la bonne réponse se repère sans rien savoir.

**Contrôles**
- `outils/qcm.py --valider` : RÉUSSI sur les deux fichiers, 0 bloquant, 0 alerte.
- Couverture : 2 questions par notion, pour les 7 notions du ch. 1 et les 6 du ch. 2. Objectifs et notions conformes à `fiche.md` (O1 : 8 questions, O2 : 6 ; ch. 2 : O2 partout).
- Difficulté (niveaux 1/2/3) : 3/8/3 au ch. 1, 2/7/3 au ch. 2. C'est proche de 30/50/20.
- `qcm.py` mélange les choix : la place de la bonne réponse n'est pas un problème.
- Commandes exécutées dans un dossier temporaire neuf sur macOS (outils BSD, jq 1.7.1). Je n'ai rien conclu d'une différence BSD.

---

## QCM 1 : le terminal

### Majeurs

**[majeur] q001 à q014 : scénarios copiés de la leçon.** `consignes/qcm.md` l'interdit : « ne reprends ni un exemple ni un mini-exercice des leçons, même avec d'autres noms ».

| Question | Déjà dans la leçon |
| --- | --- |
| q001 | mini-exercice `se-reperer-2`, même demande, même réponse `ls -lAh` |
| q002 | exemple 2 et mini-exercice `se-reperer-1` |
| q003 | erreur « cp: -r not specified » et exemple 2 (`pages-sauvegarde`) |
| q004 | mini-exercice `gerer-fichiers-2` (mêmes `a.md`, `b.md`) et exemple 3 |
| q005 | mini-exercice `jokers-1`, point 2 : mêmes 6 fichiers, même motif |
| q006 | exemple 2 et première erreur de `jokers` |
| q007 | erreur « paths must precede expression » (mêmes `a.md`, `b.md`) |
| q008 | exemple 3 de `trouver-fichiers` |
| q009 | exemple 1 de `lire-chercher` (`acces.log`, `/500`, `q`) |
| q010 | mini-exercice `lire-chercher-2`, point 2, mot pour mot |
| q011 | mini-exercice `redirections-1` (seul l'accent de Lomé change) |
| q012 | erreur « 2>&1 », commande identique |
| q013 | exemple 3 de `pipes` |
| q014 | erreur « Les messages d'erreur traversent le pipe », commande identique |

Remplacements ci-dessous, chacun avec des faits de la leçon et vérifié par exécution (sauf mention). `*` = bonne réponse. Garder id, objectif, notion, type et difficulté.

- **q001** — « Aïcha entre dans un dossier et tape `ls` : rien ne s'affiche. Koffi dit pourtant y avoir laissé un fichier `.env`. Quelle commande le montre ? »
  - a* `ls -a` : Juste. `-a` affiche aussi les noms qui commencent par un point.
  - b `ls -l` : Faux. `-l` ajoute des détails, mais laisse les fichiers cachés de côté.
  - c `ls -R` : Faux. `-R` descend dans les sous-dossiers, sans montrer les fichiers cachés.
  - d `ls -h` : Faux. `-h` change seulement l'écriture des tailles.
- **q002** — « Koffi est dans `/home/koffi/karite/scripts`. Il tape `cd ../pages`, puis `cd -`, puis encore `cd -`. Où est-il ? »
  - a* `/home/koffi/karite/pages` : Juste. Le premier `cd -` ramène dans `scripts`, le second revient dans `pages`.
  - b `/home/koffi/karite/scripts` : Faux. C'est sa place après un seul `cd -`.
  - c `/home/koffi/karite` : Faux. `cd -` ne remonte pas au parent : c'est le rôle de `cd ..`.
  - d `/home/koffi` : Faux. `cd -` ne remonte pas tout l'historique : il bascule entre deux dossiers.
- **q003** — « `brouillon.md` existe dans le dossier courant et aussi dans `archives/`. Koffi tape `mv brouillon.md archives`. Que se passe-t-il ? »
  - a* « Le fichier de `archives/` est remplacé, sans question » : Juste. Sans `-i`, `mv` écrase le fichier du même nom.
  - b « `mv` demande une confirmation avant de remplacer » : Faux. Il faut `mv -i` pour cela.
  - c « `mv` refuse, car ce nom existe déjà à l'arrivée » : Faux. Par défaut, `mv` ne refuse pas : il remplace.
  - d « Le dossier `archives` prend le nom `brouillon.md` » : Faux. La destination est un dossier existant : `mv` déplace le fichier dedans.
- **q004** (multiple) — « Un dossier contient seulement `rapports/`, avec `mars.csv` dedans. Chaque commande est lancée seule. Quelles commandes créent un dossier `bilan` ? **Coche toutes les bonnes réponses.** »
  - a* `mv rapports bilan` : Juste. `bilan` n'existe pas : `mv` renomme le dossier, sans `-r`.
  - b `cp rapports bilan` : Faux. Sans `-r`, `cp` refuse de copier un dossier.
  - c* `mkdir -p bilan/mars` : Juste. `-p` crée aussi le parent manquant, `bilan`.
  - d `touch bilan` : Faux. `touch` crée un fichier vide, pas un dossier.
- **q005** — « Un dossier contient `lot-1.csv`, `lot-2.csv`, `lot-12.csv`, `lot-a.csv` et `.lot-3.csv`. Que renvoie `ls -1 lot-?.csv` ? »
  - a* `lot-1.csv`, `lot-2.csv`, `lot-a.csv` : Juste. `?` remplace exactement un caractère, chiffre ou lettre.
  - b `lot-1.csv`, `lot-2.csv` : Faux. `?` accepte aussi une lettre : `lot-a.csv` correspond.
  - c `lot-1.csv`, `lot-12.csv`, `lot-2.csv`, `lot-a.csv` : Faux. `12` fait deux caractères.
  - d `lot-1.csv`, `lot-2.csv`, `lot-a.csv`, `.lot-3.csv` : Faux. Un nom qui commence par un point est ignoré.
- **q006** — « Le dossier d'Aïcha contient `accueil.html` et un sous-dossier `pages/`, avec `savon.md` dedans. `ls *.md` répond `ls: cannot access '*.md': No such file or directory`. Pourquoi ? »
  - a* « `*` ne descend pas dans `pages/` : aucun nom ne correspond » : Juste. Sans correspondance, `bash` laisse `*.md` tel quel. Il faut `ls pages/*.md`.
  - b « Il manque des guillemets : il faut écrire `ls "*.md"` » : Faux. Les guillemets bloquent l'expansion : l'erreur resterait.
  - c « `ls` ne comprend pas les jokers, contrairement à `rm` » : Faux. C'est `bash` qui remplace les jokers, pour toutes les commandes.
  - d « Les fichiers `.md` sont cachés par défaut » : Faux. Seuls les noms qui commencent par un point sont cachés.
- **q007** — « `fiches/` contient deux fichiers, `a.md` et `Brouillon.MD`, et un sous-dossier vide nommé `notes.md`. Quelles entrées affiche `find fiches -name '*.md'` ? »
  - a « `a.md` seulement » : Faux. Sans `-type f`, `find` garde aussi les dossiers.
  - b* « `a.md` et le dossier `notes.md` » : Juste. `-name` regarde le nom, pas le type, et tient compte de la casse.
  - c « `a.md` et `Brouillon.MD` » : Faux. `.MD` ne correspond pas à `.md` : il faudrait `-iname`.
  - d « `a.md`, `Brouillon.MD` et le dossier `notes.md` » : Faux. Pour les trois, il faudrait `-iname`.
- **q008** — « `find pages -name '*.md' -exec wc -l {} \;` affiche une ligne par fichier. Koffi veut aussi la ligne `total`. Que change-t-il ? »
  - a* « Il remplace `\;` par `+` à la fin » : Juste. Avec `+`, `wc` reçoit tous les fichiers en une fois et affiche le total.
  - b « Il retire `{}` de la commande » : Faux. `{}` marque la place des chemins trouvés.
  - c « Il ajoute `-type f` avant `-name` » : Faux. Ce test choisit les fichiers, pas le nombre de lancements.
  - d « Il ajoute `-maxdepth 1` après `pages` » : Faux. Cette option limite la profondeur de recherche.
- **q009** — « Koffi ouvre `acces.log` avec `less`. Il tape `/erreur`, puis Entrée. `less` ne trouve rien, mais le fichier contient `ERREUR`. Pourquoi ? » (d'après la leçon, non exécuté : `less` est interactif)
  - a* « La recherche distingue majuscules et minuscules » : Juste. Par défaut, `erreur` ne trouve pas `ERREUR`.
  - b « `less` cherche seulement dans la page affichée » : Faux. `/` saute jusqu'à la prochaine ligne trouvée, plus loin dans le fichier.
  - c « `less` ne sait pas chercher : il faut `cat` » : Faux. `/` lance une recherche dans `less`.
  - d « Il faut taper `q` avant de chercher » : Faux. `q` ferme `less`.
- **q010** — « `sync.log` contient ces lignes : `INFO debut`, `ERROR disque plein`, `INFO fin, 1 ERROR`, `ERROR reseau`. `grep -c 'ERROR' sync.log` affiche `3`. Koffi veut compter seulement les lignes de niveau `ERROR`. Que tape-t-il ? »
  - a* `grep -c '^ERROR' sync.log` : Juste. `^` vise le début de la ligne : le résultat est `2`.
  - b `grep -n '^ERROR' sync.log` : Faux. `-n` affiche les lignes avec leur numéro, sans les compter.
  - c `grep -c 'ERROR$' sync.log` : Faux. `$` vise la fin de la ligne : seule `INFO fin, 1 ERROR` est comptée.
  - d `grep -v '^ERROR' sync.log` : Faux. `-v` affiche les autres lignes.
- **q011** — « Koffi tape `echo "debut" > journal.txt`, puis `ls absent 2>> journal.txt`. Le dossier `absent` n'existe pas. Que contient `journal.txt` ? »
  - a* « `debut`, puis le message d'erreur de `ls` » : Juste. `2>>` ajoute `stderr` à la fin du fichier.
  - b « Le message d'erreur de `ls` seulement » : Faux. C'est `2>` qui aurait effacé `debut`.
  - c « `debut` seulement, car l'erreur va à l'écran » : Faux. `2>>` détourne justement les erreurs vers le fichier.
  - d « Rien, car la seconde commande a échoué » : Faux. Une erreur n'efface pas le fichier.
- **q012** — « Aïcha tape `python3 import.py > bilan.txt`. `bilan.txt` contient le bilan, mais `Attention : prix manquant` s'affiche à l'écran. Pourquoi ? »
  - a « `>` affiche toujours une copie à l'écran » : Faux. C'est `tee` qui copie aussi vers l'écran.
  - b* « Le script écrit cette ligne sur `stderr` » : Juste. `>` ne déplace que `stdout`. Il faut `2>` ou `&>` pour les erreurs.
  - c « Il fallait `>>` pour enregistrer toutes les lignes » : Faux. `>>` ajoute à la fin, mais ne prend aussi que `stdout`.
  - d « Le script écrit cette ligne sur `stdin` » : Faux. `stdin` est une entrée : on n'y affiche rien.
- **q013** — « `pages/` contient `a.md`, `b.md` et `savon.md`. Koffi tape `ls pages | tee liste.txt | grep "savon"`. Que contient `liste.txt` ? »
  - a « Seulement `savon.md`, comme à l'écran » : Faux. Le filtre vient après `tee`.
  - b* « Les trois noms, car `tee` passe avant `grep` » : Juste. `tee` écrit tout ce qu'il reçoit, puis le transmet à `grep`.
  - c « Rien, car `grep` prend toutes les lignes » : Faux. `tee` copie le texte vers le fichier et vers la suite.
  - d « `a.md` et `b.md`, que `grep` a écartés » : Faux. `tee` ne sait pas ce que `grep` va garder.
- **q014** (multiple) — « `ventes.csv` existe, `absent` n'existe pas. `ls absent ventes.csv | wc -l` affiche un message d'erreur, puis `1`. **Coche toutes les bonnes réponses.** »
  - a* « `wc` a reçu seulement la ligne `ventes.csv` » : Juste. `|` ne transmet que `stdout`.
  - b* « Avec `|&` à la place de `|`, le résultat serait `2` » : Juste. `|&` envoie aussi le message d'erreur dans le pipe.
  - c « `wc` a compté le message d'erreur, pas `ventes.csv` » : Faux. Le message passe par `stderr`, hors du pipe.
  - d « Avec `2> /dev/null` avant `|`, le résultat serait `0` » : Faux. L'erreur serait jetée, mais `ventes.csv` compterait toujours : `1`.

### À corriger si l'ancienne question est gardée

- **[majeur] q006 d (l. 124)** — « Il faut écrire `ls ./*.md` » : cette commande marche vraiment (exécutée). L'explication ne le dit pas, et une apprenante qui l'essaie croira avoir eu raison. Texte : « Il faut écrire `ls "./*.md"`, avec le dossier courant ». Explication : « Faux. Les guillemets bloquent encore l'expansion. `ls *.md`, sans guillemets, suffit. »
- **[mineur] q001 c et d (l. 13)** — Les parenthèses donnent la réponse : c dit « sans afficher les fichiers cachés », alors que l'énoncé veut les voir. Textes : `ls -R` et `ls -lh`.
- **[mineur] q004 (l. 79)** — `rm -ri` pose des questions, et « réussissent » dépend des réponses. Énoncé : « Chaque commande est lancée seule, et Koffi répond `y` à toute question. Lesquelles se terminent sans erreur ? »
- **[mineur] q012 a (l. 261)** — La bonne réponse fait 115 signes, contre 41 à 88 pour les autres. Texte : « `2>&1` a copié l'écran avant que `>` ne déplace `stdout` ».
- **[mineur] q014 d (l. 305)** — « `grep` ignore toujours les lignes qui contiennent `cannot` » est absurde. Texte : « `grep` a reçu le message d'erreur, puis l'a affiché ». Explication : « Faux. Le message ne passe pas par `grep` : il va droit à l'écran par `stderr`. »

---

## Hors QCM, à signaler au mainteneur

**[majeur] Cours 1, l. 865 et 1561 : la sortie de `find . -name *.md` semble fausse.** Avec `a.md` et `b.md`, la leçon montre `` paths must precede expression: `a.md' ``. GNU `find` cite le **deuxième** nom, car le premier est accepté par `-name`. Donc `` `b.md' ``.
- Preuve 1 : un rapport de bogue GNU de 2020 montre, avec `fil1.c` et `fil2.c`, le message sur `` `fil2.c' `` (lu dans un résumé de recherche web du 27 décembre 2026 : https://lists.gnu.org/archive/html/bug-findutils/2020-12/msg00019.html, lien probable, page non ouverte).
- Preuve 2 : la page `fabrication/pages/f605ebfb02075fcd.txt` (l. 2337 et suivantes) explique que `-name` accepte un seul motif.
- Preuve 3 : `find` sur macOS se plaint aussi de `b.md`.
- Aucun relevé n'est gardé dans `fabrication/00-fondations/02-outils/01-le-terminal/trouver-fichiers/audits/`. À rejouer sous Ubuntu, puis corriger aussi `lecon.mdx` (l. 135) et `cadre.mdx` (l. 73). q007 n'est pas touchée : elle ne cite pas le nom.

## Bilan

**26 questions vérifiées sur 26** (14 + 12). Commandes exécutées pour toutes, sauf q009 (`less` est interactif).

**Non vérifié**
- Le texte exact des messages GNU (`cp`, `rm`, `rmdir`, `ls`, `grep`, `sed`, `tr`, `find`) : pas d'Ubuntu ni de Docker ici. Je les ai comparés à la leçon. Les comportements ont été exécutés en version BSD.
- `|&` : `/bin/bash` de macOS est en 3.2. J'ai exécuté l'équivalent `2>&1 |`, donné par la leçon.
- `-A`, `-h` et `tail -n +N` : comportement GNU pris dans la leçon, même résultat ici pour `tail`.
- La longueur des choix de mes remplacements n'a pas été comptée par script. Elle est à recompter après intégration, surtout q005, q016, q017 et q025. Relancer aussi `qcm.py --valider`.
