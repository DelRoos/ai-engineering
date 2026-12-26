. "$(dirname "$0")/env.sh"
cd ~ && rm -rf kara-messages-commit
echo "=== MISE EN PLACE"
p "mkdir kara-messages-commit"
cd kara-messages-commit
p "git init -b main"
echo "# Coopérative de karité de Kara" > README.md
p "git add README.md"
p 'git commit -m "Ajoute le README du site"'
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
p "git add catalogue.md"
p 'git commit -m "Ajoute le catalogue des prix"'
echo "=== EXEMPLE 2"
echo "Beurre brut : 2 750 FCFA/kg" > catalogue.md
p "git add catalogue.md"
export GIT_EDITOR=$R/outils/ecrire-message.sh MODELE_COPIE=$R/modele-ex2.txt MESSAGE=$R/outils/msg-prix.txt
p "git commit"
echo "--- modele vu dans nano :"; cat $R/modele-ex2.txt; echo "--- fin du modele"
p "git log -1"
p "git log --oneline"
echo "=== EXEMPLE 3"
echo "Contact : Kara, Togo" > contact.md
p "git add contact.md"
export MODELE_COPIE=$R/modele-ex3a.txt MESSAGE=$R/outils/msg-colle.txt
p "git commit"
p "git log --oneline"
export MODELE_COPIE=$R/modele-ex3b.txt MESSAGE=$R/outils/msg-amend.txt
p "git commit --amend"
echo "--- modele vu dans nano (amend) :"; cat $R/modele-ex3b.txt; echo "--- fin"
p "git log --oneline"
