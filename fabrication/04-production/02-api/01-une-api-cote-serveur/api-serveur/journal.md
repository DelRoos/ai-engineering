## Recherche — 2026-11-26

### Décisions
- **Périmètre de la leçon `4.2/api-serveur`** : cette première leçon du chapitre 1 pose le modèle mental et pratique d'une API vue du serveur (architecture client-serveur, échange HTTP requête-réponse, écoute sur IP/port `127.0.0.1` vs `0.0.0.0`, séparation serveur ASGI / framework web, serveur Python minimal `http.server` + inspection avec `curl -v`, pannes locales fréquentes). L'installation détaillée et le premier code FastAPI appartiennent à la leçon suivante (`fastapi`), et le détail des routes/méthodes/codes de statut aux leçons `routes`, `concevoir-routes` et `modele-reponse`.
- **Priorité aux sources primaires et au français quand il existe** : 12 pages candidates retenues, composées de 2 normes IETF (RFC 9110 pour la sémantique HTTP actuelle de 2022, RFC 6890 pour les adresses IP spéciales `127.0.0.0/8` et `0.0.0.0/8`), 7 pages de documentation officielle (MDN en français, Python en français et en anglais, ASGI, FastAPI, Uvicorn), 2 chapitres du livre officiel *Everything curl* (par l'auteur de curl) et 1 cours de référence (*Made With ML*, explicitement recommandé dans `docs/programme.md`).
- **Redondance par question** : chacune des 6 questions est couverte par 2 à 4 pages candidates afin qu'aucune question ne reste sans source en cas d'indisponibilité d'une page lors de la lecture par le pilote.
- **Règles de la formation non recherchées** : le choix de FastAPI et Uvicorn pour le module ainsi que les contraintes matérielles d'Awa viennent de `AGENTS.md` et `04-production/02-api/fiche.md` ; aucune question ne porte sur ces choix internes.

### Écarté
- **Forums et sites de questions-réponses** (`stackoverflow.com`, `superuser.com`, `serverfault.com`) : écartés conformément aux règles absolues (forums non vérifiés).
- **Blogs grand public et fermes de contenu** (`medium.com`, `dev.to`, `geeksforgeeks.org`, `tutorialspoint.com`, `studyraid.com`, `scribd.com`, `apxml.com`, `bobcares.com`, `proxyomega.com`, `geonode.com`, `warp.dev`, `webscrapingapi.com`, `baiebrassage.fr`, `digischool.fr`, `datascientist.fr`, `ambient-it.net`, `apidog.com`) : écartés au profit des documentations officielles et des normes.
- **Pages redondantes retenues en réserve** :
  - `https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Client-server_overview` et `https://fastapi.tiangolo.com/fr/deployment/manually/` : écartées pour rester dans la limite de 12 pages, la couverture client-serveur et déploiement étant déjà assurée par MDN HTTP Overview (FR), RFC 9110 et FastAPI `/deployment/manually/` (EN, toujours à jour).
  - `https://peps.python.org/pep-3333/` (spécification WSGI) : écartée pour éviter de dépasser 12 pages, car `asgi.readthedocs.io/en/latest/introduction.html` présente déjà WSGI par contraste avec ASGI.
  - `https://docs.python.org/3/library/exceptions.html` : écartée au profit de `https://docs.python.org/3/library/errno.html`, qui couvre à la fois `EADDRINUSE` et `ECONNREFUSED` sur une seule page.
  - `https://pypi.org/project/fastapi/` et `https://pypi.org/project/uvicorn/` : écartées de cette leçon d'introduction côté serveur, les commandes d'installation et versions précises de FastAPI relevant surtout de la leçon suivante (`fastapi`).
  - `https://www.uvicorn.org/settings/` : écartée au profit de `https://www.uvicorn.dev/settings/`, `uvicorn.dev` étant l'URL officielle indiquée sur la fiche PyPI d'Uvicorn et dans `fiche.md`.

### Doutes
- **URL exacte d'Uvicorn (`www.uvicorn.dev` vs `uvicorn.dev`)** : les résultats de recherche ont affiché `https://uvicorn.dev` sur PyPI et `https://www.uvicorn.dev/settings/` (ainsi que `https://www.uvicorn.org/settings/`) pour la page de référence des paramètres. À vérifier lors de la récupération par le pilote que `https://www.uvicorn.dev/settings/` répond sans erreur (sinon basculer sur `https://uvicorn.dev/settings/` ou `https://www.uvicorn.org/settings/`).
- **Redirection éventuelle sur MDN** : `https://developer.mozilla.org/fr/docs/Web/HTTP/Overview` peut rediriger vers `/fr/docs/Web/HTTP/Guides/Overview` suite à la réorganisation de MDN ; à vérifier à la lecture par le pilote.
- **Accessibilité et contenu de `madewithml.com/courses/mlops/serving/`** : cette page est la seule candidate couvrant spécifiquement le découplage client-serveur appliqué au service d'un modèle de machine learning (la partie générale client-serveur de la question 1 ayant 3 sources). Si elle est illisible ou trop orientée Ray Serve plutôt que API HTTP simple, il faudra ajouter une seconde source dédiée à l'architecture d'API pour modèles de ML lors d'une passe complémentaire.
- **Port `8000` et erreur `EADDRINUSE` côté Windows (`WinError 10048`)** : `docs.python.org/3/library/errno.html` documente `EADDRINUSE` au niveau POSIX/Python ; à vérifier lors de l'extraction si les messages exacts sous Windows/Linux sont tous présents dans les pages lues.


## Extraction — 2026-11-26

### Décisions
- **Extraction de 47 faits vérifiables depuis les 11 pages effectivement lues** : chaque fait est adossé à une citation copiée mot pour mot depuis le fichier `.txt` correspondant dans `pages/`.
- **Question 5 signalée dans `questions_sans_source: [5]` et complétée dans `candidats.yaml`** : la partie `http.server` est entièrement sourcée par `docs.python.org/fr/3/library/http.server.html`, mais la page `https://everything.curl.dev/cmdline/verbose.html` a renvoyé une erreur HTTP 404 lors de la lecture par le pilote. Aucune des 11 pages lues ne documentant l'option `curl -v` ni les préfixes `*`, `>`, `<`, deux nouvelles pages candidates officielles (`https://curl.se/docs/manpage.html` et `https://everything.curl.dev/usingcurl/verbose`) ont été ajoutées dans `candidats.yaml` pour un complément de lecture au tour suivant.
- **Complément utile aussi pour la question 6** : dans le texte extrait de `everything.curl.dev/cmdline/exitcode.html`, la numérotation HTML de la liste ordonnée des codes de sortie a été supprimée, de sorte que le chiffre `7` n'apparaît pas littéralement devant « Failed to connect to host. ». La page ajoutée `https://curl.se/docs/manpage.html` couvre aussi la section `EXIT CODES` numérotée.
- **Contraste utile mis en évidence entre `http.server` et `uvicorn`** : ce n'est pas une contradiction mais une différence de valeur par défaut importante pour la leçon : `python -m http.server` écoute par défaut sur toutes les interfaces (`--bind 127.0.0.1` pour restreindre à `localhost`), alors qu'`uvicorn` écoute par défaut sur `127.0.0.1` (`--host 0.0.0.0` pour ouvrir au réseau local).
- **Licences et dates** : renseignées strictement d'après ce qui figure dans le texte extrait de chaque page (`inconnue` lorsque la page n'affiche ni date ni licence explicite).

