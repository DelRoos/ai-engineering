# Relecture 1 de la leçon premier-programme — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Version relue : lecon.mdx après redaction-3. Les citations sont toutes trouvées mot pour mot, le code et le mini-exercice donnent la sortie annoncée. **Verdict : bonne base, non relue** (0 bloquant, 4 majeurs). Une seule correction est prévue : traite tout.

Note du pilote : le bloquant « sortie-differente » des essais 2 et 3 venait d'un défaut du pilote (encodage de la console Windows), corrigé. Tu as eu raison de garder les accents. Mais tu as modifié trois phrases pour échapper à « correction-vide » : la prochaine fois, ne change rien et écris au journal que le défaut vient de l'outil (consigne commune, règle 11).

## Majeur

1. **`print` sans parenthèses (l.43).** « Oublier les parenthèses provoque donc une SyntaxError » perd une condition : `print "Bonjour"` donne bien une SyntaxError, mais `print` seul ne produit aucune erreur et n'affiche rien (vérifié par exécution, Python 3.13). C'est le piège de la ligne vide de la l.24. Écrire : « sans parenthèses autour d'un texte (`print "Bonjour"`), Python affiche une SyntaxError. Écrire `print` seul n'affiche rien, sans aucun message. »
2. **SyntaxError ou NameError (l.41-46).** L'encadré annonce des « erreurs de syntaxe », puis deux pièges sur quatre donnent une NameError (`print(Dakar)`, `Print("Bonjour")`). Présente deux familles d'erreurs. Définis « syntaxe » (les règles d'écriture du langage). Pour la NameError, sans parler de variables : « sans guillemets, Python croit que `Dakar` désigne quelque chose qu'il connaît déjà, et il ne le trouve pas ».
3. **Montrer le symptôme (l.39-48).** Awa ne voit jamais à quoi ressemble une erreur à l'écran. Passe les pièges principaux en composants `<Erreur titre="…">` (docs/format-contenu.md : symptôme, cause, correction). Les messages se vérifient par exécution : écris dans un bloc `python` le code fautif et dans le bloc `text` suivant la sortie attendue (la dernière ligne du message suffit, par exemple `SyntaxError: unterminated string literal (detected at line 1)`) ; le pilote exécute et te renverra la vraie sortie. Si un bloc d'erreur ne doit pas tourner, marque-le `# ne pas exécuter`. Au besoin, renvoie à la leçon `erreurs-debutant` pour le reste.
4. **Glossaire.** Le pilote a ajouté au glossaire « appel », « interpréteur », « programme » et « script » (module 0.1). Emploie-les selon leur catégorie B (« un programme (*program*) »).

## Mineur

5. **« Appel » (l.9, l.15)** n'est jamais défini : définis-le à la l.9 (« écrire `print(...)`, c'est appeler la fonction : un appel (*call*) »).
6. **Apostrophe (l.13)** : dis que l'apostrophe et le guillemet simple `'` sont le même caractère, sur la même touche du clavier.
7. **Codage UTF-8 (l.13)** : Awa n'en a pas besoin. Dis simplement qu'elle peut écrire les accents directement ; si tu gardes UTF-8, garde la condition de f30 (l'éditeur enregistre le fichier en UTF-8) et définis le mot.
8. **l.5, quatre notions en quatre phrases** : « langage formel » est abstrait (« un langage aux règles strictes, que l'ordinateur peut suivre »). « Traduit en zéros et en uns » est inexact pour CPython : préfère « lit ce texte et exécute les ordres un par un » (f1). Les définitions de « programme » et « script » n'ont pas de source qui les donne : écris-les comme définitions du cours, sans renvoi.
9. **l.9** : la source dit « nearly all coders write [it] » : « un programme célèbre que presque tous les débutants écrivent ». Montre sa sortie dans un bloc `text`.
10. **l.15** : « Un appel vide `print()` affiche donc une ligne vide » : place la phrase juste après celle sur le saut de ligne (le « donc » découle de `end`).
11. **l.43** : retire l'historique de Python 3.0 et l'ancienne « instruction » `print` (inutile à Awa, mot non défini).
12. **l.45** : guillemets courbes : dis d'où ils viennent (texte copié depuis un traitement de texte ou une messagerie).
13. **Mini-exercice** : préviens qu'il ne faut pas d'espace à la fin du texte, puisque `print` ajoute l'espace entre les valeurs.
14. **Essayer sur papier** : rassure Awa (« c'est normal : tu lanceras ton premier programme à la leçon suivante ») ou dis où elle le fera.
15. **Langue du renvoi (l.88)** : la fiche de `print()` dans functions.html est en anglais : « (français, section print en anglais) ».
16. **Sources PSF** : le plan promettait de doubler Think Python (CC BY-NC-SA) par des sources PSF. Fais-le là où une page lue le permet (f26 pour l'apostrophe entre guillemets doubles).
