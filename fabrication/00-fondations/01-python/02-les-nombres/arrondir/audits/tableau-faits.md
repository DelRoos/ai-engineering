# Tableau des faits — arrondir

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Arrondir un nombre avec La fonction arrondit un nombre à la précision que tu lui demandes. | `python-builtins` | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 43% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 29% |
| 2 | Si tu lui passes un seul argument, elle renvoie l'entier le plus proche. | `python-builtins` | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 43% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 29% |
| 3 | C'est l'usage le plus simple pour obtenir un montant rond en FCFA : Tu peux aussi lui donner un deuxième argument entier nommé . | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 13% |
| | |  | f4 | Any integer value is valid for ndigits (positive, zero, or negative). The return value is an integer if ndigits is omitted or None. Otherwise, the return value has the same type as number. | 7% |
| 4 | Cet argument fixe le nombre de chiffres conservés après la virgule. | `python-builtins` | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 50% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 25% |
| 5 | Quand tu omets (ou que tu passes ), renvoie toujours un entier ( ). | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 33% |
| | |  | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 17% |
| 6 | Quand tu donnes un entier pour , garde le type du nombre de départ. | `python-builtins` | f4 | Any integer value is valid for ndigits (positive, zero, or negative). The return value is an integer if ndigits is omitted or None. Otherwise, the return value has the same type as number. | 43% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 29% |
| 7 | L'argument accepte aussi les valeurs négatives. | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 0% |
| | |  | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 0% |
| 8 | Résumons comment choisit la précision et le type selon le second argument : - Sans (ou avec ), tu obtiens l'entier le plus proche, de type . | `python-builtins` | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 18% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 9% |
| 9 | Quand deux multiples sont à égale distance, choisit toujours le multiple pair. | `python-builtins` | f3 | if two multiples are equally close, rounding is done toward the even choice (so, for example, both round(0.5) and round(-0.5) are 0, and round(1.5) is 2). | 56% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 0% |
| 10 | Ainsi, et donnent tous les deux . | `python-builtins` | f3 | if two multiples are equally close, rounding is done toward the even choice (so, for example, both round(0.5) and round(-0.5) are 0, and round(1.5) is 2). | 50% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 0% |
| 11 | La plupart des nombres décimaux simples ne peuvent pas s'écrire exactement en base 2. | `python-builtins` | f5 | The behavior of round() for floats can be surprising: for example, round(2.675, 2) gives 2.67 instead of the expected 2.68. This is not a bug: it’s a result of the fact that most decimal fractions can’t be represented e… | 38% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 0% |
| 12 | Par exemple, renvoie au lieu de . | `python-builtins` | f5 | The behavior of round() for floats can be surprising: for example, round(2.675, 2) gives 2.67 instead of the expected 2.68. This is not a bug: it’s a result of the fact that most decimal fractions can’t be represented e… | 67% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 33% |
| 13 | Ce n'est pas un bug de Python. | `python-builtins` | f5 | The behavior of round() for floats can be surprising: for example, round(2.675, 2) gives 2.67 instead of the expected 2.68. This is not a bug: it’s a result of the fact that most decimal fractions can’t be represented e… | 33% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 0% |
| 14 | Pré-arrondir et avec ne rend pas vrai. | `python-floatingpoint` | f6 | Also, since the 0.1 cannot get any closer to the exact value of 1/10 and 0.3 cannot get any closer to the exact value of 3/10, then pre-rounding with round() function cannot help: >>> round(0.1, 1) + round(0.1, 1) + rou… | 50% |
| 15 | ### Mesurer un écart positif avec La fonction renvoie la **valeur absolue** (*absolute value*) d'un nombre. | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 73% |
| | |  | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 27% |
| 16 | Tu peux passer à un entier ( ) ou un nombre décimal ( ). | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 40% |
| | |  | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 20% |
| 17 | Elle accepte aussi des objets qui définissent cette opération ou des nombres complexes (dont elle renvoie la magnitude). | `python-builtins` | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 30% |
| | |  | f2 | Return number rounded to ndigits precision after the decimal point. If ndigits is omitted or is None, it returns the nearest integer to its input. | 10% |
| 18 | Python garde alors le type du nombre d'origine. | `python-builtins` | f4 | Any integer value is valid for ndigits (positive, zero, or negative). The return value is an integer if ndigits is omitted or None. Otherwise, the return value has the same type as number. | 33% |
| | |  | f1 | Return the absolute value of a number. The argument may be an integer, a floating-point number, or an object implementing __abs__(). If the argument is a complex number, its magnitude is returned. | 17% |

## Termes en gras absents du glossaire

- valeur absolue

## Sorties de commande sans date de relevé

- aucune
