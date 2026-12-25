# Tableau des faits — api-serveur

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | HTTP sépare le client du service : chacun peut évoluer de son côté. | `rfc-9110` | f3 | An HTTP "client" is a program that establishes a connection to a server for the purpose of sending one or more HTTP requests. An HTTP "server" is a program that accepts connections in order to service HTTP requests by s… | 38% |
| | |  | f4 | The most familiar form of user agent is the general-purpose Web browser, but that's only a small percentage of implementations. Other common user agents include spiders (web-traversing robots), command-line tools, billb… | 38% |
| 2 | Une règle métier, comme comparer la confiance du modèle à un seuil, vit alors dans le service. | `madewithml-serving` | f9 | It's easier to incorporate custom logic instead of altering the model itself. This way, we won't have to collect new data. change the model's architecture or retrain it. This also makes it really easy to change the cust… | 60% |
| | |  | f60 | To make our service a bit more robust, let's add some custom logic to predict the other class if the probability of the predicted class is below a certain threshold probability. | 40% |
| 3 | Dans un échange HTTP, c'est toujours le client qui commence ; le serveur attend. | `mdn-http-overview` | f2 | Le navigateur est toujours celui qui initie la requête. Il ne s'agit jamais du serveur (bien que certains mécanismes aient été ajoutés au cours des années afin de simuler les messages initiés par un serveur). | 75% |
| | |  | f1 | Les messages envoyés par le client, généralement un navigateur web, sont appelés des requêtes et les messages retournés par le serveur sont appelés réponses. | 38% |
| 4 | Le mot « serveur » désigne soit la machine, soit le programme qui tourne dessus. | `fastapi-run-server` | f20 | The word "server" is commonly used to refer to both the remote/cloud computer (the physical or virtual machine) and also the program that is running on that machine (e.g. Uvicorn). | 88% |
| | |  | f29 | These examples run the server program (e.g Uvicorn), starting a single process, listening on all the IPs (0.0.0.0) on a predefined port (e.g. 80). | 38% |
| 5 | HTTP est **sans état** : chaque requête se comprend seule, sans lien natif avec la précédente. | `mdn-http-overview` | f5 | HTTP est sans état : il n'y a pas de lien entre deux requêtes qui sont effectuées successivement sur la même connexion. | 44% |
| | |  | f2 | Le navigateur est toujours celui qui initie la requête. Il ne s'agit jamais du serveur (bien que certains mécanismes aient été ajoutés au cours des années afin de simuler les messages initiés par un serveur). | 22% |
| 6 | HTTP est **sans état** : chaque requête se comprend seule, sans lien natif avec la précédente. | `rfc-9110` | f6 | HTTP is defined as a stateless protocol, meaning that each request message's semantics can be understood in isolation, and that the relationship between connections and messages on them has no impact on the interpretati… | 56% |
| | |  | f7 | HTTP hides the details of how a service is implemented by presenting a uniform interface to clients that is independent of the types of resources provided. Likewise, servers do not need to be aware of each client's purp… | 22% |
| 7 | Puis il écoute les messages qui y arrivent. | `python-http-server` | f24 | Une des classes, HTTPServer, est une sous-classe de socketserver.TCPServer. Elle crée une interface de connexion (socket en anglais) avant de rester à l'écoute des messages reçus sur celle-ci, les répartissant à un gest… | 25% |
| | |  | f40 | The server listens to port 8000 by default. The default can be overridden by passing the desired port number as an argument: | 25% |
| 8 | Il écoute sur une adresse IP et un **port**, un numéro qui distingue les programmes d'une même machine. | `rfc-9110` | f21 | If the host identifier is provided as an IP address, the origin server is the listener (if any) on the indicated TCP port at that IP address. | 33% |
| | |  | f22 | If the port subcomponent is empty or not given, TCP port 80 (the reserved port for WWW services) is the default. | 11% |
| 9 | Sans port précisé, utilise le port 80, et le port 443. | `rfc-9110` | f23 | If the port subcomponent is empty or not given, TCP port 443 (the reserved port for HTTP over TLS) is the default. | 75% |
| | |  | f21 | If the host identifier is provided as an IP address, the origin server is the listener (if any) on the indicated TCP port at that IP address. | 50% |
| 10 | Le serveur accepte, puis lit la requête qui arrive. | `rfc-9110` | f3 | An HTTP "client" is a program that establishes a connection to a server for the purpose of sending one or more HTTP requests. An HTTP "server" is a program that accepts connections in order to service HTTP requests by s… | 33% |
| | |  | f6 | HTTP is defined as a stateless protocol, meaning that each request message's semantics can be understood in isolation, and that the relationship between connections and messages on them has no impact on the interpretati… | 17% |
| 11 | Lire la requête.** La première ligne contient la méthode HTTP ( , ), le chemin et la version. | `mdn-http-messages` | f10 | La ligne de départ dans les requêtes HTTP/1.x (POST /users HTTP/1.1 dans l'exemple ci-dessus) est appelée « ligne de requête » et se compose de trois parties : | 67% |
| | |  | f14 | Un corps optionnel contenant les données associées au message. Il peut s'agir de données POST à envoyer au serveur dans une requête, ou d'une ressource retournée au client dans une réponse. | 33% |
| 12 | Le **nom** d'un en-tête ignore les majuscules : et sont le même en-tête. | `mdn-http-messages` | f12 | En HTTP/1.x, chaque en-tête est une chaîne de caractères insensible à la casse suivie d'un deux-points (:) et d'une valeur dont le format dépend de l'en-tête. | 50% |
| | |  | f13 | Une ligne vide indiquant que les métadonnées du message sont terminées. | 17% |
| 13 | En Python, il analyse la requête, puis appelle la fonction prévue pour sa méthode : pour une requête . | `python-http-server` | f58 | The handler will parse the request and the headers, then call a method specific to the request type. | 62% |
| | |  | f68 | The handler will parse the request and the headers, then call a method specific to the request type. | 62% |
| 14 | Construire la réponse.** Le gestionnaire choisit un code de statut, écrit les en-têtes, une ligne vide, puis le corps. | `mdn-http-messages` | f13 | Une ligne vide indiquant que les métadonnées du message sont terminées. | 33% |
| | |  | f15 | La ligne de départ (HTTP/1.1 201 Created ci-dessus) est appelée « ligne d'état » dans les réponses, et se compose de trois parties : | 33% |
| 15 | L'en-tête dit au client le format du corps, par exemple du JSON. | `mdn-http-messages` | f12 | En HTTP/1.x, chaque en-tête est une chaîne de caractères insensible à la casse suivie d'un deux-points (:) et d'une valeur dont le format dépend de l'en-tête. | 38% |
| | |  | f14 | Un corps optionnel contenant les données associées au message. Il peut s'agir de données POST à envoyer au serveur dans une requête, ou d'une ressource retournée au client dans une réponse. | 38% |
| 16 | Le bloc ne sort jamais de ta machine. | `rfc-6890` | f25 | \| Address Block \| 127.0.0.0/8 \| \| Name \| Loopback \| \| RFC \| [RFC1122], Section 3.2.1.3 \| \| Allocation Date \| September 1981 \| \| Termination Date \| N/A \| \| Source \| False [1] \| \| Destination \| False [… | 25% |
| | |  | f26 | For example, [RFC1122] reserves an IPv4 address block (0.0.0.0/8) to represent the local (i.e., "this") network. | 25% |
| 17 | - veut dire : écouter sur toutes les adresses IP de la machine. | `fastapi-run-server` | f29 | These examples run the server program (e.g Uvicorn), starting a single process, listening on all the IPs (0.0.0.0) on a predefined port (e.g. 80). | 67% |
| | |  | f20 | The word "server" is commonly used to refer to both the remote/cloud computer (the physical or virtual machine) and also the program that is running on that machine (e.g. Uvicorn). | 17% |
| 18 | La norme **ASGI** fixe comment un programme serveur et un **framework** se parlent. | `asgi-intro` | f35 | ASGI is a spiritual successor to WSGI, the long-standing Python standard for compatibility between web servers, frameworks, and applications. WSGI succeeded in allowing much more freedom and innovation in the Python web… | 25% |
| | |  | f38 | Every event that you send or receive is a Python dict, with a predefined format. It’s these event formats that form the basis of the standard, and allow applications to be swappable between servers. | 25% |
| 19 | Grâce à cette norme, tu peux changer de serveur sans réécrire ton application. | `asgi-intro` | f38 | Every event that you send or receive is a Python dict, with a predefined format. It’s these event formats that form the basis of the standard, and allow applications to be swappable between servers. | 43% |
| | |  | f35 | ASGI is a spiritual successor to WSGI, the long-standing Python standard for compatibility between web servers, frameworks, and applications. WSGI succeeded in allowing much more freedom and innovation in the Python web… | 14% |
| 20 | Le serveur **Uvicorn** respecte ASGI ; par défaut, il écoute sur , port 8000. | `uvicorn-settings` | f27 | --host <str> - Bind socket to this host. Use --host 0.0.0.0 to make the application available on your local network. IPv6 addresses are supported, for example: --host '::'. Default: '127.0.0.1'. | 50% |
| | |  | f28 | --port <int> - Bind to a socket with this port. If set to 0, an available port will be picked. Default: 8000. | 38% |
| 21 | Le framework **FastAPI** a besoin d'un serveur comme Uvicorn pour tourner. | `fastapi-run-server` | f30 | The main thing you need to run a FastAPI application (or any other ASGI application) in a remote server machine is an ASGI server program like Uvicorn, this is the one that comes by default in the fastapi command. | 62% |
| | |  | f20 | The word "server" is commonly used to refer to both the remote/cloud computer (the physical or virtual machine) and also the program that is running on that machine (e.g. Uvicorn). | 25% |
| 22 | L'option le limite à ton PC. | `python-http-server` | f41 | Specifies a specific address to which it should bind. Both IPv4 and IPv6 addresses are supported. By default, the server binds itself to all interfaces. For example, the following command causes the server to bind to lo… | 50% |
| | |  | f24 | Une des classes, HTTPServer, est une sous-classe de socketserver.TCPServer. Elle crée une interface de connexion (socket en anglais) avant de rester à l'écoute des messages reçus sur celle-ci, les répartissant à un gest… | 0% |
| 23 | Ouvre une deuxième fenêtre Ubuntu et appelle le fichier avec , qui affiche tout l'échange : Voici la sortie relevée le 28 novembre 2026 (les versions et les dates varient chez toi) : Lis-la avec les étapes du serveur en… | `everything-curl-verbose` | f51 | In addition to the added information given from curl internals, the -v verbose mode also makes curl show all headers it sends and receives. | 4% |
| | |  | f52 | * Connected to example.com (93.184.216.34) port 80 (#0) It worked. curl connected to the site and here it explains how the name maps to the IP address and on which port it has connected to. | 4% |
| 24 | montre la connexion acceptée (étape 2). | `everything-curl-verbose` | f51 | In addition to the added information given from curl internals, the -v verbose mode also makes curl show all headers it sends and receives. | 0% |
| | |  | f52 | * Connected to example.com (93.184.216.34) port 80 (#0) It worked. curl connected to the site and here it explains how the name maps to the IP address and on which port it has connected to. | 0% |
| 25 | Les lignes sont les en-têtes de la requête, les lignes ceux de la réponse. | `curl-manpage` | f72 | Show response headers in the output. | 40% |
| | |  | f48 | -v, --verbose Make curl output verbose information during the operation. Useful for debugging and seeing what's going on under the hood. Verbose output lines are prefixed with letters: > header sent by curl < header rec… | 20% |
| 26 | La ligne vide termine les en-têtes ; le corps vient après. | `everything-curl-verbose` | f53 | The last line of the received headers is, as you can see, empty, and that is the marker used for the HTTP protocol to signal the end of the headers. | 43% |
| | |  | f51 | In addition to the added information given from curl internals, the -v verbose mode also makes curl show all headers it sends and receives. | 14% |
| 27 | L'option de affiche les en-têtes de la réponse avec le corps : Puis un chemin inconnu : Retrouve les étapes dans le code. | `curl-manpage` | f72 | Show response headers in the output. | 36% |
| | |  | f48 | -v, --verbose Make curl output verbose information during the operation. Useful for debugging and seeing what's going on under the hood. Verbose output lines are prefixed with letters: > header sent by curl < header rec… | 18% |
| 28 | Dedans, contient le chemin demandé. | `python-http-server` | f73 | Contains the request path. If the query component of the URL is present, then path includes the query. | 50% |
| | |  | f74 | otherwise a directory listing is generated | 50% |
| 29 | Ensuite, écrit la ligne d'état, puis les en-têtes et . | `python-http-server` | f69 | The HTTP response line is written to the internal buffer, followed by Server and Date headers. | 67% |
| | |  | f58 | The handler will parse the request and the headers, then call a method specific to the request type. | 33% |
| 30 | Après les , est obligatoire : il écrit la ligne vide. | `python-http-server` | f69 | The HTTP response line is written to the internal buffer, followed by Server and Date headers. | 40% |
| | |  | f39 | http.server can also be invoked directly using the -m switch of the interpreter. The following example illustrates how to serve files relative to the current directory: python -m http.server [OPTIONS] [port] | 20% |
| 31 | Enfin, renvoie le corps au client. | `python-http-server` | f71 | Contains the output stream for writing a response back to the client. | 25% |
| | |  | f24 | Une des classes, HTTPServer, est une sous-classe de socketserver.TCPServer. Elle crée une interface de connexion (socket en anglais) avant de rester à l'écoute des messages reçus sur celle-ci, les répartissant à un gest… | 0% |
| 32 | Le code de sortie 7 de veut dire « impossible de se connecter à l'hôte ». | `curl-manpage` | f54 | 7 Failed to connect to host. | 29% |
| | |  | f49 | Note that verbose output of curl activities and network traffic might contain sensitive data, including usernames, credentials or secret data content. Be aware and be careful when sharing trace logs with others. | 14% |
| 33 | Mauvais port, mauvais hôte ou pare-feu sont les causes courantes. | `everything-curl-exitcode` | f45 | Failed to connect to host. curl managed to get an IP address to the machine and it tried to set up a TCP connection to the host but failed. This can be because you have specified the wrong port number, entered the wrong… | 71% |
| 34 | Si c'est un script Python qui appelle, le système renvoie , qui devient . | `python-errno` | f47 | errno.ECONNREFUSED¶ Connection refused. This error is mapped to the exception ConnectionRefusedError. | 29% |
| | |  | f46 | errno.EADDRINUSE¶ Address already in use | 14% |
| 35 | Python lève une dont le message dit *Address already in use*. | `python-errno` | f75 | errno.EADDRINUSE¶ Address already in use | 50% |
| | |  | f46 | errno.EADDRINUSE¶ Address already in use | 38% |
| 36 | Dans PowerShell, affiche les adresses IPv4 de toutes les cartes réseau. | `ms-ipconfig` | f67 | Utilisé sans paramètres, ipconfig affiche les adresses IPv4 (Internet Protocol version 4) et IPv6, le masque de sous-réseau et la passerelle par défaut pour toutes les cartes. | 86% |
| 37 | Par défaut, WSL 2 a sa propre carte réseau virtuelle et n'est pas joignable depuis le réseau local. | `ms-wsl-networking` | f63 | Ce n’est pas le cas par défaut dans WSL 2. WSL 2 a une carte Ethernet virtualisée avec sa propre adresse IP unique. | 100% |
| | |  | f64 | Voici un exemple d’utilisation de la commande Netsh interface portproxy Windows pour ajouter un proxy de port qui écoute sur votre port hôte | 50% |
| 38 | Un pare-feu bloque la connexion. | `everything-curl-exitcode` | f45 | Failed to connect to host. curl managed to get an IP address to the machine and it tried to set up a TCP connection to the host but failed. This can be because you have specified the wrong port number, entered the wrong… | 75% |
| 39 | **Correction** : écoute sur le temps du test ( avec , avec Uvicorn). | `uvicorn-settings` | f27 | --host <str> - Bind socket to this host. Use --host 0.0.0.0 to make the application available on your local network. IPv6 addresses are supported, for example: --host '::'. Default: '127.0.0.1'. | 20% |
| | |  | f33 | APP - The ASGI application to run, in the format "<module>:<attribute>". | 20% |
| 40 | Avec WSL 2, teste d'abord depuis le navigateur de Windows : y atteint ton serveur. | `ms-wsl-networking` | f62 | vous pouvez y accéder à partir d’une application Windows (comme votre navigateur Internet Edge ou Chrome) à l’aide localhost | 62% |
| | |  | f64 | Voici un exemple d’utilisation de la commande Netsh interface portproxy Windows pour ajouter un proxy de port qui écoute sur votre port hôte | 38% |
| 41 | Pour le téléphone, Microsoft décrit une redirection de port Windows ( ). | `ms-wsl-networking` | f64 | Voici un exemple d’utilisation de la commande Netsh interface portproxy Windows pour ajouter un proxy de port qui écoute sur votre port hôte | 50% |
| | |  | f62 | vous pouvez y accéder à partir d’une application Windows (comme votre navigateur Internet Edge ou Chrome) à l’aide localhost | 17% |
| 42 | Sur , tout appareil du même réseau peut appeler ton serveur. | `ms-wsl-networking` | f62 | vous pouvez y accéder à partir d’une application Windows (comme votre navigateur Internet Edge ou Chrome) à l’aide localhost | 14% |
| | |  | f63 | Ce n’est pas le cas par défaut dans WSL 2. WSL 2 a une carte Ethernet virtualisée avec sa propre adresse IP unique. | 14% |
| 43 | montre alors la liste des fichiers du dossier servi. | `python-http-server` | f43 | SimpleHTTPRequestHandler will follow symbolic links when handling requests which makes it possible for files outside of the specified directory to be served. | 50% |
| | |  | f74 | otherwise a directory listing is generated | 50% |
| 44 | Il suit aussi les liens symboliques (des raccourcis vers d'autres dossiers), qui peuvent exposer des fichiers situés ailleurs. | `python-http-server` | f43 | SimpleHTTPRequestHandler will follow symbolic links when handling requests which makes it possible for files outside of the specified directory to be served. | 46% |
| | |  | f39 | http.server can also be invoked directly using the -m switch of the interpreter. The following example illustrates how to serve files relative to the current directory: python -m http.server [OPTIONS] [port] | 8% |
| 45 | Ses contrôles sont basiques : la documentation de Python le déconseille en production. | `python-http-server` | f42 | http.server is not recommended for production. It only implements basic security checks. | 83% |
| | |  | f24 | Une des classes, HTTPServer, est une sous-classe de socketserver.TCPServer. Elle crée une interface de connexion (socket en anglais) avant de rester à l'écoute des messages reçus sur celle-ci, les répartissant à un gest… | 17% |
| 46 | Relis aussi toute sortie de avant de la partager : elle peut contenir des mots de passe ou des clés. | `curl-manpage` | f49 | Note that verbose output of curl activities and network traffic might contain sensitive data, including usernames, credentials or secret data content. Be aware and be careful when sharing trace logs with others. | 64% |
| | |  | f50 | If not told otherwise, curl writes the received data to stdout. It can be instructed to instead save that data into a local file, using the --output or --remote-name options. | 9% |
| 47 | Le code est de la classe (succès) : une nouvelle ressource a été créée sur le serveur. | `rfc-9110` | f18 | The first digit of the status code defines the class of response. The last two digits do not have any categorization role. There are five values for the first digit:¶ 1xx (Informational): The request was received, conti… | 38% |
| | |  | f3 | An HTTP "client" is a program that establishes a connection to a server for the purpose of sending one or more HTTP requests. An HTTP "server" is a program that accepts connections in order to service HTTP requests by s… | 12% |
| 48 | Les lignes sont les en-têtes de la requête envoyée ; les lignes ceux de la réponse reçue. | `curl-manpage` | f72 | Show response headers in the output. | 29% |
| | |  | f48 | -v, --verbose Make curl output verbose information during the operation. Useful for debugging and seeing what's going on under the hood. Verbose output lines are prefixed with letters: > header sent by curl < header rec… | 14% |
| 49 | Le corps, s'il existe, vient juste après. | `mdn-http-messages` | f17 | S'il y a des problèmes avec la requête du client, il est courant que le corps de la réponse explique pourquoi la requête a échoué, et indique si l'échec est permanent ou temporaire. | 33% |
| | |  | f13 | Une ligne vide indiquant que les métadonnées du message sont terminées. | 17% |
| 50 | Et contient aussi la partie après : le chemin reçu est , différent lui aussi. | `python-http-server` | f73 | Contains the request path. If the query component of the URL is present, then path includes the query. | 50% |
| | |  | f57 | The request is mapped to a local file by interpreting the request as a path relative to the current working directory. | 12% |
| 51 | Ensuite, le téléphone doit appeler l'adresse IPv4 Wi-Fi du PC, trouvée avec . | `ms-ipconfig` | f67 | Utilisé sans paramètres, ipconfig affiche les adresses IPv4 (Internet Protocol version 4) et IPv6, le masque de sous-réseau et la passerelle par défaut pour toutes les cartes. | 14% |
| 52 | Enfin, WSL 2 n'est pas joignable depuis le réseau local par défaut. | `ms-wsl-networking` | f63 | Ce n’est pas le cas par défaut dans WSL 2. WSL 2 a une carte Ethernet virtualisée avec sa propre adresse IP unique. | 88% |
| | |  | f64 | Voici un exemple d’utilisation de la commande Netsh interface portproxy Windows pour ajouter un proxy de port qui écoute sur votre port hôte | 62% |

## Termes en gras absents du glossaire

- serveur
- client
- adresse d'écoute
- adresse à appeler
- Uvicorn
- FastAPI

## Sorties de commande sans date de relevé

- lecon.mdx:138
- lecon.mdx:154