### Écarté
- **`https://everything.curl.dev/cmdline/verbose.html`** : exclue de `sources.yaml` car non lue par le pilote (HTTP 404).
- **Affirmation simplifiée de MDN sur les corps de requête** : `mdn-http-messages` écrit « Seules les requêtes PATCH, POST et PUT possèdent un corps », ce qui est plus restrictif que la norme RFC 9110. On a préféré extraire la formulation générale de la même page (un corps optionnel contenant les données associées, par exemple des données `POST` dans une requête ou une ressource dans une réponse).
- **Détails avancés hors périmètre de la leçon** : les sections détaillées de RFC 9110 sur le cache, les requêtes par plages (`206 Partial Content`), TLS/certificats ou les pseudo-en-têtes HTTP/2 de MDN, ainsi que les options TLS/proxies/workers d'Uvicorn et le déploiement distribué Ray Serve de Made With ML ont été écartés car hors sujet pour cette première leçon d'introduction.

### Doutes
- **Question 5 — option `curl -v` non encore sourcée** : en attente de lecture par le pilote de `https://curl.se/docs/manpage.html` et `https://everything.curl.dev/usingcurl/verbose` ajoutées à `candidats.yaml`.
- **Question 6 — numéro explicite `7` du code de sortie `curl`** : `everything.curl.dev/cmdline/exitcode.html` décrit l'erreur « Failed to connect to host. » sans le chiffre `7` en texte brut (liste HTML numérotée). La lecture de `https://curl.se/docs/manpage.html` permettra de vérifier et citer littéralement le code `7`.
- **Question 1 — comparaison explicite modèle sur API serveur vs modèle embarqué sur appareil client** : les pages lues (`RFC 9110` et `madewithml.com/courses/mlops/serving/`) prouvent bien le découplage client-serveur, le masquage d'implémentation, l'évolution indépendante, l'inférence en ligne temps réel et la séparation entre logique métier et modèle ML, mais aucune ne compare explicitement l'exécution sur smartphone/client (taille du modèle, RAM, mise à jour centralisée) avec une API serveur. À garder en tête lors du plan et de la rédaction pour ne pas affirmer de chiffre ou de contrainte sans source.
- **Question 6 — codes d'erreur spécifiques à Windows (`WinError`)** : `docs.python.org/3/library/errno.html` documente les symboles POSIX (`EADDRINUSE`, `ECONNREFUSED`) et l'exception Python (`ConnectionRefusedError`), mais pas les numéros d'erreur Windows (`WinError 10048`, `WinError 10061`). La leçon devra s'en tenir aux symboles et messages prouvés par la documentation Python.


