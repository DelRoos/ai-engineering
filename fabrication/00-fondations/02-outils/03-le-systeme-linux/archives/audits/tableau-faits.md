# Tableau des faits — archives

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Télécharger depuis le terminal avec Pour récupérer un fichier depuis une adresse web sans quitter le terminal, on utilise **curl**. | `man-curl` | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 20% |
| | |  | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 20% |
| 2 | C'est un outil en ligne de commande qui transfère des données depuis ou vers un serveur via une URL. | `man-curl` | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 55% |
| | |  | f3 | The remote filename to use for saving is extracted from the given URL, nothing else, and if it already exists it is overwritten. | 9% |
| 3 | Par défaut, affiche la réponse brute sur , donc sur ton écran. | `man-curl` | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 0% |
| | |  | f2 | Write output to the given file instead of stdout. | 0% |
| 4 | Pour enregistrer le contenu dans un fichier, tu disposes de deux options principales : - L'option (*output*) écrit les données reçues dans le fichier que tu choisis. | `man-curl` | f2 | Write output to the given file instead of stdout. | 31% |
| | |  | f3 | The remote filename to use for saving is extracted from the given URL, nothing else, and if it already exists it is overwritten. | 15% |
| 5 | - L'option (*remote-name*) enregistre le fichier dans ton dossier de travail. | `man-curl` | f3 | The remote filename to use for saving is extracted from the given URL, nothing else, and if it already exists it is overwritten. | 86% |
| | |  | f2 | Write output to the given file instead of stdout. | 29% |
| 6 | Elle garde le nom présent à la fin de l'URL. | `man-curl` | f3 | The remote filename to use for saving is extracted from the given URL, nothing else, and if it already exists it is overwritten. | 40% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 0% |
| 7 | Attention : si ce nom existe déjà dans ton dossier, l'écrase directement. | `man-curl` | f3 | The remote filename to use for saving is extracted from the given URL, nothing else, and if it already exists it is overwritten. | 29% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 0% |
| 8 | Beaucoup de liens publics renvoient vers une nouvelle adresse via une **redirection** HTTP. | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 40% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 20% |
| 9 | Le serveur répond alors avec un code ou et un en-tête . | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 40% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 20% |
| 10 | L'option (*location*) lui demande de suivre la redirection jusqu'au vrai fichier. | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 33% |
| | |  | f2 | Write output to the given file instead of stdout. | 22% |
| 11 | Enfin, l'option (*head*) ne télécharge pas le corps du fichier. | `man-curl` | f5 | Fetch the headers only. HTTP-servers feature the command HEAD which this uses to get nothing but the header of a document. | 50% |
| | |  | f2 | Write output to the given file instead of stdout. | 33% |
| 12 | Elle demande uniquement l'**en-tête** (*header*) HTTP au serveur. | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 50% |
| | |  | f5 | Fetch the headers only. HTTP-servers feature the command HEAD which this uses to get nothing but the header of a document. | 50% |
| 13 | De son côté, l'option (*silent*) coupe la barre de progression et les messages d'erreur. | `man-curl` | f6 | Silent or quiet mode. Do not show progress meter, note messages, warning messages or error messages. Makes curl mute. It still outputs the data you ask for, potentially even to the terminal/stdout unless you redirect it. | 75% |
| | |  | f2 | Write output to the given file instead of stdout. | 12% |
| 14 | Elle continue pourtant d'écrire les données demandées sur . | `man-curl` | f6 | Silent or quiet mode. Do not show progress meter, note messages, warning messages or error messages. Makes curl mute. It still outputs the data you ask for, potentially even to the terminal/stdout unless you redirect it. | 60% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 20% |
| 15 | Ce fichier unique rassemble plusieurs fichiers et dossiers en conservant leurs chemins et leurs dates. | `man-zip` | f7 | The zip program puts one or more compressed files into a single zip archive, along with information about the files (name, path, date, time of last modification, protection, and check information to verify file integrit… | 50% |
| | |  | f8 | Travel the directory structure recursively; for example: zip -r foo.zip foo | 10% |
| 16 | Ce fichier unique rassemble plusieurs fichiers et dossiers en conservant leurs chemins et leurs dates. | `man-tar` | f12 | hence the name of the program, which stands for tape archiver | 50% |
| | |  | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 10% |
| 17 | La compression réduit aussi fortement le poids total, souvent d'un facteur 2 à 3 sur du texte. | `man-zip` | f19 | Compression ratios of 2:1 to 3:1 are common for text files. | 20% |
| | |  | f7 | The zip program puts one or more compressed files into a single zip archive, along with information about the files (name, path, date, time of last modification, protection, and check information to verify file integrit… | 0% |
| 18 | Pour inclure tout un dossier et ses sous-dossiers, ajoute l'option (*recurse-paths*) à . | `man-zip` | f8 | Travel the directory structure recursively; for example: zip -r foo.zip foo | 78% |
| | |  | f7 | The zip program puts one or more compressed files into a single zip archive, along with information about the files (name, path, date, time of last modification, protection, and check information to verify file integrit… | 0% |
| 19 | Pour décompresser, utilise son compagnon . | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 0% |
| | |  | f10 | list archive files (short format). The names, uncompressed file sizes and modification dates and times of the specified files are printed, along with totals for all files specified. | 0% |
| 20 | L'outil **tar** (abréviation de *tape archiver*) regroupe d'abord les fichiers en un bloc sans compression. | `man-tar` | f12 | hence the name of the program, which stands for tape archiver | 40% |
| | |  | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 20% |
| 21 | On lui ajoute l'option (*gzip*) pour compresser ce bloc en une seule commande. | `man-tar` | f15 | Filter the archive through gzip(1). | 38% |
| | |  | f14 | Use archive file or device ARCHIVE. | 12% |
| 22 | Les options de suivent une logique simple de lettres collées : - (*create*) crée une nouvelle archive, tandis que (*extract*) en extrait les fichiers. | `man-tar` | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 50% |
| | |  | f12 | hence the name of the program, which stands for tape archiver | 7% |
| 23 | - (*list*) affiche la liste des fichiers contenus dans l'archive sans rien extraire. | `man-tar` | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 38% |
| | |  | f12 | hence the name of the program, which stands for tape archiver | 12% |
| 24 | - (*gzip*) active la compression ou la décompression gzip. | `man-tar` | f15 | Filter the archive through gzip(1). | 25% |
| | |  | f12 | hence the name of the program, which stands for tape archiver | 0% |
| 25 | - (*file*) indique le nom du fichier d'archive. | `man-tar` | f14 | Use archive file or device ARCHIVE. | 100% |
| | |  | f12 | hence the name of the program, which stands for tape archiver | 40% |
| 26 | Quand tu colles des options courtes ( ), place en dernier avant ce nom. | `man-tar` | f18 | An option that takes an argument (whether mandatory or optional) can appear at the end of such a cluster, e.g. -vkpf a.tar. | 25% |
| | |  | f16 | Change to DIR before performing any operations. This option is order-sensitive, i.e. it affects all options that follow. | 25% |
| 27 | ### Inspecter avant d'extraire Par défaut, et extraient tout dans ton dossier courant. | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 25% |
| | |  | f11 | An optional directory to which to extract files. By default, all files and subdirectories are recreated in the current directory; the -d option allows extraction in an arbitrary directory (always assuming one has permis… | 12% |
| 28 | ### Inspecter avant d'extraire Par défaut, et extraient tout dans ton dossier courant. | `man-tar` | f16 | Change to DIR before performing any operations. This option is order-sensitive, i.e. it affects all options that follow. | 25% |
| | |  | f17 | Don't strip leading slashes from file names when creating archives. | 12% |
| 29 | Utilise pour un fichier ZIP, ou pour une archive tar. | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 40% |
| | |  | f10 | list archive files (short format). The names, uncompressed file sizes and modification dates and times of the specified files are printed, along with totals for all files specified. | 20% |
| 30 | Utilise pour un fichier ZIP, ou pour une archive tar. | `man-tar` | f12 | hence the name of the program, which stands for tape archiver | 40% |
| | |  | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 40% |
| 31 | Avec , l'option extrait les fichiers dans le dossier . | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 75% |
| | |  | f11 | An optional directory to which to extract files. By default, all files and subdirectories are recreated in the current directory; the -d option allows extraction in an arbitrary directory (always assuming one has permis… | 75% |
| 32 | Avec , l'option place l'extraction dans le dossier existant. | `man-tar` | f16 | Change to DIR before performing any operations. This option is order-sensitive, i.e. it affects all options that follow. | 40% |
| | |  | f18 | An option that takes an argument (whether mandatory or optional) can appear at the end of such a cluster, e.g. -vkpf a.tar. | 20% |
| 33 | GNU retire par défaut le initial des chemins absolus lors de la création (sauf avec ). | `man-tar` | f17 | Don't strip leading slashes from file names when creating archives. | 67% |
| | |  | f12 | hence the name of the program, which stands for tape archiver | 11% |
| 34 | Avec un fichier , elle aurait utilisé puis . | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 0% |
| | |  | f10 | list archive files (short format). The names, uncompressed file sizes and modification dates and times of the specified files are printed, along with totals for all files specified. | 0% |
| 35 | **Cause :** L'URL renvoie une redirection HTTP ( ou ) et s'arrête sans la suivre. | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 29% |
| | |  | f1 | curl is a tool for transferring data from or to a server using URLs. It supports these protocols: DICT, FILE, FTP, FTPS, GOPHER, GOPHERS, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, MQTTS, POP3, POP3S, RTSP, SCP, SFTP,… | 14% |
| 36 | Tu as lancé l'extraction sans lister son contenu ni préciser de dossier cible. | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 14% |
| | |  | f11 | An optional directory to which to extract files. By default, all files and subdirectories are recreated in the current directory; the -d option allows extraction in an arbitrary directory (always assuming one has permis… | 14% |
| 37 | Tu as lancé l'extraction sans lister son contenu ni préciser de dossier cible. | `man-tar` | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 14% |
| | |  | f14 | Use archive file or device ARCHIVE. | 14% |
| 38 | #### À retenir - lit les en-têtes HTTP, suit les redirections, ou enregistre, masque la progression. | `man-curl` | f4 | If the server reports that the requested page has moved to a different location (indicated with a Location: header and a 3XX response code), this option makes curl redo the request to the new place. | 22% |
| | |  | f5 | Fetch the headers only. HTTP-servers feature the command HEAD which this uses to get nothing but the header of a document. | 22% |
| 39 | - et regroupent et compressent un dossier en un seul fichier. | `man-zip` | f8 | Travel the directory structure recursively; for example: zip -r foo.zip foo | 20% |
| | |  | f7 | The zip program puts one or more compressed files into a single zip archive, along with information about the files (name, path, date, time of last modification, protection, and check information to verify file integrit… | 0% |
| 40 | - et regroupent et compressent un dossier en un seul fichier. | `man-tar` | f12 | hence the name of the program, which stands for tape archiver | 40% |
| | |  | f14 | Use archive file or device ARCHIVE. | 20% |
| 41 | - Liste toujours une archive ( , ) avant d'extraire dans un dossier cible ( , ). | `man-unzip` | f9 | The default behavior (with no options) is to extract into the current directory (and subdirectories below it) all files from the specified ZIP archive. | 29% |
| | |  | f10 | list archive files (short format). The names, uncompressed file sizes and modification dates and times of the specified files are printed, along with totals for all files specified. | 29% |
| 42 | - Liste toujours une archive ( , ) avant d'extraire dans un dossier cible ( , ). | `man-tar` | f13 | The options listed in the table below tell GNU tar what operation it is to perform. Exactly one of them must be given. | 29% |
| | |  | f16 | Change to DIR before performing any operations. This option is order-sensitive, i.e. it affects all options that follow. | 29% |

## Termes en gras absents du glossaire

- curl
- archive

## Sorties de commande sans date de relevé

- aucune
