# Tableau des faits — cle-ssh

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Depuis le 13 août 2021, il exige un autre moyen, comme un **personal access token** ou une clé SSH. | `gh-changelog-mdp` | f1 | starting on August 13, 2021, at 09:00 PST, we will no longer accept account passwords when authenticating Git operations on GitHub.com. Instead, token-based authentication (for example, personal access, OAuth, SSH Key, … | 67% |
| 2 | En HTTPS, tu le colles quand Git demande ton mot de passe. | `gh-depots-distants` | f2 | When Git prompts you for your password, enter your personal access token. Alternatively, you can use a credential helper like Git Credential Manager. Password-based authentication for Git has been removed in favor of mo… | 86% |
| | |  | f4 | You can only push to two types of URL addresses: An HTTPS URL like https://github.com/user/repo.git An SSH URL, like git@github.com:user/repo.git | 29% |
| 3 | Avec une clé SSH, tu n'as plus à donner ton nom et ce code à chaque connexion. | `gh-about-ssh` | f3 | With SSH keys, you can connect to GitHub without supplying your username and personal access token at each visit. | 62% |
| | |  | f9 | When you connect via SSH, you authenticate using a private key file on your local machine. | 25% |
| 4 | La clé publique porte le nom de la clé privée, suivi de . | `man-ssh-keygen` | f25 | Normally this program generates the key and asks for a file in which to store the private key. The public key is stored in a file with the same name but “.pub” appended. | 67% |
| | |  | f27 | There is no way to recover a lost passphrase. If the passphrase is lost or forgotten, a new key must be generated and the corresponding public key copied to other machines. | 33% |
| 5 | La clé privée, elle, est sensible : toi seul dois pouvoir la lire. | `man-ssh` | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 38% |
| | |  | f12 | These files contain sensitive data and should be readable by the user but not accessible by others (read/write/execute). ssh will simply ignore a private key file if it is accessible by others. | 38% |
| 6 | GitHub vérifie cette preuve avec la clé publique enregistrée dans ton compte. | `man-ssh` | f8 | The client proves that it has access to the private key and the server checks that the corresponding public key is authorized to accept the account. | 57% |
| | |  | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 29% |
| 7 | Calculer la clé privée à partir de la publique est impossible en pratique. | `man-ssh` | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 43% |
| | |  | f7 | using cryptosystems where encryption and decryption are done using separate keys, and it is unfeasible to derive the decryption key from the encryption key. | 43% |
| 8 | Elle chiffre la partie sensible du fichier sur ton disque. | `man-ssh` | f13 | It is possible to specify a passphrase when generating the key which will be used to encrypt the sensitive part of this file using AES-128. | 80% |
| | |  | f14 | Contains the public key for authentication. These files are not sensitive and can (but need not) be readable by anyone. | 40% |
| 9 | ### Étape 1 : regarder si tu as déjà une clé Dans le terminal d'Ubuntu, liste le dossier d'Ubuntu, où vivra ta clé (pas dans Windows) : Trois cas sont possibles : - répond : tu n'as pas de clé à l'emplacement habituel. | `gh-cles-existantes` | f15 | Enter ls -al ~/.ssh to see if existing SSH keys are present. | 12% |
| | |  | f17 | If you receive an error that ~/.ssh doesn't exist, you do not have an existing SSH key pair in the default location. | 12% |
| 10 | - Tu ne vois que , (chapitre 4) ou un dossier : pas de clé non plus. | `man-ssh-agent` | f37 | ssh-agent is a program to hold private keys used for public key authentication. | 20% |
| | |  | f40 | The agent initially does not have any private keys. Keys are added using ssh-add(1) | 20% |
| 11 | GitHub accepte ces noms. | `gh-cles-existantes` | f15 | Enter ls -al ~/.ssh to see if existing SSH keys are present. | 33% |
| | |  | f16 | By default, the filenames of supported public keys for GitHub are one of the following. id_rsa.pub id_ecdsa.pub id_ed25519.pub | 33% |
| 12 | Si elle n'en a pas, ajoutes-en une avec suivi du chemin de la clé. | `man-ssh-keygen` | f25 | Normally this program generates the key and asks for a file in which to store the private key. The public key is stored in a file with the same name but “.pub” appended. | 40% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 20% |
| 13 | ### Étape 2 : créer la clé avec ssh-keygen Tape la commande que donne la documentation de GitHub en décembre 2026. | `gh-generer-cle` | f18 | Paste the text below, replacing the email used in the example with your GitHub email address. ssh-keygen -t ecdsa -b 384 -C "your_email@example.com" | 58% |
| | |  | f19 | If your system doesn't support ECDSA with the P-384 curve, use: ssh-keygen -t rsa -b 4096 -C "your_email@example.com" | 25% |
| 14 | choisit sa taille : pour ECDSA, 256, 384 ou 521 bits. | `man-ssh-keygen` | f28 | For ECDSA keys, the -b flag determines the key length by selecting from one of three elliptic curve sizes: 256, 384 or 521 bits. | 100% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 14% |
| 15 | ajoute un commentaire, qui aide à reconnaître la clé. | `man-ssh-keygen` | f29 | The key comment may be useful to help identify the key. | 80% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 20% |
| 16 | L'adresse n'est qu'une étiquette. | `gh-generer-cle` | f18 | Paste the text below, replacing the email used in the example with your GitHub email address. ssh-keygen -t ecdsa -b 384 -C "your_email@example.com" | 25% |
| | |  | f20 | This creates a new SSH key, using the provided email as a label. | 25% |
| 17 | D'autres guides montrent , le type que prend sans option. | `man-ssh-keygen` | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 33% |
| | |  | f31 | The passphrase can be changed later by using the -p option. | 17% |
| 18 | GitHub accepte aussi ce type. | `gh-cles-existantes` | f15 | Enter ls -al ~/.ssh to see if existing SSH keys are present. | 25% |
| | |  | f16 | By default, the filenames of supported public keys for GitHub are one of the following. id_rsa.pub id_ecdsa.pub id_ed25519.pub | 25% |
| 19 | Si ton système refuse ECDSA, GitHub propose . | `gh-generer-cle` | f19 | If your system doesn't support ECDSA with the P-384 curve, use: ssh-keygen -t rsa -b 4096 -C "your_email@example.com" | 80% |
| | |  | f18 | Paste the text below, replacing the email used in the example with your GitHub email address. ssh-keygen -t ecdsa -b 384 -C "your_email@example.com" | 40% |
| 20 | Appuie sur Entrée pour garder ce choix. | `gh-generer-cle` | f21 | When you're prompted to "Enter a file in which to save the key", you can press Enter to accept the default file location. Please note that if you created SSH keys previously, ssh-keygen may ask you to rewrite another ke… | 50% |
| | |  | f18 | Paste the text below, replacing the email used in the example with your GitHub email address. ssh-keygen -t ecdsa -b 384 -C "your_email@example.com" | 0% |
| 21 | Si n'existait pas, une ligne annonce sa création. | `pro-git-cles-ssh` | f11 | Le fichier en .pub est la clé publique tandis que l’autre est la clé privée. | 0% |
| | |  | f32 | Created directory '/home/schacon/.ssh'. | 0% |
| 22 | Mélange majuscules, minuscules, chiffres et autres signes. | `man-ssh-keygen` | f26 | A passphrase is similar to a password, except it can be a phrase with a series of words, punctuation, numbers, whitespace, or any string of characters you want. Good passphrases are 10-30 characters long, are not simple… | 100% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 0% |
| 23 | Une passphrase perdue ne se récupère pas : il faudrait créer une nouvelle clé. | `man-ssh-keygen` | f27 | There is no way to recover a lost passphrase. If the passphrase is lost or forgotten, a new key must be generated and the corresponding public key copied to other machines. | 86% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 14% |
| 24 | Deux fichiers sont nés : la clé privée et la clé publique . | `man-ssh-keygen` | f25 | Normally this program generates the key and asks for a file in which to store the private key. The public key is stored in a file with the same name but “.pub” appended. | 33% |
| | |  | f27 | There is no way to recover a lost passphrase. If the passphrase is lost or forgotten, a new key must be generated and the corresponding public key copied to other machines. | 33% |
| 25 | L'empreinte résume la clé ; le petit dessin ne te sert pas ici. | `man-ssh-keygen` | f30 | Show fingerprint of specified public key file. ssh-keygen will try to find the matching public key file and prints its fingerprint. If combined with -v, a visual ASCII art representation of the key is supplied with the … | 43% |
| | |  | f24 | The type of key to be generated is specified with the -t option. If invoked without any arguments, ssh-keygen will generate an Ed25519 key. | 14% |
| 26 | Ubuntu 26.04 fournit OpenSSH 10.2 : une ligne peut changer un peu de forme. | `man-ssh-keygen` | f26 | A passphrase is similar to a password, except it can be a phrase with a series of words, punctuation, numbers, whitespace, or any string of characters you want. Good passphrases are 10-30 characters long, are not simple… | 12% |
| | |  | f31 | The passphrase can be changed later by using the -p option. | 12% |
| 27 | Ne change pas ces droits : ignore une clé privée que d'autres peuvent lire. | `man-ssh` | f12 | These files contain sensitive data and should be readable by the user but not accessible by others (read/write/execute). ssh will simply ignore a private key file if it is accessible by others. | 50% |
| | |  | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 25% |
| 28 | ### Étape 3 : confier la clé à ssh-agent Sans rien de plus, te demanderait ta passphrase à chaque push. | `gh-depots-distants` | f5 | When you git clone, git fetch, git pull, or git push to a remote repository using SSH URLs, you'll be prompted for a password and must provide your SSH key passphrase. | 40% |
| | |  | f4 | You can only push to two types of URL addresses: An HTTPS URL like https://github.com/user/repo.git An SSH URL, like git@github.com:user/repo.git | 20% |
| 29 | , un programme qui garde tes clés privées, évite cela. | `man-ssh-agent` | f37 | ssh-agent is a program to hold private keys used for public key authentication. | 67% |
| | |  | f64 | Authentication passphrases and private keys never go over the network | 33% |
| 30 | Tu tapes ta passphrase une fois : l'agent garde ensuite ta clé déverrouillée. | `man-ssh-agent` | f37 | ssh-agent is a program to hold private keys used for public key authentication. | 25% |
| | |  | f40 | The agent initially does not have any private keys. Keys are added using ssh-add(1) | 25% |
| 31 | Demande d'abord à l'agent ce qu'il garde : liste les empreintes de ses clés. | `man-ssh-add` | f44 | Lists fingerprints of all identities currently represented by the agent. | 50% |
| | |  | f42 | The authentication agent must be running and the SSH_AUTH_SOCK environment variable must contain the name of its socket for ssh-add to work. | 12% |
| 32 | Voici les réponses principales (relevées le 26 décembre 2026) : \| Réponse de \| Ce qu'elle veut dire \| Que faire \| \| --- \| --- \| --- \| \| (ou ) \| Aucun agent joignable depuis ce terminal \| Lancer l'agent, puis … | `gh-permission-denied` | f36 | The eval commands above start ssh-agent manually in your environment. These commands may fail if ssh-agent already runs as a background system service. | 18% |
| | |  | f58 | Compare the list of SSH keys with the output from the ssh-add command. If you don't see your public key in GitHub, you'll need to add your SSH key to GitHub to associate it with your computer. | 3% |
| 33 | Pour lancer l'agent, GitHub donne . | `gh-generer-cle` | f18 | Paste the text below, replacing the email used in the example with your GitHub email address. ssh-keygen -t ecdsa -b 384 -C "your_email@example.com" | 50% |
| | |  | f34 | Add your SSH private key to the ssh-agent. If you created your key with a different name, or if you are adding an existing key that has a different name, replace id_ecdsa in the command with the name of your private key… | 50% |
| 34 | démarre l'agent et écrit des commandes de shell qui règlent ses variables d'environnement. | `man-ssh-agent` | f38 | When ssh-agent is started, it prints the shell commands required to set its environment variables, which in turn can be evaluated in the calling shell | 62% |
| | |  | f39 | Generate Bourne shell commands on standard output. | 25% |
| 35 | le fait exécuter par Bash, ton shell. | `bash-builtins` | f41 | The arguments are concatenated together into a single command, separated by spaces. Bash then reads and executes this command and returns its exit status as the exit status of eval. | 25% |
| 36 | L'agent démarre vide. | `man-ssh-agent` | f40 | The agent initially does not have any private keys. Keys are added using ssh-add(1) | 67% |
| | |  | f64 | Authentication passphrases and private keys never go over the network | 33% |
| 37 | y ajoute ta clé privée et te demande sa passphrase. | `man-ssh-add` | f43 | If any file requires a passphrase, ssh-add asks for the passphrase from the user. | 40% |
| | |  | f42 | The authentication agent must be running and the SSH_AUTH_SOCK environment variable must contain the name of its socket for ssh-add to work. | 0% |
| 38 | Ta passphrase et ta clé privée restent sur ton PC : seule la preuve part vers GitHub. | `man-ssh` | f13 | It is possible to specify a passphrase when generating the key which will be used to encrypt the sensitive part of this file using AES-128. | 44% |
| | |  | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 22% |
| 39 | Ta passphrase et ta clé privée restent sur ton PC : seule la preuve part vers GitHub. | `man-ssh-agent` | f37 | ssh-agent is a program to hold private keys used for public key authentication. | 11% |
| | |  | f40 | The agent initially does not have any private keys. Keys are added using ssh-add(1) | 11% |
| 40 | Sélectionne la ligne entière et copie-la (module 0.0), sans ajouter de retour à la ligne ni d'espace. | `gh-ajouter-cle` | f46 | When copying your key, don't add any newlines or whitespace. | 50% |
| | |  | f47 | $ cat ~/.ssh/id_ecdsa.pub # Then select and copy the contents of the id_ecdsa.pub file # displayed in the terminal to your clipboard | 0% |
| 41 | Ensuite, sur le site de GitHub (interface décrite d'après la documentation de GitHub, décembre 2026) : 1. | `gh-ajouter-cle` | f48 | In the upper-right corner of any page on GitHub, click your profile picture, then click Settings. In the "Access" section of the sidebar, click SSH and GPG keys. Click New SSH key or Add SSH key. | 11% |
| | |  | f49 | In the "Title" field, add a descriptive label for the new key. For example, if you're using a personal laptop, you might call this key "Personal laptop". Select the type of key, either authentication or signing. For mor… | 11% |
| 42 | Si elle a fuité, ou si ton PC est volé, supprime la clé de ta liste sur GitHub. | `gh-about-ssh` | f3 | With SSH keys, you can connect to GitHub without supplying your username and personal access token at each visit. | 33% |
| | |  | f9 | When you connect via SSH, you authenticate using a private key file on your local machine. | 33% |
| 43 | ### Étape 5 : tester la connexion Lance le test que propose GitHub : demande à de ne pas ouvrir de terminal sur le serveur : GitHub n'en donne pas. | `gh-tester` | f50 | ssh -T git@github.com # Attempts to ssh to GitHub | 15% |
| | |  | f51 | You'll need to authenticate this action using your password, which is the SSH key passphrase you created earlier. | 15% |
| 44 | ### Étape 5 : tester la connexion Lance le test que propose GitHub : demande à de ne pas ouvrir de terminal sur le serveur : GitHub n'en donne pas. | `man-ssh` | f8 | The client proves that it has access to the private key and the server checks that the corresponding public key is authorized to accept the account. | 15% |
| | |  | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 8% |
| 45 | Tout le monde se connecte avec l'utilisateur , jamais avec son nom GitHub. | `gh-permission-denied` | f57 | All connections, including those for remote URLs, must be made as the "git" user. If you try to connect with your GitHub username, it will fail: $ ssh -T GITHUB-USERNAME@github.com > Permission denied (publickey). | 43% |
| | |  | f62 | If you see an SSH key you're not familiar with on GitHub, delete it immediately | 29% |
| 46 | Voici le texte de la documentation de GitHub (non relevé ici) : Chez toi, comme au chapitre 4, la ligne s'ajoute. | `gh-tester` | f50 | ssh -T git@github.com # Attempts to ssh to GitHub | 8% |
| | |  | f52 | > The authenticity of host 'github.com (IP ADDRESS)' can't be established. > ED25519 key fingerprint is SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU. > Are you sure you want to continue connecting (yes/no)? Verify… | 8% |
| 47 | Compare l'empreinte, caractère par caractère, avec la liste publiée par GitHub (relevée sur sa page le 26 décembre 2026) : Prends la ligne du même type que ton message ( , ou ). | `gh-empreintes` | f55 | These are GitHub's public key fingerprints: SHA256:uNiVztksCsDhcc0u9e8BujQXVUpKZIDTMczCvj3tD2s (RSA) SHA256:br9IjFspm1vxR3iA35FWE+4VTyz1hYVLIE2t1/CeyWQ (DSA - closing down) SHA256:p2QAMXNIC1TJYWeIOttrVc98/R1BUFWu3/LiyKg… | 7% |
| 48 | Si l'empreinte est identique, tape . | `gh-tester` | f52 | > The authenticity of host 'github.com (IP ADDRESS)' can't be established. > ED25519 key fingerprint is SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU. > Are you sure you want to continue connecting (yes/no)? Verify… | 33% |
| | |  | f50 | ssh -T git@github.com # Attempts to ssh to GitHub | 0% |
| 49 | la range alors dans et l'annonce ( ). | `man-ssh` | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 0% |
| | |  | f7 | using cryptosystems where encryption and decryption are done using separate keys, and it is unfeasible to derive the decryption key from the encryption key. | 0% |
| 50 | Si ta clé n'est pas dans l'agent, te demande ta passphrase. | `gh-tester` | f51 | You'll need to authenticate this action using your password, which is the SSH key passphrase you created earlier. | 60% |
| | |  | f50 | ssh -T git@github.com # Attempts to ssh to GitHub | 0% |
| 51 | En cas de succès, GitHub répond ceci, avec ton nom à la place de : Vérifie que ton nom y figure. | `gh-tester` | f53 | > Hi USERNAME! You've successfully authenticated, but GitHub does not > provide shell access. | 33% |
| | |  | f52 | > The authenticity of host 'github.com (IP ADDRESS)' can't be established. > ED25519 key fingerprint is SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU. > Are you sure you want to continue connecting (yes/no)? Verify… | 22% |
| 52 | La commande se termine avec le code 1 : c'est normal ici. | `gh-tester` | f54 | The remote command should exit with code 1. Verify that the resulting message contains your username. | 50% |
| | |  | f50 | ssh -T git@github.com # Attempts to ssh to GitHub | 0% |
| 53 | **Symptôme :** répond au lieu de , et affiche . | `man-ssh` | f6 | The idea is that each user creates a public/private key pair for authentication purposes. The server knows the public key, and only the user knows the private key. | 0% |
| | |  | f7 | using cryptosystems where encryption and decryption are done using separate keys, and it is unfeasible to derive the decryption key from the encryption key. | 0% |
| 54 | Ou tu as lancé la commande avec , qui n'utilise pas tes clés. | `gh-permission-denied` | f58 | Compare the list of SSH keys with the output from the ssh-add command. If you don't see your public key in GitHub, you'll need to add your SSH key to GitHub to associate it with your computer. | 25% |
| | |  | f36 | The eval commands above start ssh-agent manually in your environment. These commands may fail if ssh-agent already runs as a background system service. | 0% |
| 55 | Ou ta clé n'est pas sur ton compte : GitHub supprime même une clé restée un an sans servir. | `gh-about-ssh` | f10 | You must also add the public SSH key to your account on GitHub before you use the key to authenticate or sign commits. | 38% |
| | |  | f3 | With SSH keys, you can connect to GitHub without supplying your username and personal access token at each visit. | 25% |
| 56 | Si ta clé n'y est pas, refais l'étape 4. | `gh-permission-denied` | f58 | Compare the list of SSH keys with the output from the ssh-add command. If you don't see your public key in GitHub, you'll need to add your SSH key to GitHub to associate it with your computer. | 50% |
| | |  | f59 | If you generate SSH keys without sudo and then try to use a command like sudo git push, you won't be using the same keys that you generated. | 25% |
| 57 | Le code 2 veut dire : agent injoignable. | `man-ssh-add` | f45 | Exit status is 0 on success, 1 if the specified command fails, and 2 if ssh-add is unable to contact the authentication agent. | 40% |
| | |  | f42 | The authentication agent must be running and the SSH_AUTH_SOCK environment variable must contain the name of its socket for ssh-add to work. | 20% |
| 58 | Tu peux aussi te passer de l'agent : te demandera alors ta passphrase à chaque push. | `gh-depots-distants` | f5 | When you git clone, git fetch, git pull, or git push to a remote repository using SSH URLs, you'll be prompted for a password and must provide your SSH key passphrase. | 22% |
| | |  | f4 | You can only push to two types of URL addresses: An HTTPS URL like https://github.com/user/repo.git An SSH URL, like git@github.com:user/repo.git | 11% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