## Correction 1 — 2026-11-26

### Décisions
- **Bloquant `question-sans-fait` (question 5) résolu** : cause — au tour précédent, `https://everything.curl.dev/cmdline/verbose.html` avait renvoyé HTTP 404 et la question 5 avait été laissée dans `questions_sans_source: [5]` en attendant la lecture des deux remplaçantes ajoutées. Action — lecture complète des fichiers `pages/3281a40551c85894.txt` (`https://everything.curl.dev/usingcurl/verbose`) et des sections pertinentes de `pages/4fd6c516ff8c9e50.txt` (`https://curl.se/docs/manpage.html`), ajout des sources `curl-manpage` et `everything-curl-verbose` dans `sources.yaml`, extraction des faits `f48` à `f53` pour la question 5 (`curl -v`, préfixes `>`, `<`, `}`, `{`, `*`, ligne de connexion IP/port, fin des en-têtes, sortie par défaut sur `stdout`, précaution sur les secrets) et passage de `questions_sans_source` à `[]`.
- **Complément sur la question 6 (code de sortie `7` de `curl`)** : ajout du fait `f54` depuis `curl-manpage` prouvant littéralement l'association entre le code de sortie numérique `7` et le message `Failed to connect to host.`, ce qui lève le doute précédent sur la numérotation perdue dans `everything.curl.dev/cmdline/exitcode.html`.
- **Alerte `page-illisible` (`https://everything.curl.dev/cmdline/verbose.html`) résolue** : cause — l'URL morte (HTTP 404) figurait encore dans `candidats.yaml` alors que ses deux remplaçantes officielles avaient déjà été ajoutées et lues. Action — retrait de `https://everything.curl.dev/cmdline/verbose.html` dans `candidats.yaml`, qui ne contient plus que les 13 pages effectivement lues.
- **Ce qui n'a pas été modifié** : les 11 sources et les 47 faits (`f1` à `f47`) déjà validés au tour précédent n'ont pas été modifiés car aucun contrôle n'y a relevé d'erreur.

### Écarté
- **Citation de `{ [1270 bytes data]` dans `everything-curl-verbose`** : écartée pour éviter toute confusion, car cet affichage dans l'exemple du livre résulte de la redirection vers un fichier avec `-o saved`, alors que sans `-o`, `curl` écrit le corps sur `stdout` (fait `f50` sourcé depuis `curl-manpage`).
- **Options de trace avancées de `curl` (`-vv`, `-vvv`, `--trace`, `--trace-ascii`, `--trace-config`)** : écartées car hors périmètre d'une première leçon d'introduction côté serveur.

### Doutes
- **Question 1 — comparaison explicite modèle derrière API serveur vs modèle embarqué sur smartphone** : les sources lues prouvent le découplage client-serveur, l'interface uniforme, l'évolution indépendante, l'inférence en ligne temps réel et la séparation entre logique métier et modèle ML, mais ne chiffrent pas les contraintes d'un modèle embarqué sur téléphone. Au plan et à la rédaction, s'en tenir aux faits sourcés et aux contraintes matérielles de la formation (`AGENTS.md`).
- **Question 6 — numéros d'erreur Windows (`WinError`)** : non documentés dans `docs.python.org/3/library/errno.html` ; la leçon s'en tiendra aux symboles Python/POSIX (`EADDRINUSE`, `ECONNREFUSED`, `ConnectionRefusedError`) et au code de sortie `7` de `curl`.


## Plan — 2026-11-26

### Décisions
- **Centrage sur une seule idée nouvelle** : le plan unifie la leçon autour du basculement de point de vue vers le côté serveur — un programme en écoute sur une adresse IP et un port TCP qui reçoit des requêtes HTTP sans état et renvoie des réponses HTTP structurées, en découplant le modèle et sa logique métier des applications clientes. Pour rester fidèle à ce cœur et ne pas empiéter sur la leçon suivante (`fastapi`), la séparation entre serveur ASGI (Uvicorn) et framework web (FastAPI) est présentée brièvement comme transition (`f30`, `f31`), sans détailler encore la syntaxe FastAPI/Uvicorn ni les mécanismes internes d'ASGI/WSGI.
- **Choix de l'exemple (`bash`, `executable: false`)** : plutôt que d'inventer un serveur Python complet à partir d'API absentes de `sources.yaml` (`BaseHTTPRequestHandler`, `threading`, `urllib.request`), l'exemple s'appuie directement sur les commandes sourcées : `python -m http.server --bind 127.0.0.1 8000` (`f39`–`f41`) dans un premier terminal et `curl -v http://127.0.0.1:8000/diagnostic.json` (`f44`, `f48`–`f53`) dans un second, sur un fichier JSON fictif ancré dans le fil rouge de la coopérative de Kisangani. Le champ `executable` est mis à `false` car le serveur bloque le premier terminal et l'échange se joue à deux terminaux.
- **Mini-exercice aligné strictement sur les sources** : la partie 1 reprend la forme `POST` + `201 Created` (`f10`, `f11`, `f15`, `f18`) afin de ne citer aucun code ou texte de statut non sourcé ; la partie 2 fait diagnostiquer un échec de connexion `curl` code `7` dû à l'écoute sur `127.0.0.1` (`f25`, `f27`, `f29`, `f45`, `f54`).
- **Vocabulaire conforme à `docs/glossaire.md`** : retenu exactement 3 termes nouveaux déjà présents dans `docs/glossaire.md` pour le module `4.2` (`backend`, `frontend`, `framework`, tous en catégorie A), et `notions_prealables: []` puisqu'il s'agit de la première leçon du module.
- **Vérification stricte des citations avant planification** : dans `f16`, la citation de `mdn-http-messages` ne prouve que les en-têtes `Server` et `Date` (et non `Content-Type`) ; l'explication du plan s'en tient donc à `Server` et `Date` pour ce fait.

