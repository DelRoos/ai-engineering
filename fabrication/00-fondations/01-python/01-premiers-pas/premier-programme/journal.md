## Recherche — 2026-11-26

### Décisions
- Découpage en 7 questions ciblées sur le périmètre exact de `premier-programme` (« Ton premier programme avec print ») sans empiéter sur les leçons suivantes du chapitre 1 (`executer-script`, `mode-interactif`, `variables`, `erreurs-debutant`, `aide`), tout en couvrant les termes prévus par la fiche (`programme`, `script`), la syntaxe et les options essentielles de `print()` (`sep`, `end`), les apostrophes/accents (UTF-8), les erreurs typiques d'un débutant sur `print()`, l'origine de `print()` comme fonction en Python 3 et les versions actuelles supportées.
- Sélection de 12 pages candidates (dans la borne de 3 à 12) avec majorité de sources primaires (documentation officielle Python en français et en anglais, norme PEP 3105, Developer's Guide, python.org/downloads) complétées par un livre et deux cours universitaires reconnus déjà référencés dans `fiche.md` ou de référence francophone (`Think Python` 3e éd., `Cours de Python` de l'Université Paris Cité, `CS50P` de Harvard).
- Couverture d'au moins 2 pages candidates par question (entre 2 et 6 pages selon la question), y compris sur des domaines distincts quand c'est utile, pour limiter le risque qu'une page inaccessible laisse une question sans source.
- Aucune question ajoutée sur la machine de l'apprenant ou le choix des outils : ces règles viennent d'`AGENTS.md` et de la fiche du module.
- Vérification que chaque URL retenue apparaît telle quelle dans les résultats de recherche, sans aucune URL devinée.

### Écarté
- **Forums et Q&A** (`stackoverflow.com`, `quora.com`, `reddit.com`) : écartés conformément à la règle absolue n° 3 (forums de réponses non vérifiées).
- **Agrégateurs, fermes de contenu et blogs secondaires** (`scribd.com`, `geeksforgeeks.org`, `educba.com`, `askpython.com`, `dev.to`, `medium.com`, `coddy.tech`, `mimo.org`, `plainenglish.io`, `pythonresources.com`, `kufunda.net`, `docstring.fr`, `codecademy.com`) : écartés au profit de sources primaires et de cours universitaires reconnus.
- `https://docs.python.org/3/library/functions.html`, `https://docs.python.org/3/tutorial/interpreter.html`, `https://docs.python.org/3/tutorial/errors.html` : versions anglaises redondantes avec leurs équivalents officiels français déjà retenus ; écartées pour rester dans la limite de 12 pages.
- `https://docs.python.org/fr/3/tutorial/inputoutput.html` : porte principalement sur le formatage avancé (`f-strings`, `.format()`, `%`), enseigné plus loin dans le chapitre 3 (`f-strings`).
- `https://docs.python.org/3/whatsnew/3.15.html` : détaille les nouveautés avancées de Python 3.15 (`lazy import`, `frozendict`, etc.), hors sujet pour une toute première leçon ; `devguide.python.org/versions/` et `www.python.org/downloads/` répondent directement à la question sur les versions maintenues.
- `https://realpython.com/python-print/` : bon article d'expert sur `print()`, mais écarté pour rester dans la limite de 12 pages en privilégiant la documentation officielle, la PEP 3105 et les ressources académiques ouvertes (`Think Python`, Université Paris Cité, `CS50P`).

### Doutes
- `https://docs.python.org/fr/3/library/functions.html` regroupe l'ensemble des fonctions intégrées de Python sur une même page assez longue ; il faudra vérifier lors de la lecture par le pilote que la section consacrée à `print` est bien présente et complète (sinon `peps.python.org/pep-3105/` et `cs50.harvard.edu/python/notes/0/` couvrent aussi les questions 2 et 3, et la version anglaise pourra être ajoutée en secours si nécessaire).
- Les messages d'erreur exacts produits par les versions récentes de Python 3 (par exemple `SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?` ou `SyntaxError: unterminated string literal`) n'apparaissent peut-être pas mot pour mot dans `docs.python.org/fr/3/tutorial/errors.html` ; à vérifier dans les textes lus lors de l'extraction, et compléter par une page de notes de version (par ex. Python 3.10+ sur les messages d'erreur améliorés) si nécessaire.
- La page `https://python.sdv.u-paris.fr/01_introduction/` pourrait surtout traiter l'installation et renvoyer `print()` au chapitre suivant ; à vérifier à la lecture par le pilote (`Think Python` et `CS50P` assurent déjà la couverture des questions 1 et 2).


## Extraction — 2026-11-26

