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

## QCM 2 : traiter du texte au terminal

### Majeurs

**[majeur] q015 à q017 et q019 à q025 : la bonne réponse se repère à sa forme.** Dans les **10 questions à réponse unique sur 10**, elle est la plus courte (compté par script). Exemples : q020 d, 28 signes contre 56 à 60 ; q025 a, 27 contre 68 à 76 ; q016 c, 40 contre 70 à 73. De plus, dans q016, q020, q021, q024 et q025, c'est le seul choix sans commentaire entre parenthèses. Choisir la plus courte donne donc 100 % à ces questions. Correction : supprimer toutes ces parenthèses, puis recompter les longueurs. Les remplacements ci-dessous n'en ont pas.

**[majeur] q015 à q021 et q023 à q026 : scénarios copiés de la leçon.**

| Question | Déjà dans la leçon |
| --- | --- |
| q015 | exemple 1 de `compter-trier`, commandes identiques |
| q016 | exemple 3, même `produits.txt`, même chaîne |
| q017 | erreur « cut -d ',' -f 5,2 », commande identique |
| q018 | exemple 3 de `couper-colonnes` (`"Mensah, Afi"`) |
| q019 | erreur « unknown option to `s' », commande identique |
| q020 | mini-exercice `sed-2`, point 1, mot pour mot |
| q021 | exemple 3 de `awk`, commande identique |
| q023 | erreur « extra operand », commande identique |
| q024 | mini-exercice `tr-head-tail-1`, même réponse |
| q025 | erreur « Appliquer .champ directement sur un tableau » |
| q026 | exemples 2 et 3 de `jq` |

Remplacements vérifiés par exécution :

- **q015** — « `wc accueil.md` affiche `12 85 540 accueil.md`. Combien de mots contient ce fichier ? » (l'ordre fixe lignes, mots, octets est dans la leçon)
  - a `12` : Faux. Le premier nombre compte les sauts de ligne.
  - b* `85` : Juste. L'ordre est fixe : sauts de ligne, mots, octets.
  - c `540` : Faux. Le troisième nombre donne la taille en octets.
  - d `637` : Faux. On n'additionne pas les trois : chacun mesure autre chose.
- **q016** — « `produits.txt` contient, dans l'ordre : `noix`, `noix`, `savon`, `noix`. Qu'affiche `uniq produits.txt` ? »
  - a* `noix`, `savon`, `noix` : Juste. `uniq` fusionne seulement les lignes identiques qui se touchent.
  - b `noix`, `savon` : Faux. C'est le résultat de `sort -u`.
  - c `savon`, `noix` : Faux. C'est `uniq -u`, qui garde les lignes sans copie voisine.
  - d `noix`, `noix`, `savon`, `noix` : Faux. Les deux premières lignes se touchent : elles sont fusionnées.
- **q017** — « `clients.csv` contient trois lignes : `code;nom`, `K1;Afi` et `# Fin export`. Qu'affiche `cut -d ';' -f 2 clients.csv` ? »
  - a `nom`, `Afi` : Faux. Pour masquer la dernière ligne, il faut ajouter `-s`.
  - b* `nom`, `Afi`, `# Fin export` : Juste. Sans `-s`, une ligne sans délimiteur s'affiche en entier.
  - c « `nom`, `Afi`, puis une ligne vide » : Faux. `cut` recopie la ligne telle quelle, il ne la vide pas.
  - d `code`, `K1`, `# Fin export` : Faux. Les champs commencent à `1` : `-f 2` vise le nom.
- **q018** (multiple) — « Dans quels cas `cut` ne suffit-il pas ? **Coche toutes les bonnes réponses.** » (déduit des règles de la leçon ; les deux limites ont été exécutées)
  - a* « Afficher le montant avant le client, placé avant lui dans le fichier » : Juste. `cut` garde toujours l'ordre d'origine. Il faut `awk`.
  - b* « Lire la ville placée après un nom comme `"Kossi, Ama"`, dans un CSV à virgules » : Juste. `cut` ignore les guillemets et coupe le nom en deux.
  - c « Garder la date, toujours sur les 10 premiers caractères » : Faux. `cut -c 1-10` suffit.
  - d « Garder la colonne 2 d'un fichier TSV » : Faux. `cut -f 2` suffit : la tabulation est le délimiteur par défaut.