### Écarté
- **Comparaison détaillée ASGI vs WSGI et structure interne `(scope, receive, send)` (`f35`, `f36`, `f37`, `f38`)** : écartée de cette première leçon car cela introduirait une seconde notion complète (modèle asynchrone, connexions longues, WebSockets) qui relève des chapitres 5 (`async`, `websockets`) et 6 (`lancer-production`) et risquerait d'alourdir une notion d'introduction.
- **Syntaxe de lancement d'Uvicorn (`uvicorn main:app`, format `<module>:<attribute>`, option `--reload`) (`f32`, `f33`, `f34`)** : écartée de cette leçon car Awa n'a pas encore écrit d'application `FastAPI()` ; ces points appartiennent directement à la leçon suivante (`4.2/fastapi`).
- **Exemple Python auto-exécutable (`HTTPServer` + client Python dans un seul script)** : écarté car il exigerait d'utiliser des classes et modules non présents dans `sources.yaml` (`BaseHTTPRequestHandler`, `threading`, `urllib.request`) et éloignerait Awa de ce qu'elle utilisera réellement dès la leçon suivante (FastAPI).

### Doutes
- **Densité de la notion (deux facettes liées)** : « Une API vue du serveur » combine la structure d'un échange HTTP sans état (requête/réponse, classes de codes `1xx`–`5xx`) et l'écoute réseau du programme serveur (IP/port, `127.0.0.1` vs `0.0.0.0`, contraste `http.server` / Uvicorn). Ces deux facettes forment ensemble le modèle mental du côté serveur, mais il faudra veiller à la rédaction à rester concis pour ne pas dépasser la longueur cible d'une notion et ne pas diluer l'idée clé.
- **Sortie exacte de `curl -v` selon la machine** : les lignes exactes affichées par `curl -v` face à `python -m http.server` (en-tête `Server: SimpleHTTP/... Python/...`, date, détails de version `curl`) varient selon la version de Python et de `curl` installée. À la rédaction, il faudra présenter une sortie représentative cohérente avec `f48`–`f53` ou la faire vérifier par le pilote, sans inventer de numéro de version.
- **Termes techniques présents dans les sources mais absents de `docs/glossaire.md`** : `ASGI`, `localhost` et `socket` apparaissent dans les faits utilisés ; ils seront expliqués en français simple dans le texte (sans dépasser la limite de 3 termes nouveaux), et un ajout ultérieur à `docs/glossaire.md` pourra être envisagé.
- **Limites matérielles des modèles embarqués sur smartphone et codes `WinError` Windows** : déjà relevés à l'extraction et confirmés au plan — aucune affirmation chiffrée sur l'exécution sur téléphone ni aucun numéro `WinError` n'est introduit faute de source dans `sources.yaml`.


## Rédaction — 2026-11-26

