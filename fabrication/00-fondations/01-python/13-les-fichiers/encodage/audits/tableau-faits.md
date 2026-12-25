# Tableau des faits — encodage

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Depuis Python 3.0, ce type stocke des caractères Unicode. | `python-doc-unicode-en` | f2 | Since Python 3.0, the language’s str type contains Unicode characters | 100% |
| | |  | f1 | The rules for translating a Unicode string into a sequence of bytes are called a character encoding, or just an encoding. | 33% |
| 2 | La règle qui relie chaque caractère à une suite d'octets s'appelle un **encodage** (*encoding*). | `python-doc-unicode-en` | f1 | The rules for translating a Unicode string into a sequence of bytes are called a character encoding, or just an encoding. | 44% |
| | |  | f13 | 'replace' (use U+FFFD, REPLACEMENT CHARACTER) | 11% |
| 3 | L'encodage , utilisé principalement sous Windows, est limité à 256 valeurs. | `python-doc-codecs-en` | f5 | encodings/cp1252.py (which is an encoding that is used primarily on Windows) | 62% |
| | |  | f6 | All of these encodings can only encode 256 of the 1114112 code points defined in Unicode. | 12% |
| 4 | Il ne peut coder que 256 des 1 114 112 points de code définis par Unicode. | `python-doc-codecs-en` | f6 | All of these encodings can only encode 256 of the 1114112 code points defined in Unicode. | 56% |
| | |  | f7 | There’s another encoding that is able to encode the full range of Unicode characters: UTF-8. | 11% |
| 5 | UTF-8 peut encoder toute la plage des caractères Unicode, sans exception. | `python-doc-codecs-en` | f7 | There’s another encoding that is able to encode the full range of Unicode characters: UTF-8. | 62% |
| | |  | f18 | U-00000000 … U-0000007F 0xxxxxxx U-00000080 … U-000007FF 110xxxxx 10xxxxxx U-00000800 … U-0000FFFF 1110xxxx 10xxxxxx 10xxxxxx U-00010000 … U-0010FFFF 11110xxx 10xxxxxx 10xxxxxx 10xxxxxx | 38% |
| 6 | Les caractères accentués courants comme ou prennent deux octets, et d'autres symboles en prennent trois ou quatre. | `python-doc-codecs-en` | f6 | All of these encodings can only encode 256 of the 1114112 code points defined in Unicode. | 9% |
| | |  | f7 | There’s another encoding that is able to encode the full range of Unicode characters: UTF-8. | 9% |
| 7 | UTF-8 est aujourd'hui le standard moderne par défaut, recommandé par la documentation officielle. | `python-doc-inputoutput-313-en` | f8 | Because UTF-8 is the modern de-facto standard, encoding="utf-8" is recommended unless you know that you need to use a different encoding. | 38% |
| | |  | f10 | You can not specify encoding when opening file in binary mode. | 0% |
| 8 | En Python 3.13 (et jusqu'en 3.14), ce choix dépend du système via . | `python-doc-functions-313-en` | f3 | In text mode, if encoding is not specified the encoding used is platform-dependent: locale.getencoding() is called to get the current locale encoding. | 50% |
| | |  | f12 | 'strict' to raise a ValueError exception if there is an encoding error. The default value of None has the same effect. | 0% |
| 9 | Sous Unix (Linux, macOS), lit l'encodage de la locale du système, souvent UTF-8. | `python-doc-locale-en` | f4 | On Windows, return the ANSI code page. | 30% |
| 10 | Sous Windows, elle renvoie la table locale du système (appelée page de code ANSI), souvent . | `python-doc-locale-en` | f4 | On Windows, return the ANSI code page. | 73% |
| 11 | Sous Windows, elle renvoie la table locale du système (appelée page de code ANSI), souvent . | `python-doc-codecs-en` | f5 | encodings/cp1252.py (which is an encoding that is used primarily on Windows) | 18% |
| | |  | f6 | All of these encodings can only encode 256 of the 1114112 code points defined in Unicode. | 9% |
| 12 | À partir de Python 3.15, UTF-8 devient l'encodage par défaut partout, grâce à la PEP 686. | `python-doc-functions-en` | f9 | Changed in version 3.15: UTF-8 is now the default encoding, instead of the platform-dependent locale encoding (PEP 686). | 80% |
| 13 | Tu n'omets ou ne changes ce paramètre que si tu sais devoir lire un autre encodage. | `python-doc-inputoutput-313-en` | f10 | You can not specify encoding when opening file in binary mode. | 12% |
| | |  | f8 | Because UTF-8 is the modern de-facto standard, encoding="utf-8" is recommended unless you know that you need to use a different encoding. | 0% |
| 14 | La documentation officielle de Python recommande explicitement pour tout nouveau code. | `python-doc-inputoutput-313-en` | f8 | Because UTF-8 is the modern de-facto standard, encoding="utf-8" is recommended unless you know that you need to use a different encoding. | 25% |
| | |  | f10 | You can not specify encoding when opening file in binary mode. | 0% |
| 15 | Python interdit de préciser un encodage en mode binaire, car il lit alors des octets bruts. | `python-doc-inputoutput-313-en` | f10 | You can not specify encoding when opening file in binary mode. | 27% |
| | |  | f8 | Because UTF-8 is the modern de-facto standard, encoding="utf-8" is recommended unless you know that you need to use a different encoding. | 18% |
| 16 | Python lève alors une exception **UnicodeDecodeError** (erreur de décodage Unicode). | `python-doc-exceptions-en` | f11 | Raised when a Unicode-related error occurs during decoding. It is a subclass of UnicodeError. | 50% |
| 17 | Avec , une suite d'octets invalide lève une exception, qui arrête le programme si rien ne l'attrape. | `python-doc-functions-313-en` | f12 | 'strict' to raise a ValueError exception if there is an encoding error. The default value of None has the same effect. | 22% |
| | |  | f3 | In text mode, if encoding is not specified the encoding used is platform-dependent: locale.getencoding() is called to get the current locale encoding. | 0% |
| 18 | Avec , Python remplace chaque octet invalide par le caractère de remplacement ( ). | `python-doc-unicode-en` | f13 | 'replace' (use U+FFFD, REPLACEMENT CHARACTER) | 43% |
| | |  | f2 | Since Python 3.0, the language’s str type contains Unicode characters | 14% |
| 19 | Avec , Python saute les octets invalides sans rien insérer à la place. | `python-doc-functions-313-en` | f14 | 'ignore' ignores errors. Note that ignoring encoding errors can lead to data loss. | 29% |
| | |  | f3 | In text mode, if encoding is not specified the encoding used is platform-dependent: locale.getencoding() is called to get the current locale encoding. | 14% |
| 20 | Comme le rappelle la documentation Python, ignorer les erreurs peut entraîner une perte silencieuse de données. | `python-doc-functions-313-en` | f14 | 'ignore' ignores errors. Note that ignoring encoding errors can lead to data loss. | 36% |
| | |  | f3 | In text mode, if encoding is not specified the encoding used is platform-dependent: locale.getencoding() is called to get the current locale encoding. | 9% |
| 21 | Les deux méthodes prennent et par défaut. | `python-doc-stdtypes-en` | f19 | encoding defaults to 'utf-8'; see Standard Encodings for possible values. errors controls how encoding errors are handled. If 'strict' (the default), a UnicodeError exception is raised. | 25% |
| | |  | f15 | Return the string encoded to bytes. | 0% |
| 22 | Décode les octets en dès l'entrée du programme, travaille uniquement en , puis encode en à la sortie. | `python-doc-unicode-en` | f13 | 'replace' (use U+FFFD, REPLACEMENT CHARACTER) | 10% |
| | |  | f1 | The rules for translating a Unicode string into a sequence of bytes are called a character encoding, or just an encoding. | 0% |

## Termes en gras absents du glossaire

- encodage
- bytes
- UnicodeDecodeError

## Sorties de commande sans date de relevé

- aucune
