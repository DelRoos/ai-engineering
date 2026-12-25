# Tableau des faits — priorite-operateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand une expression contient plusieurs opérateurs, Python suit des règles strictes pour choisir par où commencer. | `python-expressions` | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 18% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 9% |
| 2 | Dans , la multiplication passe avant l'addition . | `python-expressions` | f7 | Python evaluates expressions from left to right. Notice that while evaluating an assignment, the right-hand side is evaluated before the left-hand side. | 25% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| 3 | ### Les cinq niveaux de priorité à connaître Pour les calculs courants sur les nombres, Python classe les opérateurs sur cinq niveaux. | `python-expressions` | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 40% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 20% |
| 4 | Ils vont du niveau le plus fort au niveau le plus faible : 1. | `python-expressions` | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 25% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 25% |
| 5 | Les parenthèses : tout ce qui est entre parenthèses est calculé en premier. | `python-expressions` | f8 | Binding or parenthesized expression, list display, dictionary display, set display | 40% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| 6 | Les parenthèses : tout ce qui est entre parenthèses est calculé en premier. | `python-tutorial-intro` | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 20% |
| | |  | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 0% |
| 7 | La puissance : elle passe avant , , , , , et avant un signe à sa gauche. | `python-expressions` | f7 | Python evaluates expressions from left to right. Notice that while evaluating an assignment, the right-hand side is evaluated before the left-hand side. | 40% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 20% |
| 8 | Les signes unaires et : le signe plus ou moins collé devant un nombre. | `python-expressions` | f6 | The power operator binds more tightly than unary operators on its left; it binds less tightly than unary operators on its right. | 14% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| 9 | Les multiplications et divisions , , , : elles ont toutes le même niveau de priorité. | `python-expressions` | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 50% |
| | |  | f8 | Binding or parenthesized expression, list display, dictionary display, set display | 33% |
| 10 | L'addition et la soustraction , : elles passent en dernier parmi ces opérations. | `python-expressions` | f5 | Apart from the power operator, there are only two levels, one for multiplicative operators and one for additive operators: | 17% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| 11 | Lors d'une affectation avec , Python calcule d'abord toute l'expression à droite du . | `python-expressions` | f7 | Python evaluates expressions from left to right. Notice that while evaluating an assignment, the right-hand side is evaluated before the left-hand side. | 33% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 11% |
| 12 | Il range ensuite le résultat dans la variable à gauche. | `python-expressions` | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 20% |
| | |  | f6 | The power operator binds more tightly than unary operators on its left; it binds less tightly than unary operators on its right. | 20% |
| 13 | La division renvoie toujours un résultat de type . | `python-tutorial-intro` | f9 | Division (/) always returns a float. | 60% |
| | |  | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 0% |
| 14 | Pour presque tous les opérateurs arithmétiques ( , , , , , ), Python regroupe de gauche à droite. | `python-expressions` | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 38% |
| | |  | f7 | Python evaluates expressions from left to right. Notice that while evaluating an assignment, the right-hand side is evaluated before the left-hand side. | 38% |
| 15 | La puissance forme une grande exception. | `python-expressions` | f5 | Apart from the power operator, there are only two levels, one for multiplicative operators and one for additive operators: | 25% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| 16 | L'opérateur se regroupe de droite à gauche. | `python-expressions` | f6 | The power operator binds more tightly than unary operators on its left; it binds less tightly than unary operators on its right. | 75% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 50% |
| 17 | ### Le rôle des parenthèses : forcer et clarifier Les parenthèses servent à grouper une partie d'un calcul. | `python-tutorial-intro` | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 33% |
| | |  | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 0% |
| 18 | Comme elles occupent le niveau le plus élevé, Python calcule d'abord leur contenu. | `python-expressions` | f8 | Binding or parenthesized expression, list display, dictionary display, set display | 33% |
| | |  | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 11% |
| 19 | En réalité, Python affiche . | `python-tutorial-intro` | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 0% |
| | |  | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 0% |
| 20 | Parce que l'opérateur est plus prioritaire que le signe moins placé à sa gauche. | `python-expressions` | f6 | The power operator binds more tightly than unary operators on its left; it binds less tightly than unary operators on its right. | 43% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 14% |
| 21 | Parce que l'opérateur est plus prioritaire que le signe moins placé à sa gauche. | `python-tutorial-intro` | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 43% |
| | |  | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 0% |
| 22 | Python lit donc comme . | `python-tutorial-intro` | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 25% |
| | |  | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 0% |
| 23 | En revanche, si le signe moins est à droite de , il s'applique avant la puissance. | `python-expressions` | f6 | The power operator binds more tightly than unary operators on its left; it binds less tightly than unary operators on its right. | 29% |
| | |  | f7 | Python evaluates expressions from left to right. Notice that while evaluating an assignment, the right-hand side is evaluated before the left-hand side. | 29% |
| 24 | Par exemple, est lu comme et donne . | `python-expressions` | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 0% |
| 25 | Pour élever un nombre négatif au carré, entoure-le toujours de parenthèses : donne bien . | `python-tutorial-intro` | f9 | Division (/) always returns a float. | 22% |
| | |  | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 11% |
| 26 | Cause : la division est plus prioritaire que l'addition . | `python-expressions` | f3 | The following table summarizes the operator precedence in Python, from highest precedence (most binding) to lowest precedence (least binding). | 0% |
| | |  | f4 | Operators in the same box have the same precedence. Unless the syntax is explicitly given, operators are binary. Operators in the same box group left to right (except for exponentiation and conditional expressions, whic… | 0% |
| 27 | Cause : l'opérateur passe avant le signe moins unaire placé à sa gauche. | `python-tutorial-intro` | f2 | Since ** has higher precedence than -, -3**2 will be interpreted as -(3**2) and thus result in -9. To avoid this and get 9, you can use (-3)**2. | 44% |
| | |  | f1 | the operators +, -, * and / can be used to perform arithmetic; parentheses (()) can be used for grouping. | 0% |

## Termes en gras absents du glossaire

- expression
- priorité des opérateurs
- associativité

## Sorties de commande sans date de relevé

- aucune