### Décisions
- **Suivi fidèle du plan (`plan.yaml`) et du fil rouge de Kisangani** : la leçon part du besoin de la coopérative de Bienvenu (diagnostiquer une feuille de manioc avec le modèle du projet 2) pour introduire la bascule côté serveur, l'analogie du guichet de mairie, l'anatomie requête/réponse HTTP, l'écoute sur IP et port (`127.0.0.1` vs `0.0.0.0`), la séparation serveur ASGI / framework, l'exemple `http.server` + `curl -v`, les erreurs de connexion courantes avec leur action corrective, l'encadré `<Attention>` de sécurité et le `<MiniExercice>`.
- **Trois termes anglais nouveaux conformes à `docs/glossaire.md`** : **frontend**, **backend** et **framework** (catégorie A), définis en français simple à leur première apparition. Les autres notions techniques utiles (`inférence`, `*socket*`, `adresse IP`, `port TCP`, `ASGI`, `stdout`, `liens symboliques`) sont glosées immédiatement entre parenthèses pour ne laisser aucun jargon non défini.
- **Sourcing strict phrase par phrase** : chaque fait vérifiable porte le renvoi exact de la source qui le prouve dans `sources.yaml`, sans répétition d'un même renvoi dans un même paragraphe et en conservant les nuances des sources (« En HTTP classique », « En cas d'erreur client, ce corps explique souvent la cause »).
- **Sortie `curl -v` présentée comme extrait simplifié** : après relecture de `pages/3281a40551c85894.txt` (`everything-curl-verbose`), le bloc `text` illustre la structure exacte des préfixes `*`, `>`, `<`, ligne vide et corps sur `stdout` en marquant `HTTP/1.x`, `Server: ...` et `Date: ...` afin de ne pas inventer de numéro de version ou d'horodatage dépendant de la machine.
- **Formulation concise** : phrases courtes et paragraphes resserrés pour couvrir les six points du plan dans la limite de longueur d'une notion sans style télégraphique.

### Écarté
- **Source `asgi-intro` (`f35`–`f38`)** : non citée dans `lecon.mdx` car le plan écartait déjà la comparaison détaillée ASGI/WSGI et les détails internes `(scope, receive, send)` au profit des chapitres ultérieurs.
- **Citation de `mdn-http-messages` sur la commande `curl -v`** : `f44` cite `curl` en général mais pas l'option `-v` ; le renvoi sur `curl -v` pointe donc vers `everything-curl-verbose` (`f51`) et `curl-manpage` (`f48`), qui documentent littéralement `-v`.
- **Exemples chiffrés sur l'exécution d'un modèle embarqué sur smartphone et codes `WinError`** : écartés faute de source dans `sources.yaml`, comme acté lors de l'extraction et du plan.

### Doutes
- **Marge par rapport à la limite de longueur** : la notion couvre à la fois l'échange HTTP (requête, réponse, classes de codes), l'écoute réseau (`127.0.0.1` vs `0.0.0.0`, serveur ASGI vs framework), un exemple à deux terminaux, trois erreurs fréquentes et un mini-exercice en deux parties. Le pilote vérifiera si la longueur mesurée reste bien sous le plafond et si un découpage s'impose.
- **Sortie illustrative `HTTP/1.x` de `curl -v`** : pour éviter d'affirmer de mémoire la version HTTP précise renvoyée par `python -m http.server` (absente de `sources.yaml`), l'extrait simplifié affiche `HTTP/1.x`, `Server: ...` et `Date: ...`. À confirmer lors de la relecture si cet extrait simplifié convient ou s'il faut capturer la sortie réelle du pilote.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « À Kisangani, l'application mobile de la coopérative de Bienvenu… » | règle de la formation (fil rouge de la fiche) |
| « L'application mobile est le frontend (interface utilisateur)… » | règle de la formation (`docs/glossaire.md`) |
| « En HTTP classique, le client lance toujours la requête… » | f1, f2 |
| « Ce client peut être un navigateur, une application mobile… » | f4 |
| « HTTP est sans état : deux requêtes successives… » | f5 |
| « Chaque requête se comprend isolément, indépendamment… » | f6 |
| « HTTP masque ton code interne derrière une interface uniforme… » | f7 |
| « Tu sers ton modèle en inférence (prédiction) en ligne… » | f8, f9 |
| « En HTTP/1.x, une requête débute par la méthode… » | f10 |
| « GET demande une ressource ; POST envoie des données… » | f11 |
| « Suivent des en-têtes Nom: valeur insensibles aux majuscules… » | f12, f13, f14 |
| « Une réponse commence par la ligne d'état… » | f15 |
| « Elle ajoute des en-têtes (Server, Date), une ligne vide… » | f13, f14, f16 |
| « En cas d'erreur client, ce corps explique souvent la cause. » | f17 |
| « Méthodes, en-têtes et codes gardent leur sens… » | f19 |
| « Le premier chiffre du code donne sa classe… / 4xx signale… » | f18 |
| « Le mot « serveur » désigne aussi bien la machine… » | f20 |
| « Un serveur HTTP Python ouvre un socket… » | f24 |
| « Il écoute sur une adresse IP… / Par défaut, http utilise le port 80… » | f21, f22, f23 |
| « 127.0.0.1 (bloc 127.0.0.0/8, boucle locale)… / Le bloc 0.0.0.0/8… » | f25, f26 |
| « Écouter sur 0.0.0.0 utilise toutes les adresses IP… » | f29 |
| « Par défaut, Uvicorn écoute sur 127.0.0.1 (port 8000)… » | f27, f28 |
| « En Python, un programme serveur ASGI… / Un framework… » | f30, f31 |
| « Par défaut, http.server écoute partout (port 8000)… » | f39, f40, f41 |
| « Dans un second terminal, observe les en-têtes avec curl -v… » | f51 |
| « `>` marque les en-têtes envoyés, `<` ceux reçus… » | f48, f50 |
| « `* Connected to` montre l'IP et le port ; la ligne `<` vide… » | f52, f53 |
| « Connexion refusée (curl code 7 : Failed to connect to host.) » | f54 |
| « vérifie l'hôte, le port, le protocole ou un pare-feu. » | f45 |
| « En Python, cela lève ECONNREFUSED (ConnectionRefusedError). » | f47 |
| « Vérifie que le serveur tourne. » | déduction pratique |
| « Port déjà utilisé (EADDRINUSE) » | f46 |
| « arrête l'autre programme ou passe un autre port à http.server. » | f40 |
| « Injoignable depuis un téléphone : 127.0.0.1 limite l'accès… » | f27 |
| « Évite http.server en production : ses contrôles sont basiques… » | f42, f43 |
| « Relis toute sortie curl -v avant partage… » | f49 |
| « Solution 1 : POST envoie des données… 201 est de classe 2xx… » | f10, f11, f13, f15, f18, f48, f53 |
| « Solution 2 : 127.0.0.1 (boucle locale) reste interne… 0.0.0.0… » | f25, f27, f29, f45, f54 |


