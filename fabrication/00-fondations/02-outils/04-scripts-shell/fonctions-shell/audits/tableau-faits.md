# Tableau des faits — fonctions-shell

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En bash, c'est le rôle d'une **fonction** (*function*). | `bash-functions` | f4 | When a function is executed, the arguments to the function become the positional parameters during its execution (see Positional Parameters). The special parameter ‘#’ that expands to the number of positional parameters… | 50% |
| | |  | f8 | When executed, the exit status of a function is the exit status of the last command executed in the body. | 50% |
| 2 | ### Déclarer et appeler une fonction bash Une fonction regroupe plusieurs commandes pour les exécuter plus tard en tapant simplement son nom. | `bash-functions` | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 17% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 17% |
| 3 | Elle s'exécute dans le shell en cours, sans lancer un nouveau processus. | `bash-functions` | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 67% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 17% |
| 4 | La syntaxe standard s'écrit avec le nom suivi de parenthèses vides et d'accolades : . | `bash-functions` | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 12% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 0% |
| 5 | Le mot-clé devant le nom reste facultatif. | `bash-functions` | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 33% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 17% |
| 6 | Tu appelles ensuite la fonction comme une commande ordinaire, sans écrire de parenthèses après son nom. | `bash-functions` | f9 | If the builtin command return is executed in a function, the function completes and execution resumes with the next command after the function call. | 30% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 20% |
| 7 | Bash impose deux règles strictes autour des accolades. | `bash-functions` | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 14% |
| | |  | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 14% |
| 8 | D'abord, laisse un espace ou un retour à la ligne juste après et juste avant . | `bash-functions` | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 25% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 25% |
| 9 | Ensuite, termine la dernière commande du bloc par un retour à la ligne ou un point-virgule. | `bash-functions` | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 44% |
| | |  | f8 | When executed, the exit status of a function is the exit status of the last command executed in the body. | 22% |
| 10 | Pendant la fonction, bash place ces valeurs dans les **paramètres positionnels** (*positional parameters*) : , , etc. Le paramètre spécial indique le nombre d'arguments reçus par la fonction. | `bash-functions` | f4 | When a function is executed, the arguments to the function become the positional parameters during its execution (see Positional Parameters). The special parameter ‘#’ that expands to the number of positional parameters… | 44% |
| | |  | f5 | When a function completes, the values of the positional parameters and the special parameter ‘#’ are restored to the values they had prior to the function’s execution. | 38% |
| 11 | Au-delà de neuf arguments, entoure le numéro d'accolades, comme . | `bash-positional` | f18 | When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. | 14% |
| 12 | Une fois la fonction terminée, bash restaure automatiquement les valeurs de , et du script principal. | `bash-functions` | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 22% |
| | |  | f5 | When a function completes, the values of the positional parameters and the special parameter ‘#’ are restored to the values they had prior to the function’s execution. | 22% |
| 13 | En revanche, garde toujours le nom du script, pas celui de la fonction. | `bash-functions` | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 29% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 29% |
| 14 | Si une fonction crée ou modifie une variable, ce changement reste actif dans tout le script après son appel. | `bash-functions` | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 18% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 18% |
| 15 | Pour éviter ce piège, déclare tes variables internes avec le mot-clé **local**. | `bash-functions` | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 38% |
| | |  | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 25% |
| 16 | Ce mot-clé ne s'utilise qu'à l'intérieur d'une fonction ; l'écrire dehors provoque une erreur. | `bash-builtins` | f10 | local can only be used within a function; it makes the variable name have a visible scope restricted to that function and its children. It is an error to use local when not within a function. | 36% |
| 17 | Une variable déclarée avec n'existe que dans cette fonction et dans les sous-fonctions qu'elle appelle. | `bash-builtins` | f10 | local can only be used within a function; it makes the variable name have a visible scope restricted to that function and its children. It is an error to use local when not within a function. | 62% |
| 18 | Si une variable globale porte déjà le même nom, la variable la masque temporairement. | `bash-functions` | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 50% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 0% |
| 19 | Dès que la fonction se termine, la variable globale retrouve sa valeur d'origine intacte. | `bash-functions` | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 22% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 11% |
| 20 | L'instruction arrête immédiatement la fonction et rend la main au script juste après l'appel. | `bash-functions` | f9 | If the builtin command return is executed in a function, the function completes and execution resumes with the next command after the function call. | 40% |
| | |  | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 20% |
| 21 | Sans explicite, la fonction renvoie le statut de la dernière commande qu'elle a exécutée. | `bash-functions` | f8 | When executed, the exit status of a function is the exit status of the last command executed in the body. | 62% |
| | |  | f9 | If the builtin command return is executed in a function, the function completes and execution resumes with the next command after the function call. | 25% |
| 22 | Il renvoie un code entier entre et . | `bash-exit-status` | f13 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 25% |
| | |  | f14 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 25% |
| 23 | Il renvoie un code entier entre et . | `bourne-builtins` | f11 | Stop executing a shell function or sourced file and return the value n to its caller. | 25% |
| | |  | f12 | If n is supplied, the return value is its least significant 8 bits. | 0% |
| 24 | Si tu lui donnes un nombre plus grand, bash garde ses 8 bits de poids faible (modulo 256). | `bourne-builtins` | f12 | If n is supplied, the return value is its least significant 8 bits. | 27% |
| | |  | f11 | Stop executing a shell function or sourced file and return the value n to its caller. | 0% |
| 25 | En shell, signifie toujours un succès, et tout nombre de à signale une erreur. | `bash-exit-status` | f14 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 25% |
| | |  | f13 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 12% |
| 26 | Tu le récupères aussitôt dans la variable spéciale , ou tu testes directement l'appel dans un . | `bash-exit-status` | f13 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 0% |
| | |  | f14 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 0% |
| 27 | L'appelant capture ensuite cette sortie grâce à une **substitution de commande** (*command substitution*), écrite . | `bash-command-substitution` | f16 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 44% |
| | |  | f17 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 22% |
| 28 | Il retire aussi les retours à la ligne finaux. | `bash-command-substitution` | f16 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 60% |
| | |  | f17 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 0% |
| 29 | Sinon, bash découpe le texte aux espaces et peut interpréter des caractères spéciaux. | `bash-command-substitution` | f16 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 11% |
| | |  | f17 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 11% |
| 30 | Puisque tourne dans un sous-shell, toute modification d'une variable globale à l'intérieur disparaît à la sortie. | `bash-command-substitution` | f16 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 25% |
| | |  | f17 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 0% |
| 31 | **Cause :** n'accepte qu'un entier entre et . | `bash-exit-status` | f13 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 20% |
| | |  | f14 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 0% |
| 32 | **Cause :** n'accepte qu'un entier entre et . | `bourne-builtins` | f11 | Stop executing a shell function or sourced file and return the value n to its caller. | 0% |
| | |  | f12 | If n is supplied, the return value is its least significant 8 bits. | 0% |
| 33 | **Cause :** Les accolades et doivent être séparées des commandes par des espaces ou des sauts de ligne. | `bash-functions` | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 67% |
| | |  | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 33% |
| 34 | De plus, sans , toute variable modifiée dans une fonction modifie la variable globale. | `bash-functions` | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 33% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 17% |
| 35 | Laisse un espace après et un ou un saut de ligne avant . | `bash-functions` | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 17% |
| | |  | f2 | When using the braces, the list must be terminated by a semicolon, a ‘&’, or a newline. | 17% |
| 36 | - Dans une fonction, , et contiennent les arguments de l'appel, sans écraser ceux du script. | `bash-functions` | f3 | Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script). | 29% |
| | |  | f4 | When a function is executed, the arguments to the function become the positional parameters during its execution (see Positional Parameters). The special parameter ‘#’ that expands to the number of positional parameters… | 29% |
| 37 | - Déclare tes variables internes avec pour ne pas modifier les variables globales. | `bash-functions` | f7 | For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the varia… | 40% |
| | |  | f1 | Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by blanks or newlines. | 20% |
| 38 | - Déclare tes variables internes avec pour ne pas modifier les variables globales. | `bash-builtins` | f10 | local can only be used within a function; it makes the variable name have a visible scope restricted to that function and its children. It is an error to use local when not within a function. | 0% |
| 39 | - renvoie uniquement un code de sortie entier ( pour succès, à pour erreur). | `bash-exit-status` | f14 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 43% |
| | |  | f15 | The exit status of the last command is available in the special parameter $? (see Special Parameters). | 29% |
| 40 | - renvoie uniquement un code de sortie entier ( pour succès, à pour erreur). | `bourne-builtins` | f11 | Stop executing a shell function or sourced file and return the value n to its caller. | 14% |
| | |  | f12 | If n is supplied, the return value is its least significant 8 bits. | 0% |
| 41 | - Pour renvoyer du texte, écris-le avec et capture-le avec . | `bash-command-substitution` | f16 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 0% |
| | |  | f17 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 0% |

## Termes en gras absents du glossaire

- paramètres positionnels
- local
- substitution de commande

## Sorties de commande sans date de relevé

- aucune