- **q019** — « `tarifs.txt` contient la ligne `Savon 500 FCFA, avant 600 FCFA`. Qu'affiche `sed 's/FCFA/& (XOF)/' tarifs.txt` ? »
  - a* `Savon 500 FCFA (XOF), avant 600 FCFA` : Juste. `&` reprend le texte trouvé. Sans `g`, seule la première occurrence change.
  - b `Savon 500 FCFA (XOF), avant 600 FCFA (XOF)` : Faux. Il faudrait le flag `g`.
  - c `Savon 500 & (XOF), avant 600 FCFA` : Faux. Dans le remplacement, `&` représente le texte trouvé.
  - d `Savon 500 (XOF), avant 600 FCFA` : Faux. `&` remet `FCFA` : le mot n'est pas perdu.
- **q020** — « Aïcha lance `sed '/BROUILLON/d' page.md` : les brouillons ne sont plus à l'écran. Mais `cat page.md` les montre encore. Pourquoi ? »
  - a* « Sans `-i`, `sed` ne change pas le fichier » : Juste. Il écrit le résultat sur `stdout`. Le fichier reste intact.
  - b « Il manque le flag `g` après `d` » : Faux. `g` sert à la commande `s`. `d` supprime déjà chaque ligne visée.
  - c « Il manque `-n`, qui enregistre le résultat » : Faux. `-n` coupe l'affichage automatique, il n'enregistre rien.
  - d « `d` cache les lignes, seul `p` les supprime » : Faux. `p` affiche des lignes, `d` les retire du résultat.
- **q021** — « `stock.csv` contient trois lignes, sans en-tête : `savon;4;3200`, `beurre;10;18000`, `noix;15;4500`. Qu'affiche `awk -F';' '$2 >= 10 { n += 1 } END { print n }' stock.csv` ? »
  - a `1` : Faux. `>=` accepte aussi `10` : la ligne `beurre` compte.
  - b* `2` : Juste. `n` augmente de 1 pour `beurre` et pour `noix`, puis `END` l'affiche une fois.
  - c `25` : Faux. Ce serait `n += $2`, qui additionne les quantités.
  - d « `1`, puis `2` » : Faux. `print` est dans `END` : il s'exécute une seule fois.
- **q023** — « Koffi veut réduire les espaces doubles de `Lot  A:  25 000` à un seul. Avec `tr -d ' '`, il obtient `LotA:25000`. Que change-t-il ? »
  - a* « Il remplace `-d` par `-s` » : Juste. `-s` réduit chaque suite d'espaces à un seul espace.
  - b « Il remplace `-d` par `-c` » : Faux. `-c` vise les caractères absents de la liste.
  - c « Il met deux espaces entre les apostrophes » : Faux. `tr` lit une liste de caractères : deux espaces valent un seul.
  - d « Il ajoute le nom du fichier à la fin » : Faux. `tr` lit seulement `stdin`.
- **q024** — « `sync.log` compte 9 lignes. Aïcha veut voir seulement les lignes 4 et 5. Que tape-t-elle ? »
  - a* `tail -n +4 sync.log | head -n 2` : Juste. `tail` démarre à la ligne 4, puis `head` garde 2 lignes.
  - b `head -n 4 sync.log | tail -n 2` : Faux. On obtient les lignes 3 et 4.
  - c `tail -n 4 sync.log | head -n 2` : Faux. Sans `+`, `tail` prend les 4 dernières : on obtient 6 et 7.
  - d `head -n 2 sync.log | tail -n +4` : Faux. `head` ne laisse que 2 lignes : `tail` n'affiche rien.
