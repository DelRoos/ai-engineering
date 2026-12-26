cd ~/kara-fusionner
git switch -c page-equipe
echo "Équipe" > equipe.md
git add equipe.md
git commit -m "Ajout de la page équipe"
git switch main
echo "Tél. : 90 00 00 00" >> contact.md
git add contact.md
git commit -m "Ajout du téléphone"
GIT_EDITOR=true git merge page-equipe
git log -1 --format=%s
