# Journal de fabrication — 0.1 / executer-script

## Plan

- **Décisions** :
  - Fil rouge conservé : Fatou et Ibrahima à Sandaga (Dakar), avec Awa à Bafoussam et Koffi à Abidjan pour varier.
  - Prise en compte de l'environnement d'Awa (Ubuntu/WSL sous Windows 10) : distinction claire entre `python` (dans `.venv`), `python3` (hors `.venv` sous Linux/WSL) et `py` (Windows natif).
  - Ajout de `Ctrl+C` (`KeyboardInterrupt`), des règles PEP 8 de nommage, de l'encodage UTF-8 par défaut, et des options `-c` et `-i` pour faire le pont vers `mode-interactif`.
- **Écarté** :
  - `python -m` (les modules seront vus bien plus tard, au chapitre 9 et 17).
  - Les arguments `sys.argv` (vus au chapitre 18/19).
- **Doutes** : aucun.

## Rédaction

- **Structure** : problème (tableau de Fatou à sauvegarder), cycle en 3 étapes + schéma SVG, mécanisme de l'interpréteur en 4 temps (avec analogie de la recette de thiéboudienne et sa limite), règles de nommage, options `-c`/`-i`, 3 exemples progressifs, 3 erreurs fréquentes, 2 mini-exercices (dont un avec écriture de code), À retenir.
- **Schéma SVG** : `assets/executer-script-schema.svg` en `viewBox="0 0 360 356"`, texte >= 14 px, couleurs moyennes lisibles sur fond clair et sombre.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Par défaut, Python lit les fichiers sources en UTF-8. » | f4 |
| « Par défaut, VS Code ne sauvegarde pas tes changements tout seul. » | f11 |
| « Tu dois appuyer sur Ctrl+S sous Windows et Linux, ou sur Cmd+S sur macOS. » | f11 |
| « Un petit point rond à côté du nom signale des modifications non enregistrées. » | f12 |
| « Tu peux aussi activer Auto Save dans le menu File de VS Code. » | f13 |
| « Hors environnement virtuel sous Ubuntu (WSL) ou Linux, la commande s'appelle souvent python3. » | f5 |
| « Python 3 évite ainsi tout conflit avec l'ancien Python 2. » | f5 |
| « Sous Windows natif, tu peux aussi utiliser py etal.py si le lanceur py.exe est installé. » | f6 |
| « Quand l'interpréteur Python reçoit un nom de fichier en argument, il lit ce fichier et exécute son script. » | f1 |
| « Python distingue deux grandes familles d'erreurs : les erreurs de syntaxe et les exceptions. » | f8 |
| « Une ligne bien écrite peut quand même échouer pendant l'exécution : c'est une exception… » | f9 |
| « Ce raccourci envoie une interruption utilisateur, qui lève l'exception KeyboardInterrupt… » | f10 |
| « Selon PEP 8 (le guide de style officiel de Python), les noms de modules suivent cette règle. » | f14 |
| « PEP 8 autorise le tiret bas pour la lisibilité. » | f14 |
| « Pour ses identifiants (dont les noms de modules importés), la bibliothèque standard n'utilise que des caractères ASCII… » | f7 |
| « L'option -c lance une instruction Python directement depuis le terminal. » | f2 |
| « On entoure l'instruction de guillemets doubles pour que le shell ne découpe pas les espaces. » | f15 |
| « En tapant python -i etal.py, Python exécute le script, puis ouvre aussitôt le mode interactif. » | f3 |