- **q025** — « `export.json` contient `{"ville": "Kara", "lots": [{"lot": "A"}, {"lot": "B"}]}`. Quelle commande affiche les deux codes ? »
  - a `jq '.lots | .lot' export.json` : Faux. `.lots` est un tableau : il faut le déplier avant de lire `.lot`.
  - b* `jq '.lots | .[] | .lot' export.json` : Juste. On lit le tableau, on le déplie, puis on lit chaque code.
  - c `jq '.[] | .lot' export.json` : Faux. Sur l'objet, `.[]` donne d'abord `"Kara"`, qui n'a pas de clé `lot`.
  - d `jq '.[0] | .lots | .lot' export.json` : Faux. `.[0]` vise un tableau, mais le fichier commence par un objet.
- **q026** (multiple) — « `lots.json` contient `[{"lot": "KAR-01", "poids_kg": 25}, {"lot": "KAR-02", "poids_kg": 60}]`. **Coche toutes les bonnes réponses.** »
  - a* « `jq '.[-1] | .lot' lots.json` affiche `"KAR-02"` » : Juste. `-1` vise le dernier élément.
  - b* « `jq '.[] | select(.poids_kg > 30) | .lot' lots.json` affiche `"KAR-02"` » : Juste. Seul ce lot dépasse 30 kg.
  - c « `jq '.[1] | .lot' lots.json` affiche `"KAR-01"` » : Faux. Les indices commencent à `0` : `.[1]` est le second lot.
  - d « `jq '.[0] | length' lots.json` affiche `25` » : Faux. Sur un objet, `length` compte les paires : `2`.

**[majeur] q022 (l. 168) : question de mémoire, et la vraie confusion manque.** « Que représente `$NF` ? » se lit telle quelle dans la leçon. L'erreur la plus courante (`$NF` pris pour `NF`, le nombre de champs) n'est dans aucun choix. Remplacement exécuté :
- « La première ligne de `ventes.txt` est `savon Kara 12 7200`. Qu'affiche `awk '{ print $NF }'` pour cette ligne ? »
  - a `4` : Faux. C'est `NF`, sans `$` : le nombre de champs.
  - b* `7200` : Juste. `NF` vaut 4 ici : `$NF` lit le champ 4, le dernier.
  - c `1` : Faux. C'est `NR`, le numéro de la ligne.
  - d `savon Kara 12 7200` : Faux. La ligne entière est dans `$0`.

**[majeur] q023 b (l. 190), si elle est gardée : explication inexacte.** « Les apostrophes sont recommandées pour protéger les plages du shell » : le shell ne transforme pas `a-z` sans crochets. `tr a-z A-Z` donne le même résultat (exécuté), et la leçon ne dit pas cela. Texte : « Faux. Avec ou sans apostrophes, `tr` reçoit la même plage `a-z`. Le problème est le nom de fichier à la fin. »

### À corriger si l'ancienne question est gardée (mineurs)

- **q016 d (l. 35)** — « `wc -l` renvoie un seul nombre » est inexact : le nom du fichier suit (exécuté : `5 p.txt`). Texte : « Faux. `wc -l` affiche une seule ligne, `5 produits.txt`, pas le détail par produit. »
- **q017 a (l. 57)** — « sans lignes sans virgule » est confus. Texte : « La colonne 2, puis la colonne 5, pour les seules lignes avec virgule ».
- **q018 c et d (l. 79)** — L'énoncé demande ce qui explique des résultats « coupés ou vides ». c et d parlent d'autre chose et s'éliminent par la forme. Le remplacement règle ce point.
- **q019 (l. 102)** — Message retouché : GNU `sed` écrit `` unknown option to `s' ``, comme dans la leçon, et non `'s'`. Le mettre dans un bloc `text` : `` sed: -e expression #1, char 10: unknown option to `s' ``.
- **q020 c (l. 124)** — « mode silencieux sur place » est faux : le mode silencieux, c'est `-n`. L'explication est incomplète. Texte du choix : `sed -i '2,4p' catalogue.md`. Explication : « Faux. `-i` modifie le fichier. Sans `-n`, les lignes 2 à 4 y seraient en double. » (exécuté)
- **q024 d (l. 212)** — Ajouter ce que fait la commande : « Faux. `head` part toujours du début : la ligne d'en-tête reste affichée. »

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
