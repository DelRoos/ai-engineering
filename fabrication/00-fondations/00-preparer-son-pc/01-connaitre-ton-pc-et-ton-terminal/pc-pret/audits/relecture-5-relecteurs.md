# Relecture 5 de la leçon pc-pret — 26 novembre 2026

Rapport fusionné : Awa, relecteur expert, analyse du raisonnement. Version relue : brouillons/v5.mdx (= lecon.mdx actuelle). Les 14 points de la relecture 4 sont appliqués, la citation Eclectic Light est exacte et entière : merci. **Verdict : corrections locales seulement.** Ne refais ni le plan ni la structure.

Longueur mesurée par le pilote : **795 mots** (limite 800). Le point 9 libère de la place ; chaque autre ajout doit être compensé.

Note du pilote : la consigne de ta session précédente s'appelait à tort « relecture-1 » ; c'était la correction de la relecture 4 (défaut du pilote, corrigé). Les rapports sont dans `audits/relecture-N-relecteurs.md`.

## Nouvelle page lue par le pilote

- `https://help.gnome.org/gnome-help/about-os.html.fr` (fichier `pages/5568e5778ef0035b.txt`, français) : « Sélectionnez À propos pour ouvrir le panneau. Choisissez Informations sur le système. Examinez les informations figurant sous Nom du système d’exploitation, Type de système d’exploitation, Version de GNOME… ». Elle prouve où lire le **64 bits sous Linux (GNOME)**. Lis-la et ajoute le fait à `sources.yaml` avec sa citation exacte.

## Majeur

1. **Mac ancien (ligne 41) : la relecture 4 t'a donné une règle fausse, pardon.** « Il n'est plus suivi : ton Mac n'est pas prêt » contredit la règle de la formation (AGENTS.md § 4.2). La bonne règle, sans renvoi : **un Mac dont macOS n'est plus suivi** (plus ancien que Sequoia 15 au relevé de novembre 2026, donc aussi Sonoma 14 et Ventura 13) **essaie quand même les étapes 0 et 1 ; si un outil refuse de s'installer, il utilise un autre ordinateur (un proche, l'école) ou un Linux** (leçon suivante). Cela couvre aussi la lectrice sous Ventura 13 ou Sonoma 14, qui n'avait pas de verdict.
2. **Déductions présentées comme des faits (règle 14).** « ton macOS est antérieur à Ventura 13[^apple-stockage-mac] » : la page dit seulement « sous Ventura 13 ou ultérieur, choisissez Réglages Système ». L'inverse est une déduction : écris-la sans renvoi. Le renvoi de « Depuis macOS Ventura 13 » (ligne 39) doit être `apple-stockage-mac` (f50), qui nomme Ventura 13, et non `apple-reglages-a-propos-mac`.
3. **Processeur (ligne 27) : condition perdue.** La source f1 dit que SLAT est **nécessaire à WSL 2** et qu'il est apparu avec Intel Nehalem (1re génération Intel Core) et AMD Opteron. C'est un minimum, pas une garantie : « convient » est faux, « AMD équivalent » aussi. Écris par exemple : « WSL 2 demande au moins un Intel Core de 1re génération (ou un AMD Opteron) ; un Core 2 Duo ne suffit pas[^microsoft-wsl-troubleshooting]. » Awa ne sait pas lire la génération : si une page lue dit comment la reconnaître (nom « Core i3/i5/i7 »), utilise-la ; sinon `TODO(vérifier): comment reconnaître un Intel Core de 1re génération ou plus`.
4. **« x64 veut dire 64 bits[^microsoft-wsl-troubleshooting] » (ligne 25)** : f4 parle de « Windows x64 » (le système), pas du processeur. Retire ce renvoi. Le libellé « Système d’exploitation 64 bits, processeur x64 », vérifié par le pilote, suffit ; si `microsoft-windows-32-64-faq` le dit, cite-le à la place.
5. **Windows 11 : doute caché.** Le titre dit « Sous Windows 10 et 11 », mais les libellés du Gestionnaire des tâches et de la virtualisation ne sont vérifiés que pour Windows 10. Rattache ces libellés à Windows 10 dans le texte, ajoute `TODO(vérifier): libellés sous Windows 11`, et corrige au journal la phrase « Ces libellés restent explicitement rattachés à Windows 10 », qui était fausse.
6. **Virtualisation « Désactivé » (lignes 31 et 76)** : Awa ne sait pas si son PC est prêt. Règle de la formation (sans renvoi) : **prêt ; tu l'activeras dans la leçon « Sous Windows : installer WSL et Ubuntu »**. Même chose dans le tableau. Retire la parenthèse « (très vieux Core 2 Duo) » de « Non capable » : elle n'a pas de source (beaucoup de Core 2 Duo ont la virtualisation sans SLAT).
7. **Linux (lignes 45 et 47).** Avec la nouvelle page GNOME : le 64 bits se lit dans « Type de système d’exploitation ». Les cœurs sous Linux et tout bureau autre que GNOME restent sans source : garde un `TODO(vérifier)` précis. Sur Mac, cœurs et 64 bits restent `TODO(vérifier)`, mais rappelle juste après la règle du point 1 (essayer quand même les étapes 0 et 1).

## Mineur

8. **La virtualisation et WSL (ligne 31)** : `microsoft-activer-virtualisation` dit « émuler un autre système d'exploitation, tel que Linux », sans nommer WSL. Écris ce que la page dit, et cite pour « WSL en a besoin » une page lue qui le dit, sinon écris-le comme une règle de la formation.
9. **Ligne 3** : garde seulement « Rien ne se télécharge dans cette leçon. » Retire les tailles du module et leur `TODO` : chaque leçon annoncera la taille de son propre téléchargement.
10. **Ligne 18** : « Disque : 40 Go libres. » et, sur une ligne à part, « Aucune carte graphique n'est nécessaire. »
11. **Ligne 19 : deux « conseillé »** : Awa ne sait plus quoi viser. Une phrase par conseil, et dis d'abord ce qu'elle vise maintenant : Windows 10 22H2 à jour. Puis : Windows 11 est aussi conseillé, jamais exigé.
12. **Build** : le glossaire a maintenant l'entrée « build de Windows (le), numéro de build » (`docs/glossaire.md`). Écris « numéro de build » à la première apparition.
13. **VS Code (ligne 45)** : la définition vient avant la première mention, pas après.
14. **Journal, table des affirmations** (nouvelle règle 14 de la consigne commune) : chaque ligne nomme le fait **de la source du renvoi**. À corriger : « 64 bits (gère beaucoup de mémoire) » n'est pas dans AGENTS.md (retire-le, ou source-le) ; « Non capable… Core 2 Duo » ne vient pas de f1 ; « Il n'est plus suivi » combine f13 et f59 (c'est une déduction).