## Correction relecture-1 — 2026-11-26

### Décisions

Traitement des 12 défauts majeurs et 6 défauts mineurs du rapport de relecture 1 (Awa + relecteur expert) :

1. **Sortie `curl -v` réelle (majeur 1)** — Cause : l'extrait simplifié `HTTP/1.x` / `Server: ...` ne correspondait pas à la sortie réelle et n'expliquait pas `HTTP/1.0`, les lignes `*` ni `Content-type`. Action : remplacement par la sortie réelle exécutée par le relecteur (avec mention que versions et dates varient), explication que les lignes `*` sont des infos de `curl` (pas du HTTP, `f48`), ajout de `f55` (`http.server` répond en `HTTP/1.0` par défaut) et `f56` (`Content-type: application/json` indique le format JSON du corps).
2. **Dossier courant et `cd` (majeur 2)** — Cause : l'exemple ne disait pas d'entrer dans le dossier de `diagnostic.json` avant de lancer `http.server`. Action : ajout d'un dossier `test-api`, de l'étape `cd test-api`, et précision que `/diagnostic.json` désigne le fichier du dossier courant (`f39`, `f57`).
3. **Terminal du serveur, `Ctrl+C` et Ubuntu WSL (majeur 3)** — Cause : Awa ne savait pas que le terminal 1 reste occupé, ni comment l'arrêter, ni qu'il faut utiliser Ubuntu (WSL) et non PowerShell. Action : précision du terminal Ubuntu (WSL) au début de l'exemple (dans PowerShell `curl` est un autre programme), ajout de la ligne de journal réelle du terminal 1, et consigne d'arrêt avec `Ctrl+C` (rappelée aussi dans `EADDRINUSE`).
4. **Suppression de `0.0.0.0/8` (majeur 4)** — Cause : la phrase sur `0.0.0.0/8` (RFC 6890) renvoyait à un autre sens et contredisait la phrase suivante. Action : suppression de cette phrase ; formulation claire : `127.0.0.1` (`localhost`) = interne au PC (`f25`, `f41`), écouter sur `0.0.0.0` = écouter sur toutes les adresses IP de la machine (`f29`), adresse d'écoute qu'on n'appelle jamais.
5. **Téléphone : adresse d'écoute vs adresse à appeler et navigateur (majeur 5)** — Cause : confusion entre `0.0.0.0` et l'IP du PC, et mention irréaliste de `curl` sur téléphone. Action : distinction explicite entre adresse d'écoute (`0.0.0.0`) et adresse à appeler (IP locale du PC, ex. `192.168.x.y`) dans le navigateur du téléphone sur le même réseau ; ajout de `TODO(vérifier): commande pour trouver l'IP locale du PC` (aucune page lue ne la couvre) ; reformulation de la question 2 et de sa solution.
6. **Limite réseau de WSL2 (majeur 6)** — Cause : sous WSL2, un serveur n'est pas joignable par défaut depuis le réseau local même sur `0.0.0.0`. Action : ajout de cette limite dans la section erreurs avec `TODO(vérifier): réglage réseau de WSL2` et consigne claire en attendant (tester depuis son PC).
7. **Sécurité de `0.0.0.0` et équivalence `--bind` / `--host` (majeur 7)** — Cause : `<Attention>` ne prévenait pas contre l'ouverture de `0.0.0.0` sur un réseau partagé, et la section erreurs ne mentionnait que `--host` d'Uvicorn sans `--bind` de `http.server`. Action : ajout dans `<Attention>` du risque sur un réseau partagé (cybercafé, campus) et consigne de n'ouvrir `0.0.0.0` que sur un réseau de confiance, le temps du test ; ajout de `--bind 0.0.0.0` (`http.server`) à côté de `--host 0.0.0.0` (Uvicorn, leçon suivante).
8. **Ordre ASGI → Uvicorn → FastAPI (majeur 8)** — Cause : Uvicorn était cité avant d'être défini et ASGI n'était pas relié à `asgi-intro`. Action : définition d'abord d'ASGI comme contrat serveur/framework (`f35`, `f38`, source `asgi-intro`), puis Uvicorn (`f27`, `f28`, `f33`), puis FastAPI (`f30`, `f31`).
9. **Définition exacte de *socket*, retrait de TCP et glose de gestionnaire (majeur 9)** — Cause : « interface réseau » était faux pour *socket*, et « TCP » / « gestionnaire » n'étaient pas expliqués. Action : *socket* glosé comme « un point de connexion ouvert par le programme » (`f24`), gestionnaire glosé en demi-phrase (« le code qui la traite »), et retrait du terme « TCP » pour alléger.
10. **Focus sur ce que fait le serveur (majeur 10)** — Cause : la leçon réexpliquait longuement requêtes/réponses/codes déjà vus au module 0.5. Action : rappel en une phrase du module 0.5, et description étape par étape du travail du serveur : ouvrir un *socket* et écouter (`f21`, `f24`), accepter et lire la requête (`f3`), la confier au gestionnaire (`f24`, `f58`), construire la réponse (`f12`–`f15`).
11. **Pourquoi un serveur + compromis + retrait d'« inférence en ligne » (majeur 11)** — Cause : absence de lien avec le projet 2 hors ligne et terme « inférence en ligne » isolé. Action : contraste explicite avec le modèle hors ligne du projet 2 (changer le modèle sans modifier l'application `f7`, ajuster un seuil de confiance côté serveur sans réentraîner `f9`, `f60`), ajout du compromis (besoin d'une connexion réseau), retrait d'« inférence en ligne ».
12. **Exactitude en-têtes, `ConnectionRefusedError` et message `curl` (majeur 12)** — Cause : l'insensibilité à la casse portait sur tout l'en-tête au lieu du seul nom (`f12`), le message réel de `curl` différait de la description de la page man, et `ConnectionRefusedError` est souvent emballée par la bibliothèque cliente. Action : précision « seul le **nom** ignore les majuscules » (`f12`), affichage du vrai message `curl: (7) Failed to connect to 127.0.0.1 port 8001 ...: Could not connect to server`, et précision que Python traduit `ECONNREFUSED` en `ConnectionRefusedError` (`f47`), souvent emballée par la bibliothèque cliente (comme `requests`).
13. **Mineurs 13 à 18** : définition de `localhost` = `127.0.0.1` et remplacement de « écoute partout » par « sur toutes les adresses IP de la machine » (13) ; retrait de « (raccourcis) » et explication de la conséquence des liens symboliques (`f43`) (14) ; ajout de la nuance cookies/sessions (`f59`) (15) ; retrait de HTTP/2 et HTTP/3 et précision du sens de `201 Created` (« ressource créée », `f61`) (16) ; découpage de toutes les phrases pour rester sous 20 mots (17) ; mise à jour des licences dans `sources.yaml` (FastAPI MIT, Uvicorn BSD-3-Clause, MDN CC BY-SA 2.5) et ajout des faits `f55` à `f61` extraits des pages déjà lues (18).

### Écarté

- **Affichage du message `OSError: [Errno 98] Address already in use`** : non affiché car le relecteur précise qu'il s'agit d'une déduction non exécutée (optionnelle : « si tu le montres ») ; le symbole sourcé `EADDRINUSE` (`f46`) et la cause concrète (serveur précédent non arrêté par `Ctrl+C`) suffisent à débloquer Awa sans ajouter un `TODO(vérifier)` évitable.
- **Nom exact `requests.exceptions.ConnectionError`** : formulé de façon générale (« souvent emballée par la bibliothèque cliente (comme `requests`) ») pour éviter d'affirmer un nom de classe précis absent des pages lues dans `pages/`.
- **Ligne `Last-Modified` dans l'extrait `curl -v`** : omise pour garder l'extrait compact tout en conservant la sortie réelle exécutée (`Date`, `Content-type`, `Content-Length` et corps JSON).

### Doutes

- **Commande pour trouver l'IP locale du PC** : aucune page lue dans `pages/` ne la documente ; signalé dans la leçon par `TODO(vérifier): commande pour trouver l'IP locale du PC`.
- **Réglage réseau de WSL2** : la page Microsoft correspondante n'a pas été lue ; signalé dans la leçon par `TODO(vérifier): réglage réseau de WSL2` avec une solution immédiate (tester depuis son PC).
- **Comportement de `curl` dans PowerShell et arrêt par `Ctrl+C` de `http.server`** : repris des indications du relecteur et de l'exécution réelle (non présents littéralement dans les pages lues de `pages/`, même si `Ctrl+C` figure dans la sortie Uvicorn de `fastapi-run-server`).

