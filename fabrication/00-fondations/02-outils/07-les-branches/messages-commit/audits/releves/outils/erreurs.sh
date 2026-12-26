. "$(dirname "$0")/env.sh"
cd ~ && rm -rf kara-erreurs && mkdir kara-erreurs && cd kara-erreurs
git init -q -b main; git config user.name "Koffi Mensah"; git config user.email "koffi@example.com"
echo "Contact : Kara, Togo" > contact.md; git add contact.md; git commit -q -m "Ajoute la page contact de la coopérative"
echo "=== ERREUR 1 : message vide (nano referme sans rien ecrire)"
echo "Tél : +228 00 00 00 00" >> contact.md; git add contact.md
export GIT_EDITOR=true
p "git commit"
echo "code=$?"
p "git status -s"
git restore --staged contact.md; git restore contact.md
echo "=== ERREUR 2 : amend avec brouillon"
echo "Horaires : du lundi au samedi, de 8 h à 17 h" >> contact.md; git add contact.md
git commit -q -m "Ajoute les horraires du magasin"
echo "Idées pour la page d'accueil" > brouillon.md
p "git add brouillon.md"
p "git status -s"
p 'git commit --amend -m "Ajoute les horaires du magasin de Kara"'
p "git rm --cached brouillon.md"
p "git commit --amend"
p "git status -s"
p "git log --oneline"
