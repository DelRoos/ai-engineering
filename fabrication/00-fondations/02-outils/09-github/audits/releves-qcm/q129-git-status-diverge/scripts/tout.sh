# Copie de github/audits/releves/scripts/tout.sh (leçon 9.3), arrêtée après le pull refusé, avec git status en plus (QCM q129).
source "$(dirname "$0")/env.sh"
G=$D/github/koffi-kara-exemple
URL=git@github.com:koffi-kara-exemple/site-karite.git
pc_koffi() { export HOME=$D/home; }
pc_aicha() { export HOME=$D/home-aicha; }
mkdir -p $D/home $D/home-aicha $G
echo "=== GITHUB (non montré : dépôt vide créé sur « GitHub »)"
git init -q --bare -b main $G/site-karite.git && echo "bare ok"

echo "=== SETUP (PC de Koffi)"
pc_koffi
r cd \~
r git init -b main kara-github
r cd kara-github
koffi
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md'
r git add README.md catalogue.md
r git commit -m '"Site de la coopérative de Kara"'
r git log --oneline

echo "=== EX1 (PC de Koffi)"
r cd \~/kara-github
r git remote add origin $URL
r git remote -v
r git push -u origin main
r git status

echo "=== EX2a (PC d'Aïcha)"
pc_aicha
r cd \~
r git clone $URL
r cd site-karite
aicha
r git log --oneline
r git remote -v
r 'echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md'
r git add horaires.md
r git commit -m '"Horaires du marché"'
r git push

echo "=== EX2b (PC de Koffi)"
pc_koffi
r cd \~/kara-github
r git pull
r git log --oneline

echo "=== EX3a (PC d'Aïcha : contact, poussé en premier)"
pc_aicha
r cd \~/site-karite
r 'echo "Contact : cooperative-kara@example.com" > contact.md'
r git add contact.md
r git commit -m '"Page contact"'
r git push

echo "=== EX3b (PC de Koffi : savon)"
pc_koffi
r cd \~/kara-github
r 'echo "Savon au karité : 800 FCFA" >> catalogue.md'
r git add catalogue.md
r git commit -m '"Ajout du savon au catalogue"'
r git push
echo "=== EX3c"
r git pull
echo "=== Q129 (git status juste après le pull refusé)"
r git status
echo "=== FIN"
r git --version
