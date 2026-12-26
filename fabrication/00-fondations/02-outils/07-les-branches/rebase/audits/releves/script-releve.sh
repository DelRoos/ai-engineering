export PS4='$ '
set -x
cd ~
mkdir kara-rebase
cd kara-rebase
git init -b main
echo "# Coopérative de karité de Kara" > accueil.md
echo "Ouvert de 8 h à 17 h." > horaires.md
git add accueil.md horaires.md
git commit -m "Créer l'accueil et les horaires"
git switch -c page-prix
echo "# Nos prix" > prix.md
git add prix.md
git commit -m "Ajouter la page des prix"
echo "Beurre de karité : 2 500 FCFA le kilo" >> prix.md
git add prix.md
git commit -m "Ajouter le prix du beurre"
git switch main
echo "# Contact" > contact.md
git add contact.md
git commit -m "Ajouter la page contact"
git log --oneline --graph --all
: ===== COPIES POUR LES ERREURS
cp -r ~/kara-rebase ~/err-sens
: ===== EX1
cd ~
cp -r kara-rebase kara-rebase-fusion
cd kara-rebase-fusion
git merge -m "Fusionner la branche page-prix" page-prix
git log --oneline --graph
: ===== EX2
cd ~/kara-rebase
git switch page-prix
git log --oneline
git rebase main
git log --oneline --graph --all
git switch main
git merge page-prix
: ===== EX3
git switch -c horaires-soir
echo "Ouvert de 8 h à 18 h." > horaires.md
git add horaires.md
git commit -m "Fermer à 18 h"
git switch main
echo "Ouvert de 7 h 30 à 17 h." > horaires.md
git add horaires.md
git commit -m "Ouvrir à 7 h 30"
git switch horaires-soir
git rebase main
git status
cat horaires.md
: ===== EX3 ABORT
git rebase --abort
git log --oneline -n 2
: ===== EX3 REDO
git rebase main
echo "Ouvert de 7 h 30 à 18 h." > horaires.md
: ===== continue sans add
git rebase --continue
git add horaires.md
git rebase --continue
git log --oneline --graph -n 3
: ===== ERREUR SENS
cd ~/err-sens
git log --oneline --all
git rebase page-prix
git log --oneline --graph --all
git reset --hard ORIG_HEAD
git log --oneline --graph --all
: ===== ERREUR UNSTAGED
cd ~/kara-rebase
git switch horaires-soir
git reset --hard HEAD~1
git log --oneline -n 1
echo "Fermé le dimanche." >> horaires.md
git rebase main
git add horaires.md
git rebase main
git restore --staged horaires.md
git restore horaires.md
echo "brouillon" > notes.txt
git status --short
git rebase main
