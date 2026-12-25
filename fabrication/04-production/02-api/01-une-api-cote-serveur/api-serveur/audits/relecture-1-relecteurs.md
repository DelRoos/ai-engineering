# Relecture 1 de la leçon api-serveur — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Les renvois sont fidèles dans l'ensemble, la longueur est bonne (environ 580 mots). L'exemple marche, mais Awa ne sait pas où lancer le serveur, comment l'arrêter, ni quelle adresse taper depuis son téléphone. **Verdict : non relue** (0 bloquant, 12 majeurs). Une seule correction est prévue : traite tout. Tu ne peux pas lire de nouvelle page.

## Sortie réelle de l'exemple (exécuté par le relecteur le 26 novembre 2026, Python 3.13, curl 8.11)

Terminal 2, `curl -v http://127.0.0.1:8000/diagnostic.json` :

```text
*   Trying 127.0.0.1:8000...
* Connected to 127.0.0.1 (127.0.0.1) port 8000
* using HTTP/1.x
> GET /diagnostic.json HTTP/1.1
> Host: 127.0.0.1:8000
> User-Agent: curl/8.11.0
> Accept: */*
>
* HTTP 1.0, assume close after body
< HTTP/1.0 200 OK
< Server: SimpleHTTP/0.6 Python/3.13.4
< Date: Wed, 26 Nov 2026 18:45:08 GMT
< Content-type: application/json
< Content-Length: 72
< Last-Modified: Wed, 26 Nov 2026 18:44:51 GMT
<
```

Terminal 1, à chaque requête : `127.0.0.1 - - [26/Nov/2026 18:45:08] "GET /diagnostic.json HTTP/1.1" 200 -`.
Port fermé : `curl: (7) Failed to connect to 127.0.0.1 port 8001 after 2046 ms: Could not connect to server`.

## Majeur

1. **Sortie montrée (l.47-57)** : remplace l'extrait par la sortie réelle ci-dessus (tu peux couper le corps et les lignes `Date`), avec « les versions et les dates varient ». Dis que les lignes `*` sont des informations de curl, pas du HTTP, et que `http.server` répond en HTTP/1.0 même si curl demande 1.1. `Content-type: application/json` est un bel en-tête à commenter.
2. **Le dossier (l.29-38)** : `http.server` sert les fichiers du dossier courant (f39). Ajoute l'étape `cd` dans le dossier de `diagnostic.json` avant de lancer le serveur, et dis que `/diagnostic.json` désigne ce fichier.
3. **Le terminal du serveur (l.37-41, 65-66)** : il reste occupé ; montre sa ligne de journal (ci-dessus) ; on l'arrête avec Ctrl+C. Sans cela, Awa tombe sur « port déjà utilisé ». Sous Linux (WSL), ce message est `OSError: [Errno 98] Address already in use` (déduction du relecteur, non exécutée : `TODO(vérifier)` si tu le montres). Précise que l'exemple se fait dans le terminal Ubuntu (WSL) : dans PowerShell, `curl` est un autre programme.
4. **`0.0.0.0` (l.23)** : retire la phrase sur le bloc `0.0.0.0/8` (RFC 6890 parle d'un autre sens) ; elle contredit la suivante. Garde : `127.0.0.1` = seulement ce PC ; écouter sur `0.0.0.0` = écouter sur toutes les adresses IP du PC (f27, f29, f41) ; on n'appelle jamais cette adresse.
5. **Le téléphone (l.67, 78, 83)** : distingue l'adresse **d'écoute** (`0.0.0.0`) et l'adresse **à appeler** (l'IP du PC sur le réseau local, par exemple 192.168.x.y, avec le PC et le téléphone sur le même réseau). Comment trouver cette IP : seulement si une page lue le dit, sinon `TODO(vérifier)`. Depuis le téléphone, on utilise son navigateur, pas curl. Reformule la question 2 et complète la solution.
6. **WSL (l.67)** : Awa travaille dans WSL2. D'après le relecteur (page Microsoft non lue), un serveur lancé dans WSL n'est pas joignable depuis le réseau local par défaut, même sur `0.0.0.0` : il faut un réglage de Windows en plus. Écris-le comme une limite, avec `TODO(vérifier): réglage réseau de WSL2`, et dis quoi faire en attendant (tester depuis le PC seulement).
7. **Sécurité (l.23, 67, 71)** : dans `<Attention>` : sur `0.0.0.0`, tout appareil du même Wi-Fi (cybercafé, campus) peut appeler ton serveur, et `http.server` lui montre tout le dossier (f41) : ouvre-le seulement sur un réseau de confiance et le temps du test. L'astuce parle d'Uvicorn, qu'Awa n'a pas lancé : donne l'équivalent `--bind` de `http.server`, puis « avec Uvicorn (leçon suivante) : `--host` ».
8. **ASGI et Uvicorn (l.23-25)** : définis d'abord ASGI (une norme, le contrat entre le serveur et le framework, f31, f35, f38 : source `asgi-intro`), puis Uvicorn (un programme serveur qui respecte cette norme), puis FastAPI (le framework). Uvicorn n'est cité qu'après.
9. ***socket* (l.21)** : « interface réseau » est faux (c'est la carte réseau). La source dit « interface de connexion » (f24) : « un point de connexion ouvert par le programme ». TCP et « gestionnaire » : une demi-phrase chacun, ou retire-les.
10. **Le côté serveur (l.11-21)** : la requête, la réponse et les codes ont été vus au module 0.5 : renvoie-y en une phrase au lieu de tout réexpliquer. Utilise la place pour décrire ce que fait le serveur : écouter, accepter, lire la requête, appeler le gestionnaire, construire la réponse (f21, f24).
11. **Pourquoi un serveur (l.3, 9)** : au projet 2, le modèle tournait hors ligne sur le téléphone. Donne une raison concrète et sourcée (f7, f9) : par exemple, changer le modèle ou un seuil côté serveur sans republier l'application. Une phrase sur le compromis : il faut alors une connexion. « Inférence en ligne » : oppose-la à l'inférence par lots (f8) ou retire-la.
12. **Exactitude** : l.13 : c'est le **nom** de l'en-tête qui est insensible aux majuscules (f12), pas sa valeur. l.65 : le système renvoie `ECONNREFUSED`, que Python traduit en `ConnectionRefusedError`, souvent emballée par la bibliothèque (avec `requests`, vue en 0.5 : `requests.exceptions.ConnectionError`, d'après le relecteur). Le message de curl est celui montré plus haut, pas « Failed to connect to host. ».

## Mineur

13. l.35 : « localhost » = `127.0.0.1` ; « écoute partout » → « sur toutes les adresses IP de la machine ».
14. l.71 : un lien symbolique n'est pas un raccourci Windows ; dis la conséquence : des fichiers hors du dossier peuvent être servis (f43).
15. l.7 : la nuance de MDN « sans état, mais pas sans session » (cookies), en une demi-phrase.
16. l.15 : HTTP/2 et HTTP/3 n'aident pas ici : retire-les. l.77 : « Created » (201) : une ressource a été créée.
17. l.13 et 59 : deux phrases de plus de 20 mots, à couper.
18. `sources.yaml` : licences connues : FastAPI MIT, Uvicorn BSD-3-Clause, MDN CC BY-SA 2.5.

## Pour le mainteneur (hors leçon)

- Glossaire : ajouter socket, port, ASGI, Uvicorn, localhost (boucle locale).
- Le réglage réseau de WSL2 (page Microsoft « Accessing network applications with WSL ») mérite d'être lu lors d'une reprise de la leçon.
