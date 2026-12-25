# Tableau des faits — terminal-bases

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Pourquoi Ctrl+C ne copie pas toujours Dans le terminal, les raccourcis et avaient déjà un sens avant l'arrivée du copier-coller. | `ubuntu-ligne-commande-doc` | f2 | Well, the Ctrl-V shortcut also has a special meaning in the terminal, and both of these were standardized long before copy-pasting arrived. Because of that, you have to add Shift in the terminal. | 38% |
| | |  | f3 | Try highlighting the content of your terminal with your mouse. Then press Ctrl-Shift-C. That text is now in your clipboard. | 31% |
| 2 | Dans le Terminal d'Ubuntu, il affiche alors , et la commande s'arrête. | `ubuntu-ligne-commande-doc` | f1 | Whenever you want to cancel a running command, you can press Ctrl-C. A strange piece of text appears, representing your keyboard shortcut, and the command is gone: | 33% |
| | |  | f2 | Well, the Ctrl-V shortcut also has a special meaning in the terminal, and both of these were standardized long before copy-pasting arrived. Because of that, you have to add Shift in the terminal. | 17% |
| 3 | PSReadLine, un module fourni en version 2.0.0 avec Windows PowerShell 5.1, gère la ligne que tu tapes. | `ms-psreadline` | f14 | v2.0.0 est fourni dans Windows PowerShell 5.1 | 44% |
| | |  | f15 | PSReadLine fonctionne avec l’hôte de console Windows par défaut, Terminal Windows et Visual Studio Code. | 22% |
| 4 | Il fonctionne dans la console habituelle de Windows. | `ms-psreadline` | f15 | PSReadLine fonctionne avec l’hôte de console Windows par défaut, Terminal Windows et Visual Studio Code. | 75% |
| | |  | f14 | v2.0.0 est fourni dans Windows PowerShell 5.1 | 25% |
| 5 | Sous Windows 10, ce mode de sélection, appelé Édition rapide (*Quick Edit*), est activé par défaut. | `ms-console-windows10` | f12 | This feature has been been around for a while but in Windows 10 it is now enabled by default. Quick Edit mode allows you to select text without having to Mark it first before you copy it. | 73% |
| | |  | f13 | The best new enhancement that the Command Prompt has received is the ability to use Copy and Paste (Ctrl+C, Ctrl+V) right within the command window. | 9% |
| 6 | La console copie ainsi si l'option *Enable Ctrl key shortcuts* est cochée dans ses propriétés. | `ms-console-windows10` | f13 | The best new enhancement that the Command Prompt has received is the ability to use Copy and Paste (Ctrl+C, Ctrl+V) right within the command window. | 50% |
| | |  | f32 | Check Enable Ctrl key shortcuts to copy and paste within the window as well as from the Command Prompt into other applications. | 50% |
| 7 | **Ctrl+C sans sélection.** PSReadLine copie seulement s'il y a une sélection ; sinon, il annule la ligne. | `ms-psreadline-fonctions` | f16 | Si le texte est sélectionné, copiez dans le Presse-papiers, sinon annulez la ligne. | 67% |
| | |  | f17 | Collez du texte à partir du Presse-papiers système. Mode Windows : <Ctrl+v>, <Shift+Insert> | 22% |
| 8 | La ligne reste affichée à l'écran, mais elle n'est pas lancée, et une nouvelle invite apparaît. | `ms-psreadline-fonctions` | f30 | Annulez l’entrée actuelle, en laissant l’entrée à l’écran, mais revenez à l’hôte afin que l’invite soit réévaluée. | 20% |
| | |  | f16 | Si le texte est sélectionné, copiez dans le Presse-papiers, sinon annulez la ligne. | 10% |
| 9 | **Coller.** Appuie sur , ou sur . | `ms-psreadline-fonctions` | f17 | Collez du texte à partir du Presse-papiers système. Mode Windows : <Ctrl+v>, <Shift+Insert> | 50% |
| | |  | f31 | L’entrée collée à l’aide de la méthode de collage de clic droit de l’application console est copiée dans la mémoire tampon d’entrée un caractère à la fois. La mémoire tampon d’entrée est passée à l’analyseur lorsqu’un c… | 50% |
| 10 | La console envoie le texte caractère par caractère, et PowerShell reçoit chaque ligne dès son retour à la ligne. | `ms-psreadline-fonctions` | f31 | L’entrée collée à l’aide de la méthode de collage de clic droit de l’application console est copiée dans la mémoire tampon d’entrée un caractère à la fois. La mémoire tampon d’entrée est passée à l’analyseur lorsqu’un c… | 70% |
| | |  | f16 | Si le texte est sélectionné, copiez dans le Presse-papiers, sinon annulez la ligne. | 20% |
| 11 | ### Copier et coller ailleurs **Terminal d'Ubuntu Desktop.** Sur un PC où Ubuntu est installé avec son bureau, ne sert pas à copier dans le Terminal. | `gnome-terminal-copier` | f9 | Les raccourcis de clavier standards, tels que Ctrl+C, ne peuvent pas être utilisés pour copier et coller du texte. | 30% |
| | |  | f7 | Sélectionnez les portions de texte que vous souhaitez copier, puis faites un clic droit sur la portion de texte et choisissez Copier. Vous pouvez aussi appuyer sur Maj+Ctrl+C. | 20% |
| 12 | Il faut ajouter : pour copier, pour coller, ou le clic droit puis « Copier » et « Coller ». | `gnome-terminal-copier` | f7 | Sélectionnez les portions de texte que vous souhaitez copier, puis faites un clic droit sur la portion de texte et choisissez Copier. Vous pouvez aussi appuyer sur Maj+Ctrl+C. | 57% |
| | |  | f8 | Faites un clic droit dans la fenêtre de Terminal et choisissez Coller. Vous pouvez aussi appuyer sur Maj+Ctrl+V. | 43% |
| 13 | Dans une application normale, comme ton navigateur, sans reste le bon raccourci. | `ubuntu-ligne-commande-doc` | f1 | Whenever you want to cancel a running command, you can press Ctrl-C. A strange piece of text appears, representing your keyboard shortcut, and the command is gone: | 0% |
| | |  | f2 | Well, the Ctrl-V shortcut also has a special meaning in the terminal, and both of these were standardized long before copy-pasting arrived. Because of that, you have to add Shift in the terminal. | 0% |
| 14 | et y sont une option à activer dans les propriétés de la console. | `ms-devblog-wsl-copier` | f33 | you’ll need to enable the “Use Ctrl+Shift+C/V as Copy/Paste” option in the Console “Options” properties page: | 100% |
| 15 | **Mac.** Dans Terminal, copier se fait avec , et coller avec . | `apple-terminal-raccourcis` | f10 | Copier Commande + C | 60% |
| | |  | f11 | Coller Commande + V | 60% |
| 16 | Tu apprends davantage en tapant les commandes toi-même. | `ubuntu-ligne-commande-doc` | f4 | To paste it into your terminal, you’ll have to press Ctrl-Shift-V. However, don’t overuse it! You’ll learn more if you type the commands yourself. | 33% |
| | |  | f5 | you can use the Up and Down keys to move back and forth through the history of commands you’ve used. | 17% |
| 17 | Appuie encore pour remonter plus loin, et sur la flèche Bas pour redescendre. | `ubuntu-ligne-commande-doc` | f5 | you can use the Up and Down keys to move back and forth through the history of commands you’ve used. | 14% |
| | |  | f1 | Whenever you want to cancel a running command, you can press Ctrl-C. A strange piece of text appears, representing your keyboard shortcut, and the command is gone: | 0% |
| 18 | PowerShell fait la même chose avec la flèche Haut. | `ms-psreadline-fonctions` | f18 | Remplacez l’entrée actuelle par l’élément « précédent » de l’historique PSReadLine. Mode Windows : <UpArrow> | 33% |
| | |  | f16 | Si le texte est sélectionné, copiez dans le Presse-papiers, sinon annulez la ligne. | 0% |
| 19 | Puis appuie sur . | `ubuntu-ligne-commande-doc` | f3 | Try highlighting the content of your terminal with your mouse. Then press Ctrl-Shift-C. That text is now in your clipboard. | 50% |
| | |  | f6 | You can then edit the command before you run it by moving the cursor left and right with the arrow keys, and removing the character to the left with Backspace or the one the cursor is on with Delete. | 50% |
| 20 | Dans PowerShell, les noms de commandes et les paths de fichiers se complètent ainsi. | `ms-tab-expansion` | f20 | Les noms de commande, les noms de paramètre, les valeurs d’argument et les chemins de fichier peuvent tous être complétés en appuyant sur la touche Tab. | 71% |
| 21 | Dans bash, le shell d'Ubuntu, tente aussi de compléter le texte avant le curseur. | `bash-manuel` | f26 | complete (TAB) Attempt to perform completion on the text before point. | 67% |
| | |  | f25 | Fetch the previous command from the history list, moving back in the list. This may also be bound to the up arrow key on some keyboards. | 11% |
| 22 | Dans PowerShell, propose la première fin possible, puis la suivante à chaque nouvel appui. | `ms-psreadline-fonctions` | f19 | Essayez de terminer le texte entourant le curseur avec la fin suivante disponible. Mode Windows : <Tab> | 20% |
| | |  | f30 | Annulez l’entrée actuelle, en laissant l’entrée à l’écran, mais revenez à l’hôte afin que l’invite soit réévaluée. | 10% |
| 23 | Sur Mac, appuyer deux fois sur affiche la liste des noms possibles. | `apple-terminal-raccourcis` | f34 | Afficher une liste de suggestions de noms complets de répertoire ou de fichier Sur une ligne de commande, saisir un ou plusieurs caractères, puis appuyer sur la touche Tab deux fois | 100% |
| | |  | f28 | Compléter un répertoire ou un nom de fichier Sur une ligne de commande, saisir un ou plusieurs caractères, puis appuyer sur la touche Tab | 25% |
| 24 | Microsoft donne l'exemple de , qui continue jusqu'à ce qu'on l'interrompe : l'arrête et quitte la commande. | `ms-ping` | f24 | Spécifie que le test ping continue à envoyer des messages de demande d'écho à la destination jusqu'à ce qu'ils soient interrompus. Pour interrompre et afficher les statistiques, appuyez sur CTRL+BREAK. Pour interrompre … | 40% |
| 25 | , et la commande disparaît. | `ubuntu-ligne-commande-doc` | f1 | Whenever you want to cancel a running command, you can press Ctrl-C. A strange piece of text appears, representing your keyboard shortcut, and the command is gone: | 50% |
| | |  | f6 | You can then edit the command before you run it by moving the cursor left and right with the arrow keys, and removing the character to the left with Backspace or the one the cursor is on with Delete. | 50% |
| 26 | Dans PowerShell, tape ou : ce sont deux alias de . | `ms-clear-host` | f23 | Windows PowerShell inclut les alias suivants pour Clear-Host: clear cls | 50% |
| | |  | f21 | La fonction Clear-Host supprime tout le texte de l’affichage actuel, y compris les commandes et la sortie qui peuvent avoir été accumulées. Une fois terminé, il affiche l’invite de commandes. | 25% |
| 27 | Cette commande efface tout le texte affiché, puis remontre l'invite. | `ms-clear-host` | f21 | La fonction Clear-Host supprime tout le texte de l’affichage actuel, y compris les commandes et la sortie qui peuvent avoir été accumulées. Une fois terminé, il affiche l’invite de commandes. | 75% |
| | |  | f22 | Clear-Host affecte uniquement l’affichage actuel. Il ne supprime pas les résultats enregistrés ni supprime les éléments de la session. | 0% |
| 28 | En revanche, elle ne touche qu'à l'affichage, pas à ta session : tes fichiers et ton dossier de travail ne bougent pas. | `ms-clear-host` | f22 | Clear-Host affecte uniquement l’affichage actuel. Il ne supprime pas les résultats enregistrés ni supprime les éléments de la session. | 22% |
| | |  | f21 | La fonction Clear-Host supprime tout le texte de l’affichage actuel, y compris les commandes et la sortie qui peuvent avoir été accumulées. Une fois terminé, il affiche l’invite de commandes. | 11% |
| 29 | Sous Linux, efface l'écran du terminal et, si possible, ce qu'il garde au-dessus quand tu fais défiler. | `clear-manuel` | f27 | clear clears your terminal's screen and its scrollback buffer, if | 33% |
| 30 | \| Geste \| Windows PowerShell \| Terminal d'Ubuntu Desktop \| Mac \| \| --- \| --- \| --- \| --- \| \| Copier \| sélection, puis \| \| \| \| Coller \| \| \| \| \| Commande précédente \| flèche Haut \| flèche Haut \| vo… | `apple-terminal-raccourcis` | f28 | Compléter un répertoire ou un nom de fichier Sur une ligne de commande, saisir un ou plusieurs caractères, puis appuyer sur la touche Tab | 30% |
| | |  | f34 | Afficher une liste de suggestions de noms complets de répertoire ou de fichier Sur une ligne de commande, saisir un ou plusieurs caractères, puis appuyer sur la touche Tab deux fois | 19% |
| 31 | efface tout jusqu'au début de la fenêtre. | `apple-terminal-raccourcis` | f29 | Effacer jusqu’au début Commande + K | 60% |
| | |  | f10 | Copier Commande + C | 0% |
| 32 | Rien n'est copié : dans ce Terminal, ne sert pas à copier. | `gnome-terminal-copier` | f7 | Sélectionnez les portions de texte que vous souhaitez copier, puis faites un clic droit sur la portion de texte et choisissez Copier. Vous pouvez aussi appuyer sur Maj+Ctrl+C. | 33% |
| | |  | f9 | Les raccourcis de clavier standards, tels que Ctrl+C, ne peuvent pas être utilisés pour copier et coller du texte. | 33% |
| 33 | Sans sélection, annule la ligne, sans la lancer. | `ms-psreadline-fonctions` | f16 | Si le texte est sélectionné, copiez dans le Presse-papiers, sinon annulez la ligne. | 50% |
| | |  | f30 | Annulez l’entrée actuelle, en laissant l’entrée à l’écran, mais revenez à l’hôte afin que l’invite soit réévaluée. | 25% |

## Termes en gras absents du glossaire

- Copier.
- Ctrl+C sans sélection.
- Coller.
- Terminal d'Ubuntu Desktop.

## Sorties de commande sans date de relevé

- aucune
