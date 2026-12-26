# Relevé de la leçon github-pages (rejouer : bash tout.sh <dossier-temporaire>).
# Un dépôt nu local joue le rôle de GitHub.
set -e
B="$1"; export GIT_CONFIG_GLOBAL="$B/gitconfig" GIT_CONFIG_NOSYSTEM=1 HOME="$B/home"
rm -rf "$B/home/kara-github-pages" "$B/gh/kara-github-pages.git"
mkdir -p "$B/gh"; git init -q --bare -b main "$B/gh/kara-github-pages.git"
cd "$B/home"
git init -q -b main kara-github-pages
cd kara-github-pages
printf '%s\n' '# Coopérative de karité de Kara' '' 'Nous fabriquons du beurre de karité et du savon.' '' '- [Nos prix](prix.md)' > index.md
printf '%s\n' '# Nos prix' '' '- Beurre de karité : 2 500 FCFA le pot' '- Savon : 900 FCFA' '' '[Retour à l’accueil](index.md)' > prix.md
git add index.md prix.md
echo '$ git commit'; git commit -m "Pages du site de la coopérative"
echo '$ ls'; ls
git remote add origin "$B/gh/kara-github-pages.git"
echo '$ git push -u origin main'; git push -u origin main
echo '=== Erreur : lien qui commence par /'
printf '%s\n' '# Nous trouver' '' 'Au marché de Kara, le samedi, de 7 h à 13 h.' > contact.md
echo '- [Nous trouver](/contact.html)' >> index.md
echo '$ grep -rn --include="*.md" "](/" .'; grep -rn --include="*.md" "](/" .
sed -i.bak 's|(/contact.html)|(contact.md)|' index.md; rm index.md.bak
echo '$ grep -rn --include="*.md" "](/" . (après correction)'; grep -rn --include="*.md" "](/" . || echo "(aucune ligne, code $?)"
echo '$ cat index.md'; cat index.md
git add index.md contact.md; git commit -m "Page Nous trouver"
echo '$ git push'; git push
echo '=== Mini-exercice 2'
mkdir marches
echo '# Marché de Kara' > marches/kara.md
echo '[Retour à l’accueil](../index.md)' >> marches/kara.md
echo '- [Le marché de Kara](marches/kara.md)' >> index.md
echo '$ grep -rn --include="*.md" "](/" .'; grep -rn --include="*.md" "](/" . || echo "(aucune ligne, code $?)"
git add index.md marches/kara.md
echo '$ git commit'; git commit -m "Page du marché de Kara"
echo '$ git push'; git push
echo '$ cat index.md'; cat index.md
echo '$ git push (sans nouveau commit)'; git push
echo '$ git status'; git status
