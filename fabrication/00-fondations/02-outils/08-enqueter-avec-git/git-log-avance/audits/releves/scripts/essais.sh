source <dossier-temporaire>/outils/commun.sh
cd ~/kara-git-log-avance
echo "=== FORMAT"
r 'git log --format="%h %as %an : %s"'
echo "=== AUTHOR"
r 'git log --oneline --author="Aïcha"'
r 'git log --oneline --author=aicha'
r 'git log --oneline --author=Diallo'
echo "=== DATES"
r 'git log --oneline --since="2026-12-05" --until="2026-12-16"'
r 'git log --format="%h %as %an : %s" --since="2026-12-05" --until="2026-12-16"'
echo "=== GREP"
r 'git log --oneline --grep="prix"'
r 'git log --oneline --grep="Prix"'
r 'git log --oneline -i --grep="Prix"'
echo "=== AND/OR"
r 'git log --oneline --author="Koffi" --grep="prix"'
r 'git log --oneline --author="Koffi" --author="Aïcha"'
r 'git log --oneline --grep="prix" --grep="contact"'
echo "=== S"
r 'git log --oneline -S "800 FCFA"'
r 'git log --oneline -S "Savon"'
r 'git log --oneline -G "Savon"'
r 'git log --oneline -S "FCFA"'
echo "=== PATH"
r 'git log --oneline -- catalogue.md'
r 'git log --oneline --follow -- catalogue.md'
r 'git log --oneline catalogue.md'
r 'git log --oneline produits.md'
r 'git log --oneline -- produits.md'
r 'git log --oneline --follow -- catalogue.md contact.md'
