cd ~/kara-fusionner
git switch -c page-contact
echo "Contact : Kara, Togo" > contact.md
git add contact.md
git commit -m "Ajout de la page contact"
git switch main
git merge page-contact
git log --oneline --graph
git branch -d page-contact
