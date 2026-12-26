. "$(dirname "$0")/env.sh"
cd ~ && rm -rf kara-koffi && mkdir kara-koffi && cd kara-koffi
git init -q -b main; git config user.name "Koffi Mensah"; git config user.email "koffi@example.com"
echo "# Coopérative de karité de Kara" > README.md; git add README.md; git commit -q -m "Ajoute le README du site"
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md; git add catalogue.md; git commit -q -m "modif"
echo "Beurre brut : 2 750 FCFA/kg" > catalogue.md; git add catalogue.md; git commit -q -m "correction"
echo "Contact : Kara, Togo" > contact.md; git add contact.md; git commit -q -m "update"
p "git log --oneline"
H=$(git log --format=%h -1 HEAD~1)
p "git show $H"
