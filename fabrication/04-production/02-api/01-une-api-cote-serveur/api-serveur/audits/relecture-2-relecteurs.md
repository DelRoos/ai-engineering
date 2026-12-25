# api-serveur réécrite par Claude Code, puis relecture 2 — 28 novembre 2026

Réécriture au format « fournie » : mécanisme en 6 étapes, schéma (étapes 1, 4, 5), 2 exemples (http.server + curl -v ; gestionnaire do_GET), 3 erreurs, 2 mini-exercices, À retenir. Sources ajoutées : réseau WSL (Microsoft Learn), ipconfig, faits f62 à f75. Versions : `versions/v1/` (Gemini), `versions/v2/` (première réécriture Claude).

## Awa : aucun blocage, mini-exercices réussis
Corrigé : `python3` si `python` absent ; marqueur « ne pas exécuter » invisible (commentaire MDX ; outil contenu.py, format-contenu.md et consigne redaction.md mis à jour) ; Ctrl+C et `KeyboardInterrupt` annoncés ; sortie réelle complète ; `Content-type`/`Content-Type` reliés au nom insensible à la casse ; ASGI clarifié ; TCP ; deux sens de « méthode » ; `encode`, octets et `Content-Length` ; classe passée sans parenthèses ; « deuxième fenêtre Ubuntu » ; journal expliqué ; schéma numéroté comme le texte ; mini-exercice qui fait écrire une route `/health` ; `self.path` avec la partie après `?`.

## Expert : 0 bloquant, 7 majeurs
Corrigé : sortie de l'exemple 1 relevée pour de vrai le 28 novembre (l'ancienne, reprise de la relecture 1, avait une date impossible) ; « port déjà pris » : message *Address already in use* sous Linux/WSL, absence d'erreur sous Windows natif (constaté) ; nom d'en-tête insensible, valeur selon l'en-tête ; sans état ≠ sans données ; téléphone : IPv4 Wi-Fi, ipconfig dans PowerShell, pare-feu ; ne jamais servir un dossier avec `.env`/`.git` ; mineurs : « grâce à cette norme », TCP, localhost = nom, réserve sur 0.0.0.0, nuance d'interface, PowerShell retiré, `>`/`<` = en-têtes, `-i` sourcé, deux blocs de sortie, message curl stable, « si c'est un script Python », changer de port à deux endroits, Windows 10 retiré du mini-exercice, extrait marqué `…`, clés JSON en anglais, schéma, date_publication WSL.
Non fait : glossaire (pour le mainteneur) ; licences Microsoft Learn et curl à confirmer ; isolation des clients Wi-Fi (pas de source).

## Contrôles
contenu.py --lecon --executer : 0 bloquant, 0 alerte (≈ 1 900 mots). sources.py : 0 bloquant, 0 alerte.