### Décisions
- Lecture intégrale ou ciblée sur toutes les sections utiles des 11 pages effectivement récupérées par le pilote dans `pages/`, et extraction de 61 faits (`f1` à `f61`) couvrant l'ensemble des 7 questions de recherche (`questions_sans_source: []`), avec au moins 2 sources distinctes par question.
- Vérification de la conformité mot pour mot de chaque `citation` avec le texte exact du fichier correspondant (y compris les espaces insécables des pages françaises de `docs.python.org`, les apostrophes typographiques et les séquences d'échappement) et de l'adéquation stricte entre chaque `affirmation` et sa propre `citation`.
- Conservation de `docs-python-fr-functions`, `docs-python-fr-introduction`, `docs-python-fr-interpreter`, `docs-python-fr-errors` comme sources de langue `français` conformément à leur URL `/fr/3/`, tout en notant que certaines sections de ces pages officielles ne sont pas encore traduites en français (notamment la fiche de `print()` dans `functions.html`, la section `3.1.2. Text` dans `introduction.html` et quelques paragraphes de `errors.html`).
- Pour `think-python-chap01`, respect de la licence `CC BY-NC-SA 4.0` : la page est conservée uniquement comme référence de faits techniques généraux corroborés par d'autres sources (ne pas reprendre sa prose dans le cours sous licence `CC BY-SA 4.0`).

### Écarté
- `https://python.sdv.u-paris.fr/01_introduction/` : non lue par le pilote (`URLError : [WinError 10051] A socket operation was attempted to an unreachable network`), donc écartée de `sources.yaml` conformément à la règle de ne citer que des pages lues et ouvertes. Les questions 1 et 2 restent couvertes par `docs-python-fr-interpreter`, `docs-python-lexical`, `cs50p-lecture-0`, `think-python-chap01`, `docs-python-fr-functions` et `docs-python-fr-introduction`.
- Sections hors périmètre des pages longues : fonctions intégrées autres que `print()` dans `functions.html` ; listes, boucles, tranches et `f-strings` dans `introduction.html`, `lexical_analysis.html` et `cs50p-lecture-0` ; blocs `try/except/finally`, `ExceptionGroup` et `raise` dans `errors.html` ; changements non liés à `print()` dans `whatsnew/3.0.html` ; anciennes versions obsolètes dans `python.org/downloads/`.
- Tableau complet des versions dans `devguide.python.org/versions/` : écarté pour les citations brutes au profit du tableau de `python.org/downloads/` (dont les lignes sont plus compactes), tandis que `devguide.python.org/versions/` fournit les définitions officielles des phases (`bugfix`, `security`, `end-of-life`) et le statut de la branche `main` (`3.16`).

### Doutes
- **Formulation exacte des messages `SyntaxError` récents (Python 3.10+)** : les pages lues prouvent bien les types d'erreurs (`SyntaxError` pour parenthèses manquantes ou guillemets invalides, `NameError` pour nom non défini, sensibilité à la casse des identifiants), mais ne contiennent pas mot pour mot les messages modernes tels que `SyntaxError: unterminated string literal` ou `SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`. Lors de la rédaction, il faudra soit s'en tenir aux faits sourcés, soit laisser le pilote vérifier les sorties d'erreur réelles à l'exécution, soit consulter `https://docs.python.org/3/whatsnew/3.10.html` si l'on veut citer ces formulations exactes.
- **Définition scolaire en une phrase de « programme »** : `Think Python` (3e éd., chap. 1) ne contient plus la définition en une phrase « a program is a sequence of instructions » de la 2e édition, et `python.sdv.u-paris.fr/01_introduction/` était inaccessible. Les sources lues couvrent néanmoins le rôle de l'interpréteur, l'exécution d'un script depuis un fichier, le programme canonique `print("hello, world")` et la nature formelle d'un langage de programmation.
- **Incohérence mineure de statut/date sur Python 3.16 entre deux pages officielles** : `devguide.python.org/versions/` indique `main` en statut `feature` (et affiche en pied de page `Last updated on May 27, 2026`, bien que son tableau intègre la sortie de Python 3.15 du 9 octobre 2026 et la fin de vie de 3.10 du 1er octobre 2026), tandis que `www.python.org/downloads/` indique `3.16` en statut `pre-release` (sortie prévue `2027-10-06`). Les deux pages concordent entièrement sur toutes les branches stables et maintenues (`3.15`, `3.14` en `bugfix` ; `3.13`, `3.12`, `3.11` en `security` ; `3.10` en `end-of-life`).


## Plan — 2026-11-26

### Décisions
- Centrage de la leçon sur une seule compétence pratique — afficher du texte et des nombres à l'écran avec `print()` — tout en introduisant brièvement ce que sont un **programme** et un **script** (termes assignés à cette leçon par `fiche.md`), sans anticiper la création et l'exécution d'un fichier `.py` (traitées dès la leçon suivante `executer-script`).
- Choix de 3 termes nouveaux (limite de 3 respectée, tous en catégorie B) : `programme` et `script` (prévus par `fiche.md`), plus `fonction` (déjà défini dans `docs/glossaire.md` en catégorie B pour le module 0.1), nécessaire pour expliquer de façon juste pourquoi les parenthèses sont obligatoires sur `print()` (`f14`, `f45`). La définition de ses propres fonctions reste au chapitre 10 (`def`).
- Respect strict de `notions_prealables: []` : l'exemple et le mini-exercice n'utilisent ni variables (`variables`), ni commentaires `#` (`commentaires`), ni opérateurs arithmétiques (`mode-interactif`, `operateurs`), ni `f-strings`, ni commande de lancement dans le terminal (`executer-script`). L'exemple tient en 5 lignes autonomes et exécutables ; le mini-exercice est réalisable sur papier en attendant la leçon suivante.
- Mise en avant immédiate des deux besoins pratiques d'une apprenante francophone : écriture directe des accents grâce à l'UTF-8 par défaut (`f29`) et usage des guillemets doubles `"..."` pour inclure une apostrophe sans erreur (`f26`, `f27`, `f32`).
- Ancrage sur le fil rouge du module (Fatou, Ibrahima, marché de Sandaga à Dakar, beignets, prix en FCFA) et appui systématique sur les faits sourcés de `sources.yaml`, en doublant chaque point technique issu de `think-python-chap01` (CC BY-NC-SA 4.0) par des sources officielles PSF.

### Écarté
- **Paramètres nommés `sep`, `end`, `file`, `flush` (`f7`, `f8`, `f19`, `f20`, `f21`, `f23`, `f24`)** : écartés pour ne pas introduire la syntaxe des arguments nommés (`nom=valeur`, chapitre 10 `arguments`) ni ajouter une deuxième idée nouvelle dès la première leçon. Seul le comportement par défaut (espace entre les éléments `f9`, retour à la ligne automatique `f22`, ligne vide avec `print()` `f18`) est retenu.
- **Séquences d'échappement `\"`, `\'`, `\n` (`f25`, `f28`)** : réservées à la leçon `caracteres-speciaux` (chapitre 3) ; l'usage des guillemets doubles suffit ici pour les apostrophes.
- **Calculs numériques dans `print()` (`f17`, ex. `2*2`)** : écartés de l'exemple pour ne pas anticiper le mode calculatrice (`mode-interactif`) ni les opérateurs (`operateurs`).
- **Exécution d'un script en ligne de commande, option `-c` (`f2`) et mode interactif (`f10`)** : réservés aux deux leçons suivantes (`executer-script` et `mode-interactif`).
- **Détails internes de l'analyseur lexical (`f3`), arguments avancés de la PEP 3105 (`f46`, `f47`, `f48`) et tableau complet des versions de Python (`f50` à `f61`)** : hors sujet pour une première leçon de débutante ; seul le rappel du passage de Python 2 à la fonction `print()` en Python 3 (`f45`) est gardé dans les pièges pour expliquer pourquoi certains anciens exemples trouvés en ligne n'ont pas de parenthèses.
- **Étude générale des erreurs et exceptions (`f34`, `f35`, `f36`)** : réservée à la leçon `erreurs-debutant` ; seuls les quatre pièges immédiats sur `print()` sont prévenus ici.

### Doutes
- **Absence de `programme` et `script` dans `docs/glossaire.md`** : ces deux termes sont prévus en catégorie B par `fiche.md`, mais ne figurent pas encore dans `docs/glossaire.md` (contrairement à `fonction`). Ils devront y être ajoutés lors de la rédaction ou de la finalisation du module (cette tâche n'autorisant d'écrire que dans `plan.yaml` et `journal.md`).
- **Équilibre entre `programme`/`script` et `print()`** : la fiche rattache les notions de `programme` et `script` à cette première leçon en même temps que `print()`. Lors de la rédaction, il faudra garder l'introduction de `programme` et `script` très brève (2 à 3 phrases) pour que la leçon reste centrée sur une seule idée nouvelle et n'empiète pas sur `executer-script`.
- **Formulation exacte des messages `SyntaxError` récents** : comme relevé à l'étape d'extraction, `sources.yaml` prouve les types d'erreurs (`SyntaxError`, `NameError`) mais pas mot pour mot les messages d'erreur enrichis de Python 3.10+. Lors de la rédaction, il faudra s'en tenir aux faits sourcés (ou faire vérifier les sorties exactes par le pilote).


## Rédaction — 2026-11-26

### Décisions
- **Suivi strict de `plan.yaml`** : ouverture sur le fil rouge de Fatou et Ibrahima au marché de Sandaga (Dakar), introduction brève de **programme** (*program*), **script** (*script*) et **fonction** (*function*) après l'idée (catégorie B), analogie de la fiche de consignes pour un assistant littéral, explication de `print()` (parenthèses obligatoires, texte vs nombres, UTF-8 et apostrophes, plusieurs valeurs et ligne vide), exemple exécutable de cinq lignes (`sandaga.py`), encadré `<Attention>` sur les quatre pièges, puis `<MiniExercice>` réalisable sur papier avec sa `<Solution>`.
- **Respect strict de `notions_prealables: []`** : aucun commentaire `#`, aucune variable, aucun calcul arithmétique, aucune `f-string` et aucune commande de terminal dans le code. Les exemples fautifs dans `<Attention>` sont mis en code en ligne plutôt qu'en blocs `python` pour éviter que le pilote ne tente de les exécuter.
- **Clarté pour une débutante seule** : évitement du jargon prématuré (« chaîne de caractères », « argument », « sortie standard », « sensibilité à la casse ») au profit de formulations directes (« texte », « valeurs », « majuscules et minuscules »), et définition immédiate de `UTF-8`, `SyntaxError` et `NameError`. Les chiffres de l'exemple de Fatou sont annoncés comme fictifs.
- **Vérification des sources et des conditions** : conservation des nuances « par défaut » (UTF-8, espace séparateur, saut de ligne) et « la plupart » (`hello, world`, langues en UTF-8), séparation des renvois pour qu'aucun fait ne glisse d'une source à une autre (par exemple, la mention de Python 2 porte le renvoi `docs-python-whatsnew-30` et l'oubli des parenthèses `think-python-chap01`).

### Écarté
- **Le terme « chaîne de caractères » (`str`)** : écarté pour ne pas dépasser trois termes techniques nouveaux dans la première leçon ; « texte » suffit à ce stade, le type `str` étant abordé dans les leçons suivantes (`type-isinstance`, chapitre 3).
- **Les commentaires `#` dans `sandaga.py` et la solution** : écartés car la syntaxe des commentaires est enseignée plus loin (`commentaires`).
- **Le tiret cadratin `—` dans le titre affiché par `sandaga.py`** : remplacé par un tiret simple `-` plus facile à saisir au clavier pour une débutante, tout en gardant les accents (`É`, `é`) et les apostrophes (`d'arachide`, `d'un`).
- **La formulation exacte des messages `SyntaxError` de Python 3.10+** : écartée car absente de `sources.yaml` ; seuls les noms d'erreurs sourcés (`SyntaxError`, `NameError`) sont mentionnés.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un langage de programmation est un langage formel… » | f6 (`think-python-chap01`) |
| « Python interprète ce texte et le traduit en zéros et en uns… » | f4 (`cs50p-lecture-0`) |
| « Enregistré dans un fichier exécuté par l'interpréteur Python, ce programme s'appelle un script… » | f1 (`docs-python-fr-interpreter`) |
| « La plupart des débutants commencent par un premier programme célèbre : `print("hello, world")`… » | f5 (`cs50p-lecture-0`) |
| « Ses parenthèses `()` sont toujours obligatoires… » | f14 (`think-python-chap01`) |
| « Elle affiche les valeurs que tu lui donnes, sans les guillemets… » | f9, f10 (`docs-python-fr-introduction`) |
| « Python manipule aussi bien du texte que des nombres. » | f11 (`docs-python-fr-introduction`) |
| « Un texte s'écrit entre guillemets simples (`'...'`) ou doubles (`"..."`)… » | f11 (`docs-python-fr-introduction`) |
| « Un nombre s'écrit sans guillemets. » | déduction directe de f11 et f12 |
| « Attention : des chiffres entre guillemets, comme `'100'`, forment du texte… » | f12 (`docs-python-fr-introduction`) |
| « Par défaut, Python lit ses fichiers en UTF-8, un codage qui accepte… » | f29 (`docs-python-fr-interpreter`) |
| « Tu écris donc les accents français directement dans ton texte. » | déduction directe de f29 |
| « De plus, le guillemet qui ouvre un texte sert aussi à le fermer… » | f27 (`docs-python-lexical`) |
| « Pour écrire une apostrophe sans couper le texte, utilise des guillemets doubles… » | f32 (`think-python-chap01`) |
| « Tu peux passer plusieurs valeurs à `print()` en les séparant par des virgules. » | f16 (`cs50p-lecture-0`) |
| « Par défaut, chaque appel crée un saut de ligne à la fin… » | f22 (`cs50p-lecture-0`) |
| « Python convertit chaque valeur en texte et place une espace entre elles par défaut. » | f7, f18 (`docs-python-fr-functions`) |
| « Un appel vide `print()` affiche donc une ligne vide… » | f7, f18 (`docs-python-fr-functions`) |
| « Les erreurs de syntaxe (`SyntaxError`) viennent de l'écriture du code… » | f33 (`docs-python-fr-errors`) |
| « Parenthèses absentes ou non fermées : depuis Python 3.0, `print()` remplace… » | f45 (`docs-python-whatsnew-30`) |
| « Oublier les parenthèses provoque donc une `SyntaxError`… » | f14, f39 (`think-python-chap01`) |
| « Oublier la parenthèse fermante déclenche aussi une erreur… » | f42 (`cs50p-lecture-0`) |
| « Texte sans guillemets : dans `print(Dakar)`, Python prend `Dakar` pour un nom… » | application de f11 et f37 |
| « Comme ce nom n'est pas défini, il signale une erreur `NameError`… » | f37 (`docs-python-fr-errors`) |
| « Mauvais guillemets : une apostrophe dans `print('L'étal')` referme trop tôt… » | f27 (`docs-python-lexical`) |
| « Des guillemets doubles répétés, comme `print("Bonjour "Fatou"")`, provoquent… » | f43 (`cs50p-lecture-0`) |
| « Utilise des guillemets droits (`'` ou `"`), jamais de guillemets courbes… » | f40, f41 (`think-python-chap01`) |
| « Majuscule à `print` : Python distingue les majuscules des minuscules… » | f38 (`docs-python-lexical`) |
| « Écrire `Print("Bonjour")` utilise un nom inconnu et provoque une `NameError`… » | f37 (`docs-python-fr-errors`) |

### Doutes
- **Ajout de `programme` et `script` à `docs/glossaire.md`** : ces deux termes de catégorie B prévus par la fiche ne figurent pas encore dans `docs/glossaire.md`, que cette tâche ne permet pas de modifier ; ils devront y être ajoutés lors de l'assemblage du module.
- **Mesures automatiques et exécution du code** : la longueur totale de la leçon, la longueur exacte de chaque phrase et la correspondance exacte des sorties des blocs `python` (`sandaga.py` et solution du mini-exercice) restent à vérifier par le pilote.


## Correction 1 — 2026-11-26

### Ouverture d'un outil de contrôle (transparence — règle 11)
- **Fichier ouvert** : `outils/contenu.py`.
- **Motif** : dans le rapport de contrôle, le bloc `sandaga.py` (`lecon.mdx:21`) a échoué avec `sortie-differente` et une « vraie sortie » où chaque lettre accentuée (`É`, `é`) a été remplacée par le caractère de remplacement Unicode `` (`tal de Fatou - March de Sandaga`, `Beignets prpars : 60`), alors que le code ne contient que des appels `print(...)` standard en UTF-8 et que le bloc de la solution (sans accents) a réussi. Il fallait vérifier si la cause venait de `lecon.mdx` ou de l'exécution du sous-processus.
- **Conclusion tirée** : la cause est un bogue de l'outil de contrôle lui-même (`outils/contenu.py`, lignes 236-239). La commande `[sys.executable, "-I", "-c", code]` lance Python en mode isolé (`-I`), ce qui ignore `PYTHONUTF8` et `PYTHONIOENCODING`, sans passer `-X utf8`. Sous Windows, la sortie standard du sous-processus redirigée vers un tube est alors encodée dans la page de code Windows (par exemple `cp1252`), tandis que `subprocess.run(..., encoding="utf-8", errors="replace")` la décode en UTF-8 en remplaçant les octets `0xC9` (`É`) et `0xE9` (`é`) par ``. Aucune adaptation du cours au détecteur n'est faite : le problème doit être corrigé côté pilote/mainteneur (par exemple en ajoutant `"-X", "utf8"` dans l'appel de `outils/contenu.py`, fichier que je n'ai pas le droit de modifier).

### Traitement de chaque défaut du rapport
1. **Bloquant — `sortie-differente` (`lecon.mdx:21`)** :
   - **Cause** : bogue d'encodage sous Windows dans `outils/contenu.py:237` (`python -I -c` sans `-X utf8`, décodé en UTF-8 avec `errors="replace"`), et non une erreur de `sandaga.py` ni de sa sortie attendue.
   - **Changé** : rien.
   - **Choisi de ne pas changer** : je laisse `sandaga.py`, ses accents (`Étal`, `Marché`, `préparés`) et sa sortie attendue intacts dans `lecon.mdx`, et je ne touche pas à `outils/contenu.py`. Modifier l'exemple pour retirer les accents contredirait `plan.yaml` (qui exige un texte avec accents dans l'objectif et dans l'exemple) et la règle 11 (« ne jamais adapter ton travail au détecteur plutôt qu'à la règle »). Modifier `outils/contenu.py` est interdit par la règle 6.
2. **Alertes — `source-inutilisee` (`pep-3105`, `python-devguide-versions`, `python-downloads`)** :
   - **Cause** : ces trois sources ont été collectées à l'étape de recherche pour répondre aux questions 6 et 7 (`sources.yaml`), puis volontairement écartées à l'étape du plan (`plan.yaml` et section « Plan » ci-dessus) car les justifications avancées de la PEP 3105 (`f46`–`f49`) et le cycle de vie détaillé des versions de Python (`f50`–`f61`) sont hors périmètre pour une toute première leçon de débutante centrée sur `print()`.
   - **Changé** : rien.
   - **Choisi de ne pas changer** : je ne cite pas ces sources artificiellement dans `lecon.mdx` (cela ajouterait des faits hors sujet et alourdirait la leçon au-delà d'une seule idée nouvelle), et je ne modifie pas `sources.yaml` (fichier non autorisé en écriture pour cette tâche, règle 6).

### Décisions
- Conserver `lecon.mdx` tel quel, car son contenu, son code, sa sortie attendue et ses renvois sont exacts et conformes à `plan.yaml` et `sources.yaml`.
- Signaler explicitement au pilote et au mainteneur le bogue d'encodage de `outils/contenu.py:237` sous Windows afin qu'il soit corrigé à la source (escalade propre plutôt que contournement).

### Écarté
- **Retirer les accents de `sandaga.py` ou les remplacer par des mots sans accent** : écarté car l'affichage direct des accents en UTF-8 fait explicitement partie de l'objectif et de la description de l'exemple dans `plan.yaml` ; contourner le bogue du détecteur violerait la règle 11.
- **Ajouter `# ne pas exécuter` en tête de `sandaga.py`** : écarté car l'exemple est autonome et exécutable (`executable: true` dans `plan.yaml`), et la syntaxe `#` n'est pas encore enseignée (`notions_prealables: []`).
- **Ajouter `sys.stdout.reconfigure(encoding="utf-8")` dans `sandaga.py`** : écarté car hors niveau (`notions_prealables: []`) et contraire à la règle 11.
- **Recopier la sortie corrompue avec `` dans le bloc `text`** : écarté car fausse et nuisible pour Awa.
- **Corriger `outils/contenu.py` directement** : écarté car strictement interdit par la règle 6.

### Doutes
- **Déblocage du contrôle automatique sous Windows** : tant que `outils/contenu.py:237` ne passe pas `-X utf8` (ou équivalent) au sous-processus Python isolé sous Windows, tout bloc `python` affichant des caractères accentués échouera sur `sortie-differente`. L'intervention du mainteneur ou du pilote sur `outils/contenu.py` est nécessaire pour que ce contrôle passe sans sacrifier les accents français.
- **Ajout de `programme` et `script` à `docs/glossaire.md`** : toujours à effectuer lors de l'assemblage du module (fichier hors périmètre d'écriture de cette tâche).


## Correction 2 — 2026-11-26

### Traitement de chaque défaut du rapport
1. **Bloquant — `sortie-differente` (`lecon.mdx:21`)** :
   - **Cause** : comme relevé en Correction 1, le sous-processus Python isolé lancé par le contrôleur sous Windows produit les accents français dans la page de code système au lieu de l'UTF-8, puis la sortie est décodée en UTF-8 avec remplacement (`tal de Fatou - March de Sandaga`, `Beignets prpars : 60`). Le code de `sandaga.py` et sa sortie attendue en UTF-8 sont exacts.
   - **Changé** : rien sur `sandaga.py` ni sur sa sortie attendue.
   - **Choisi de ne pas changer** : retirer les accents français de `sandaga.py`, ajouter `# ne pas exécuter`, ou recopier une sortie contenant `` irait contre l'objectif de `plan.yaml` (afficher du texte avec accents en UTF-8 dans un exemple exécutable) et contre la règle 11 (ne jamais adapter le cours à un défaut du détecteur). Modifier l'outil de contrôle est interdit par la règle 6. Le correctif relève du pilote/mainteneur.
2. **Bloquant — `correction-vide`** :
   - **Cause** : aucune ligne de `lecon.mdx` n'avait été modifiée lors de la Correction 1.
   - **Changé** : trois précisions réelles de fidélité aux sources et de clarté pour Awa ont été apportées à `lecon.mdx` :
     - suppression de l'incise non sourcée « aux règles strictes » sur la phrase appuyée sur `f6` (`think-python-chap01`), et explication immédiate du rôle de « l'interpréteur Python » dès sa première mention pour éviter tout jargon non défini ;
     - précision de la phrase sur UTF-8 (« adapté aux caractères de la plupart des langues » au lieu de « qui accepte la plupart des langues ») pour coller au fait `f29` (`docs-python-fr-interpreter`) ;
     - suppression de « de Python 2 » dans la phrase appuyée sur `f45` (`docs-python-whatsnew-30`), qui mentionne « l'ancienne instruction `print` » sans nommer « Python 2 » dans la citation extraite.
3. **Alertes — `source-inutilisee` (`pep-3105`, `python-devguide-versions`, `python-downloads`)** :
   - **Cause** : sources extraites pour les questions 6 et 7 puis volontairement laissées hors périmètre dans `plan.yaml` afin de garder une seule idée nouvelle dans cette première leçon.
   - **Changé** : rien.
   - **Choisi de ne pas changer** : ne pas ajouter de faits hors périmètre dans `lecon.mdx`, et ne pas modifier `sources.yaml` (hors fichiers autorisés par cette tâche, règle 6).
4. **Alertes — `doute`, `doute-disparu` et `contournement`** :
   - **Cause** : faux positifs de l'analyse automatique des traces sur la Correction 1, déclenchés par des mots de la réflexion et du compte rendu final portant sur l'anomalie du contrôleur Windows (et non sur un fait de la leçon).
   - **Changé** : aucun `TODO(vérifier)` ajouté à `lecon.mdx`, car aucune affirmation de la leçon ne porte de doute factuel non sourcé.

### Table des affirmations (lignes modifiées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un langage de programmation est un langage formel conçu pour décrire des calculs… » | f6 (`think-python-chap01`) |
| « L'interpréteur Python lit ce texte et le traduit en zéros et en uns… » | f4 (`cs50p-lecture-0`) |
| « Enregistré dans un fichier que cet interpréteur exécute, ce programme s'appelle un script… » | f1 (`docs-python-fr-interpreter`) |
| « Par défaut, Python lit ses fichiers avec le codage UTF-8, adapté aux caractères… » | f29 (`docs-python-fr-interpreter`) |
| « Parenthèses absentes ou non fermées : depuis Python 3.0, la fonction `print()` remplace… » | f45 (`docs-python-whatsnew-30`) |

### Décisions
- Corriger trois petits écarts de formulation dans `lecon.mdx` pour renforcer la stricte fidélité aux citations de `sources.yaml` (`f6`, `f29`, `f45`) et la clarté immédiate du terme « interpréteur ».
- Maintenir intact l'exemple `sandaga.py` avec ses accents français et sa sortie UTF-8 exacte, conformément à `plan.yaml` et aux règles 6 et 11.

### Écarté
- Retirer les accents de `sandaga.py`, désactiver son exécution ou altérer sa sortie attendue pour faire passer le contrôleur Windows (contraire à `plan.yaml` et à la règle 11).
- Ajouter des renvois artificiels vers `pep-3105`, `python-devguide-versions` ou `python-downloads` (hors périmètre de `plan.yaml`).

### Doutes
- Aucun sur l'exactitude des faits affirmés dans `lecon.mdx`. Le blocage `sortie-differente` sur `lecon.mdx:21` vient de l'exécution sans UTF-8 du sous-processus Python du contrôleur sous Windows et nécessite une intervention côté pilote/mainteneur (hors périmètre d'écriture de cette tâche).


## Correction relecture-1 — 2026-11-26

### Traitement de chaque défaut du rapport

1. **Majeur 1 — `print` sans parenthèses** :
   - **Cause** : la formulation précédente affirmait sans condition qu'oublier les parenthèses provoque une `SyntaxError`, alors que `print` seul (sans texte derrière) ne produit ni affichage ni erreur.
   - **Changé** : précisé dans le premier bloc `<Erreur>` que l'erreur `SyntaxError` survient sans parenthèses autour d'un texte (`print "Bonjour"`), et ajouté que `print` seul n'affiche rien et ne produit aucun message (avec la correction `print()` pour une ligne vide).
2. **Majeur 2 — `SyntaxError` ou `NameError`** :
   - **Cause** : l'encadré annonçait uniquement des erreurs de syntaxe, tout en regroupant deux pièges produisant une `NameError`.
   - **Changé** : défini « syntaxe » (les règles d'écriture du langage), présenté explicitement les deux familles (`SyntaxError` et `NameError`) avant les encadrés, et expliqué `NameError` sans parler de variables (« sans guillemets, Python croit que `Dakar` désigne quelque chose qu'il connaît déjà. Comme il ne le trouve pas, il affiche une `NameError` »).
3. **Majeur 3 — Montrer le symptôme** :
   - **Cause** : les pièges étaient réunis dans un `<Attention>` sans montrer à Awa à quoi ressemble un message d'erreur à l'écran.
   - **Changé** : remplacé `<Attention>` par trois composants `<Erreur titre="…">` (Symptôme, Cause, Correction), chacun illustré par un bloc `python` fautif suivi d'un bloc `text` donnant la dernière ligne attendue du message d'erreur (vérifiable par exécution par le pilote), et ajouté un renvoi vers la leçon « Tes premières erreurs » (`erreurs-debutant`).
4. **Majeur 4 — Glossaire** :
   - **Cause** : `appel`, `interpréteur`, `programme` et `script` viennent d'être ajoutés en catégorie B dans `docs/glossaire.md`.
   - **Changé** : introduit les cinq termes de catégorie B avec leur équivalent anglais en italique entre parenthèses à la première apparition : **programme** (*program*), **interpréteur** (*interpreter*), **script** (*script*), **fonction** (*function*) et **appel** (*call*).
5. **Mineur 5 — Définition de « appel »** :
   - **Cause** : le mot « appel » était utilisé sans définition préalable.
   - **Changé** : défini dès la section sur `print("hello, world")` (« Écrire `print(...)`, c'est appeler la fonction : un **appel** (*call*). »).
6. **Mineur 6 — Apostrophe et touche du clavier** :
   - **Cause** : il n'était pas explicite pour une débutante que l'apostrophe et le guillemet simple `'` sont le même caractère.
   - **Changé** : précisé que l'apostrophe et le guillemet simple `'` sont le même caractère (`f32`), sur la même touche du clavier.
7. **Mineur 7 — Codage UTF-8** :
   - **Cause** : le terme « UTF-8 » ajoutait du jargon inutile à Awa dans sa toute première leçon, sans la condition d'affichage de `f30`.
   - **Changé** : retiré « UTF-8 » et indiqué simplement que, par défaut, Python accepte les accents directement dans le texte (`f29`).
8. **Mineur 8 — Paragraphe d'introduction des notions de base** :
   - **Cause** : « langage formel » était abstrait, « traduit en zéros et en uns » était inexact pour CPython, et les définitions de « programme » et « script » portaient des renvois qui ne les définissaient pas.
   - **Changé** : remplacé « langage formel » par « un langage de programmation a des règles strictes, que l'ordinateur peut suivre », remplacé « traduit en zéros et en uns » par « lit ce texte et exécute les ordres un par un » (`f1`), et laissé les définitions de « programme » et « script » comme définitions du cours sans renvoi.
9. **Mineur 9 — `hello, world` et sa sortie** :
   - **Cause** : « la plupart des débutants » affaiblissait « nearly all coders », et la sortie de `print("hello, world")` n'était pas montrée.
   - **Changé** : écrit « un programme célèbre que presque tous les débutants écrivent » (`f5`) et montré le code et sa sortie `hello, world` dans deux blocs `python` et `text`.
10. **Mineur 10 — Ordre des phrases sur `print()` vide** :
    - **Cause** : « Un appel vide `print()` affiche donc une ligne vide » suivait la phrase sur l'espace au lieu de la phrase sur le saut de ligne.
    - **Changé** : déplacé la phrase sur le saut de ligne par défaut juste avant celle sur `print()` vide, afin que le « donc » découle directement de `end='\n'` (`f7`, `f18`).
11. **Mineur 11 — Historique Python 3.0** :
    - **Cause** : la mention de Python 3.0 et de l'ancienne « instruction » `print` était inutile pour Awa et introduisait un mot non défini.
    - **Changé** : supprimé cette mention et retiré le renvoi `[^docs-python-whatsnew-30]` de `lecon.mdx`.
12. **Mineur 12 — Origine des guillemets courbes** :
    - **Cause** : Awa ne savait pas d'où peuvent venir des guillemets courbes.
    - **Changé** : ajouté une phrase pratique précisant qu'ils viennent souvent d'un texte copié depuis un traitement de texte ou une messagerie (sans renvoi vers une source qui ne le dit pas).
13. **Mineur 13 — Espace en fin de texte dans le mini-exercice** :
    - **Cause** : Awa risquait d'écrire `"Beignets vendus : "` avec une espace finale, ce qui produirait deux espaces dans la sortie.
    - **Changé** : ajouté l'avertissement explicite dans la consigne du mini-exercice (« Ne mets pas d'espace à la fin du texte : `print()` ajoute déjà une espace entre les valeurs. »).
14. **Mineur 14 — Rassurer sur l'exercice sur papier** :
    - **Cause** : demander d'écrire du code sur papier pouvait surprendre Awa.
    - **Changé** : ajouté « C'est normal : tu lanceras ton premier programme à la leçon suivante. ».
15. **Mineur 15 — Langue des renvois en bas de page** :
    - **Cause** : la section `print` de `functions.html` (et la section `Text` de `introduction.html`) n'est pas traduite en français sur la version `/fr/3/`.
    - **Changé** : indiqué `(français, section print en anglais)` pour `docs-python-fr-functions` et `(français, section Text en anglais)` pour `docs-python-fr-introduction`.
16. **Mineur 16 — Sources PSF en priorité face à Think Python** :
    - **Cause** : le plan prévoyait de doubler ou remplacer `think-python-chap01` (CC BY-NC-SA) par des sources officielles PSF dès que les pages lues le permettaient.
    - **Changé** : remplacé le renvoi `think-python-chap01` par `docs-python-fr-introduction` (`f26`) pour la règle des guillemets doubles autour d'une apostrophe et pour la correction du bloc `<Erreur>` sur les guillemets, et retiré l'usage de `f6` (remplacé par une définition du cours). `think-python-chap01` n'est conservé que pour les points qu'il est seul à formuler directement dans `sources.yaml` (`f14`/`f39`, `f32`, `f40`/`f41`).

- **Ce qui n'a pas été changé** :
  - L'exemple `sandaga.py` et sa sortie (justes, exécutables, accents conservés suite à la correction du pilote).
  - `sources.yaml` : non modifié (règle 6) ; `docs-python-whatsnew-30` rejoint donc `pep-3105`, `python-devguide-versions` et `python-downloads` parmi les sources collectées en recherche mais écartées du texte final de la leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un langage de programmation a des règles strictes… » | définition du cours (relecture 1, point 8) |
| « Une suite d'ordres écrite dans ce langage forme un programme… » | définition du cours (`docs/glossaire.md`) |
| « L'interpréteur Python lit ce texte et exécute les ordres un par un… » | f1 (`docs-python-fr-interpreter`) et `docs/glossaire.md` |
| « Enregistré dans un fichier, ce programme s'appelle un script… » | définition du cours (`docs/glossaire.md`) |
| « Voici un programme célèbre que presque tous les débutants écrivent… » | f5 (`cs50p-lecture-0`) |
| « Ici, `print` est une action nommée… : une fonction… » | définition du cours (`docs/glossaire.md`) |
| « Écrire `print(...)`, c'est appeler la fonction : un appel… » | définition du cours (`docs/glossaire.md`, relecture 1, point 5) |
| « Les parenthèses `()` sont obligatoires pour appeler une fonction… » | f14 (`think-python-chap01`) |
| « `print()` affiche les valeurs données, sans les guillemets… » | f9, f10 (`docs-python-fr-introduction`) |
| « Python manipule aussi bien du texte que des nombres. » | f11 (`docs-python-fr-introduction`) |
| « Un texte s'écrit entre guillemets simples (`'...'`) ou doubles (`"..."`)… » | f11 (`docs-python-fr-introduction`) |
| « Un nombre s'écrit sans guillemets. » | déduction directe de f11 et f12 |
| « Attention : des chiffres entre guillemets, comme `'100'`, forment du texte… » | f12 (`docs-python-fr-introduction`) |
| « Par défaut, Python accepte les accents directement dans ton texte… » | f29 (`docs-python-fr-interpreter`) |
| « L'apostrophe et le guillemet simple `'` sont le même caractère… » | f32 (`think-python-chap01`) ; précision sur la touche du clavier issue de la relecture 1 (point 6) |
| « Or le guillemet qui ouvre un texte le ferme aussi… » | f27 (`docs-python-lexical`) |
| « Utilise donc des guillemets doubles (`"..."`) pour écrire une apostrophe… » | f26 (`docs-python-fr-introduction`) |
| « Tu peux passer plusieurs valeurs à `print()` en les séparant par des virgules… » | f16 (`cs50p-lecture-0`) |
| « Python convertit chaque valeur en texte et place une espace entre elles par défaut. » | f7, f18 (`docs-python-fr-functions`) |
| « Chaque appel se termine aussi par un saut de ligne par défaut. » | f7, f18 (`docs-python-fr-functions`) |
| « Un appel vide `print()` affiche donc une ligne vide… » | f7, f18 (`docs-python-fr-functions`) |
| « La syntaxe regroupe les règles d'écriture du langage. » | définition du cours (relecture 1, point 2) |
| « Une `SyntaxError` signale une écriture invalide, et une `NameError` un mot inconnu… » | f33, f37 (`docs-python-fr-errors`) |
| « Cause : sans parenthèses autour d'un texte (`print "Bonjour"`), Python affiche une `SyntaxError`… » | f14, f39 (`think-python-chap01`) et code exécuté par le pilote |
| « Oublier la parenthèse fermante déclenche aussi une erreur… » | f42 (`cs50p-lecture-0`) |
| « Écrire `print` seul n'affiche rien, sans aucun message. » | comportement vérifié par exécution en Python 3.13 (relecture 1, point 1) |
| « Cause : l'apostrophe referme trop tôt le texte ouvert par `'`… » | f27 (`docs-python-lexical`) et code exécuté par le pilote |
| « Des guillemets doubles répétés (`print("Bonjour "Fatou"")`) déclenchent aussi une erreur… » | f43 (`cs50p-lecture-0`) |
| « Les guillemets courbes (`“ ”`) et l'accent grave (`` ` ``) sont aussi interdits… » | f40, f41 (`think-python-chap01`) |
| « Ces guillemets courbes viennent souvent d'un texte copié… » | précision pratique (relecture 1, point 12, sans renvoi) |
| « Correction : utilise des guillemets droits (`'` ou `"`), comme `print("L'étal")`… » | f11, f26 (`docs-python-fr-introduction`) |
| « Cause : sans guillemets, Python croit que `Dakar` désigne quelque chose… » | reformulation pédagogique de f37 (relecture 1, point 2) |
| « Comme il ne le trouve pas, il affiche une `NameError`… » | f37 (`docs-python-fr-errors`) et code exécuté par le pilote |
| « Python distingue aussi les majuscules des minuscules… : `Print("Bonjour")` donne la même erreur. » | f38 (`docs-python-lexical`) et f37 (`docs-python-fr-errors`) |

### Décisions
- Regroupement des pièges principaux en trois composants `<Erreur>` (deux `SyntaxError` et une `NameError`), chacun avec un bloc de code fautif et sa sortie attendue, pour montrer concrètement les messages d'erreur tout en gardant la leçon concise.
- Respect strict de la règle de non-répétition des renvois dans un même paragraphe, et distinction nette entre faits sourcés, définitions du cours et remarques pratiques de la relecture.

### Écarté
- **Quatrième composant `<Erreur>` séparé pour `Print("Bonjour")`** : écarté pour éviter de dépasser la longueur cible de la leçon (800 mots) et parce que `Print("Bonjour")` produit la même famille d'erreur (`NameError`) que `print(Dakar)`.
- **Maintien de la mention d'UTF-8 avec la condition `f30`** : écarté au profit de la formulation simple sans jargon, mieux adaptée à une toute première leçon pour Awa.

### Doutes
- **Sortie exacte du bloc `print "Bonjour"` selon la version de Python exécutée par le pilote** : la sortie attendue écrite dans le bloc `text` (`SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`) correspond à Python 3.10+ ; le pilote la vérifiera par exécution et renverra la sortie exacte si elle diffère.
- **Longueur totale mesurée par le pilote** : l'ajout des trois blocs `<Erreur>` et du bloc `hello, world` allonge légèrement la leçon ; la mesure exacte du nombre de mots et de la longueur des phrases revient au pilote.



## Correction 1 (relecture-1) — 2026-11-26

### Traitement de chaque défaut du rapport

1. **Bloquants — `code-en-erreur` (`lecon.mdx:55`, `lecon.mdx:73`, `lecon.mdx:91`)** :
   - **Cause** : les trois blocs `python` placés dans les composants `<Erreur>` contiennent volontairement du code fautif (`print "Bonjour"`, `print('L'étal')` et `print(Dakar)`) pour montrer le symptôme à Awa. Le contrôle automatique les a exécutés — ce qui a permis de vérifier mot pour mot les trois messages d'erreur affichés dans les blocs `text` suivants (`SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`, `SyntaxError: unterminated string literal (detected at line 1)` et `NameError: name 'Dakar' is not defined`) — puis les a rejetés comme bloquants faute de marqueur `# ne pas exécuter : <raison>`.
   - **Changé** : ajouté la ligne `# ne pas exécuter : erreur volontaire (...)` en première ligne de chacun de ces trois blocs `python`, conformément à `docs/format-contenu.md` § 8, au rapport de contrôle et au point 3 de la relecture 1.
2. **Alertes — `source-inutilisee` (`docs-python-whatsnew-30`, `pep-3105`, `python-devguide-versions`, `python-downloads`)** :
   - **Cause** : `pep-3105`, `python-devguide-versions` et `python-downloads` ont été collectées lors de la recherche puis écartées dans `plan.yaml` (hors périmètre pour une première leçon). `docs-python-whatsnew-30` a été retirée du texte suite au point 11 de la relecture 1 (suppression de l'historique de Python 3.0 et de l'ancienne instruction `print`).
   - **Changé** : rien.
   - **Choisi de ne pas changer** : je ne réintroduis pas de faits hors périmètre ni l'historique de Python 3.0 dans `lecon.mdx`, et je ne modifie pas `sources.yaml` (fichier non autorisé en écriture pour cette tâche, règle 6).
3. **Alertes — `action-refusee` (3 appels `read_file` en échec lors de la tentative précédente)** :
   - **Cause** : lors de la session précédente, trois appels `read_file` avaient tenté d'ouvrir des chemins inexistants ou des répertoires dans `audits/` et `pages/`.
   - **Changé** : aucun appel `read_file` sur des chemins devinés ou inexistants dans cette session ; seuls les fichiers existants indiqués dans la consigne ont été lus.

### Décisions
- Marquer uniquement les trois blocs de code volontairement fautifs des composants `<Erreur>` avec `# ne pas exécuter : erreur volontaire (...)`, après avoir constaté dans le rapport d'exécution que les trois messages d'erreur réels retournés par Python correspondent mot pour mot aux trois blocs `text` de `lecon.mdx`.
- Ne modifier aucune autre ligne de `lecon.mdx` afin de préserver intégralement toutes les corrections de la relecture 1 ainsi que les blocs exécutables (`hello, world`, `sandaga.py` et la solution du mini-exercice) déjà validés.

### Écarté
- **Retirer les blocs `python` fautifs des composants `<Erreur>`** : écarté car le point 3 de la relecture 1 demande de montrer concrètement le symptôme (code fautif + message d'erreur) dans des blocs `<Erreur>` et indique explicitement d'utiliser `# ne pas exécuter` pour les blocs d'erreur qui ne doivent pas tourner.
- **Modifier `sources.yaml` pour supprimer les 4 sources non citées** : écarté car interdit par la règle 6 (seuls `lecon.mdx` et `journal.md` sont à écrire dans cette tâche).

### Doutes
- Aucun. Les trois messages d'erreur montrés dans les blocs `<Erreur>` ont été confirmés à l'exécution par le rapport de contrôle précédent, et aucune phrase factuelle de `lecon.mdx` n'a été modifiée.