### Table des affirmations (après relecture 1)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « À Kisangani, l'application de la coopérative… / Au projet 2… » | règle de la formation (fil rouge de la fiche) |
| « Derrière une API, HTTP masque ton code : tu changes le modèle… » | f7 |
| « Tu ajustes aussi un seuil de confiance côté serveur sans réentraîner. » | f9, f60 |
| « Le compromis : il faut une connexion réseau. » | déduction logique |
| « L'application est le frontend… ton serveur le backend… » | règle de la formation (`docs/glossaire.md`) |
| « En HTTP classique, le client lance la requête et le serveur répond. » | f1, f2 |
| « Ce client peut être un navigateur, une application mobile… » | f4 |
| « HTTP est sans état : deux requêtes successives… / Des cookies… » | f5, f59 |
| « Chaque requête se comprend isolément. » | f6 |
| « Au module 0.5, tu as vu requêtes (GET, POST), réponses et codes… » | f10, f11, f15, f18 |
| « Le mot « serveur » désigne la machine ou le programme. » | f20 |
| « Le programme ouvre un socket (un point de connexion…) » | f24 |
| « Il écoute sur une adresse IP et un port : 80 par défaut… » | f21, f22, f23 |
| « Le serveur accepte chaque connexion et lit la requête. » | f3 |
| « Il la confie à un gestionnaire…, qui analyse requête et en-têtes. » | f24, f58 |
| « Il construit la réponse… / Dans un en-tête Nom: valeur, seul le nom… » | f12, f13, f14, f15 |
| « 127.0.0.1 (localhost, boucle locale) reste interne à ton PC. » | f25, f41 |
| « Écouter sur 0.0.0.0 utilise toutes les adresses IP de la machine. » | f29 |
| « C'est une adresse d'écoute : on n'appelle jamais 0.0.0.0. » | indication du relecteur / déduction (f27, f29) |
| « En Python, ASGI fixe le contrat… / On change ainsi de serveur… » | f35, f38 |
| « Uvicorn est un serveur conforme à ASGI ; il écoute par défaut… » | f27, f28, f33 |
| « FastAPI est le framework… qui suit cette norme. » | f30, f31 |
| « Sous Windows, utilise le terminal Ubuntu (WSL) : dans PowerShell… » | indication du relecteur (environnement WSL de la formation) |
| « Par défaut, http.server sert le dossier courant… / limite-le à 127.0.0.1… » | f39, f40, f41 |
| « Ce terminal 1 reste occupé. » | exécution réelle / indication du relecteur |
| « Dans un terminal 2, appelle /diagnostic.json… avec curl -v » | f51, f57 |
| « Sortie réelle observée… » | sortie réelle exécutée par le relecteur (26 nov. 2026) |
| « Les lignes `*` sont des informations de curl… `>`… `<`… `stdout`… » | f48, f50 |
| « `* Connected to` montre IP et port ; la ligne `<` vide… » | f52, f53 |
| « Par défaut, http.server répond en HTTP/1.0… » | f55 |
| « Content-type: application/json indique le format JSON du corps. » | f56 |
| « Le terminal 1 journalise chaque appel (arrête ensuite avec Ctrl+C) » | sortie réelle exécutée par le relecteur + indication du relecteur |
| « Connexion refusée (curl code 7). » | f54 |
| « curl affiche curl: (7) Failed to connect… » | sortie réelle exécutée par le relecteur (26 nov. 2026) |
| « Vérifie que le serveur tourne, l'hôte, le port ou un pare-feu. » | f45 |
| « Python traduit ECONNREFUSED en ConnectionRefusedError, souvent emballée… » | f47 + indication du relecteur (`requests`) |
| « Port déjà utilisé (EADDRINUSE) : arrête le serveur précédent avec Ctrl+C… » | f46, f40 + indication du relecteur (`Ctrl+C`) |
| « Injoignable depuis un téléphone : distingue l'adresse d'écoute… » | indication du relecteur + f27, f41 |
| « Utilise --bind 0.0.0.0 avec http.server, ou --host 0.0.0.0 avec Uvicorn » | f41, f27 |
| « Comment trouver cette IP : TODO(vérifier)… » | `TODO(vérifier)` (absent des pages lues) |
| « Limite WSL2 : par défaut, un serveur WSL reste injoignable… TODO(vérifier)… » | indication du relecteur + `TODO(vérifier)` |
| « Sur 0.0.0.0, tout appareil du même réseau local… » | déduction de sécurité (f27, f41) + indication du relecteur |
| « http.server expose tout ton dossier et suit les liens symboliques… / Évite… » | f39, f41, f42, f43 |
| « Relis toute sortie curl -v avant partage… » | f49 |
| « Solution 1 : POST… / 201 (Created) est en 2xx (succès : ressource créée)… » | f10, f11, f13, f15, f18, f48, f53, f61 |
| « Solution 2 : 127.0.0.1 (localhost)… / 0.0.0.0… / IP locale du PC… » | f25, f27, f29, f41 + indication du relecteur |
