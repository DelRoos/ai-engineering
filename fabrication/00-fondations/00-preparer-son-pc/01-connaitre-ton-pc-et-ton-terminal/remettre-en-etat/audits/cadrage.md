# Cadrage de la leçon remettre-en-etat — 26 novembre 2026

Nouvelle notion, née du découpage d'`installer-64-bits` (décision du mainteneur, voir `fiche.md`). La leçon précédente s'arrête au premier bureau de Windows 10 64 bits neuf, avec un compte Microsoft ou un compte local (hors connexion). Celle-ci remet le PC en état de servir. Les pages lues pour `installer-64-bits` (dossier voisin, `pages/`) sont de bonnes candidates : reprends-les dans la recherche si elles répondent.

## Ce que la leçon doit couvrir, dans l'ordre sûr

1. **Rebrancher le disque de sauvegarde**, qui contient le pilote réseau téléchargé à la leçon `passer-64-bits`.
2. **Installer le pilote réseau** si le wifi ne marche pas : un `.exe` du fabricant (double-clic), ou un dossier (Gestionnaire de périphériques : comment l'ouvrir, quel appareil choisir — triangle jaune, « Cartes réseau » ou « Autres périphériques » si une page le dit —, la mise à jour du pilote depuis un dossier, avec les libellés exacts). Le câble réseau comme autre voie.
3. **Se connecter avec une connexion qui n'utilise pas le forfait**, puis, si le compte est local, connecter le compte Microsoft (pour l'activation par licence numérique).
4. **Activation** : Windows s'active automatiquement en ligne (f34 de la leçon voisine) ; où le vérifier ; les deux messages possibles (licence liée au compte ou non) ; « Dépanner » d'abord pour 0xC004F212 (puis réinstaller seulement si l'édition diffère) ; 0x8007267C ; 0x803F7001 sans voie gratuite connue : ne paie rien, `TODO(vérifier)` et GitHub Discussions (facultatif). Rappelle le doute non levé : une licence 32 bits active-t-elle le 64 bits (`TODO(vérifier)` de `passer-64-bits`).
5. **Vérifier le 64 bits** : Paramètres → Système → À propos → Type du système (vu dans `pc-pret`). **Vérifier la version** : winver (où le taper) et build 19045.
6. **Mises à jour** : Windows Update (chemin complet), plusieurs Go juste après l'installation : seulement hors forfait (règle de la formation) ; inscription à l'ESU (renvoi lisible à la leçon `pc-pas-pret`). Réactiver le Démarrage sécurisé s'il a été désactivé, si possible, sans promesse.
7. **Remettre ses fichiers** : copie à la main depuis le disque de sauvegarde (choisir le dossier de destination), vérifier que les fichiers s'ouvrent, puis éjecter le disque (clic droit → Éjecter, si une page le dit). Garder la sauvegarde jusqu'à ce que tout soit vérifié.

## Règles

- Chaque cas a un verdict : prête, ou quoi faire. Aucun `TODO(vérifier)` ne laisse Awa sans issue : un TODO qui reste dit quoi faire en attendant.
- Phrases complètes, niveau B1, 800 mots au plus. Si tout ne tient pas, garde en priorité le réseau, l'activation et les fichiers ; écris au journal ce qu'il faudrait couper.
- Fil rouge : Moussa (leçon précédente), au même endroit hors forfait. Mini-exercice : remettre dans l'ordre sûr, et un cas d'activation refusée.
