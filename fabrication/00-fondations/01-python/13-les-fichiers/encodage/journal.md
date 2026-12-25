# Journal de production — `0.1/encodage`

## Recherche

- Consultation de la documentation officielle Python 3 (`howto/unicode.html`, `3.13/library/functions.html`, `3/library/functions.html`, `3.13/tutorial/inputoutput.html`, `library/codecs.html`, `library/exceptions.html`, `library/locale.html`, `library/stdtypes.html`).
- Point de vigilance vérifié : jusqu'à Python 3.14, `open()` sans `encoding` utilise `locale.getencoding()` (UTF-8 sous Linux/macOS, page de code ANSI comme `cp1252` sous Windows). À partir de Python 3.15 (PEP 686), UTF-8 devient l'encodage par défaut partout.

## Plan

- **Décisions** : centrer la leçon sur la séparation entre texte Unicode (`str`) et octets (`bytes`), l'usage systématique de `encoding="utf-8"` dans `open()`, le diagnostic de `UnicodeDecodeError` (`errors="replace"` / `"ignore"`), et les méthodes `.encode()` / `.decode()`.
- **Écarté** : `utf-8-sig` (BOM), `utf-16`, `utf-32`, `codecs.StreamRecoder` et `surrogateescape` (trop avancés pour ce niveau).
- **Doutes** : aucun ; les comportements de Python 3.13 et 3.15 sont sourcés dans la documentation officielle.

## Rédaction

- **Structure** : problème de départ avec Fatou et Ibrahima (Sandaga, Dakar), mécanisme en 5 étapes avec analogie des tables A/B, schéma SVG (`str` -> `bytes` -> `utf-8` vs `cp1252`), 4 exemples progressifs (encodage en octets, `open()` avec `encoding="utf-8"`, `errors="replace"`/`"ignore"`, `UnicodeDecodeError`), 2 erreurs fréquentes, 2 mini-exercices (bambara `"Anw bɛɛ"` et réparation d'octets `cp1252`), section « À retenir ».
- **Écarté** : un bloc `open(..., "w")` dans les exemples exécutables, car l'écriture dans un fichier est vue dans la leçon suivante (`ecrire-fichier`). L'exemple de lecture avec `open()` est donc marqué `{/* ne pas exécuter : lit un fichier local absent ici */}`.
- **Doutes** : aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Depuis Python 3.0, ce type `str` stocke des caractères Unicode » | f2 |
| « La règle qui relie chaque caractère à une suite d'octets s'appelle un encodage » | f1 |
| « L'encodage `cp1252`, utilisé principalement sous Windows… » | f5 |
| « …est limité à 256 caractères » / « …ne peut pas représenter le reste du monde » | f6 |
| « UTF-8 peut encoder toute la plage des caractères Unicode, sans exception » | f7 |
| « UTF-8 est aujourd'hui le standard de fait… » | f8 |
| « En Python 3.13 et dans les versions précédentes, ce choix dépend du système » | f3 |
| « Python appelle `locale.getencoding()` pour demander l'encodage du système » | f3 |
| « Sous Windows, `locale.getencoding()` renvoie la page de code ANSI du système » | f4, f5 |
| « À partir de Python 3.15, UTF-8 devient l'encodage par défaut partout » | f9 |
| « …passe toujours `encoding="utf-8"` à `open()` » | f8 |
| « La documentation officielle de Python recommande explicitement `encoding="utf-8"` » | f8 |
| « Python interdit de préciser un encodage en mode binaire » | f10 |
| « Python lève alors une exception UnicodeDecodeError » | f11 |
| « Avec `"strict"`, la moindre suite d'octets invalide arrête le programme » | f12 |
| « Avec `errors="replace"`, Python remplace chaque octet invalide par `` » | f13 |
| « Avec `errors="ignore"`, Python saute simplement les octets invalides » | f14 |
| « …ignorer les erreurs peut entraîner une perte silencieuse de données » | f14 |
| « La méthode `str.encode()` convertit une chaîne de caractères `str` en `bytes` » | f15 |
| « La méthode inverse `bytes.decode()` convertit des `bytes` en `str` » | f16 |
| « Décode les octets en `str` dès l'entrée du programme… » | f17 |
