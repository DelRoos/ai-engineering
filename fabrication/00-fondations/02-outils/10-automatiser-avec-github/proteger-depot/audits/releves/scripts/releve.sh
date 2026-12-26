#!/usr/bin/env bash
# Relevés de la leçon 0.2/proteger-depot. Usage : bash releve.sh <dossier-temporaire>
# Le « GitHub » est un dépôt nu local ; un hook pre-receive joue la branche protégée.
set -u
T=$1; H=$T/home/awa; G=$T/github
rm -rf "$T/home" "$G"; mkdir -p "$H" "$G/koffi-kara-exemple"
export HOME=$H GIT_CONFIG_NOSYSTEM=1 LANG=C LC_ALL=C TZ=Africa/Lome GIT_PAGER=cat
git config --file "$H/.gitconfig" color.ui never
git config --file "$H/.gitconfig" init.defaultBranch main
git config --file "$H/.gitconfig" "url.$G/.insteadOf" "git@github.com:"
R=$G/koffi-kara-exemple/site-karite.git
git init -q --bare -b main "$R"
say(){ printf '\n$ %s\n' "$*"; eval "$*"; }
id_local(){ git config user.name "Koffi Mensah"; git config user.email koffi@example.com; }

echo "== version"; git --version
cd "$H"
say "git init -b main kara-github-actions"
cd kara-github-actions; id_local
say 'echo "Beurre de karité : 2 500 FCFA le pot" > catalogue.md'
echo "# Coopérative de karité de Kara" > index.md; git add index.md
say 'git add catalogue.md'
say 'git commit -m "Pages du site de la coopérative"'
git remote add origin git@github.com:koffi-kara-exemple/site-karite.git
git push -q -u origin main

echo; echo "== branche protegee (hook local)"
cat > "$R/hooks/pre-receive" <<'H'
#!/bin/sh
while read old new ref; do [ "$ref" = refs/heads/main ] && { echo "refus local simulé"; exit 1; }; done; exit 0
H
chmod +x "$R/hooks/pre-receive"
say 'cd ~/kara-github-actions'
say 'git switch main'
say 'echo "Savon : 900 FCFA" >> catalogue.md'
say 'git add catalogue.md'
say 'git commit -m "Ajoute le savon au catalogue"'
say 'git push'
say 'git status'
say 'git switch -c ajout-savon'
say 'git push -u origin ajout-savon'

echo; echo "== fusion de la PR (merge commit), jouée dans un autre clone"
mv "$R/hooks/pre-receive" "$R/hooks/pre-receive.off"
git clone -q "$R" "$T/github/web"; ( cd "$T/github/web"; id_local; git merge -q --no-ff origin/ajout-savon -m "Merge pull request #7 from koffi-kara-exemple/ajout-savon"; git push -q )
mv "$R/hooks/pre-receive.off" "$R/hooks/pre-receive"
say 'git switch main'
say 'git pull'
say 'git log --oneline --graph'

echo; echo "== avertir.sh"
cat > avertir.sh <<'A'
#!/usr/bin/env bash
# Prévient la présidente par SMS que le site a changé.
if [[ "$SMS_API_KEY" = "" ]]; then
  echo "Erreur : SMS_API_KEY est vide." >&2
  exit 1
fi
echo "SMS envoyé à la présidente."
A
say 'bash avertir.sh'; echo "code: $?"
( unset SMS_API_KEY; bash avertir.sh; echo "\$? = $?" )
( export SMS_API_KEY=valeur-secrete-exemple; bash avertir.sh; echo "\$? = $?" )
say 'SMS_API_KEY="valeur-secrete-exemple" bash avertir.sh'

echo; echo "== secret dans le dernier commit : amend"
git switch -q -c alerte-sms
echo 'SMS_API_KEY="valeur-secrete-exemple"' > config.sh; git add config.sh avertir.sh; git commit -q -m "Ajoute l'alerte SMS"
say 'git show --stat --format=%s HEAD'
echo '# La clé vient du secret SMS_API_KEY' > config.sh
say 'git commit --amend --all --no-edit'
say 'git log --oneline -n 2'
say 'git log -S valeur-secrete-exemple --oneline origin/main..HEAD'
echo "(fin : vide = plus de commit avec la valeur)"

echo; echo "== .env parti dans le dernier commit"
git switch -q -c essai-env main
printf 'SMS_API_KEY="valeur-secrete-exemple"\n' > .env; echo notes > notes.md; git add .env notes.md; git commit -q -m "Ajoute les notes"
echo ".env" >> .gitignore
say 'git rm --cached .env'
say 'git add .gitignore'
say 'git commit --amend --all --no-edit'
say 'git show'
say 'ls -A'

echo; echo "== meme cas, premier commit d un depot court"
git init -q -b main "$T/home/awa/court"; cd "$T/home/awa/court"; id_local
printf 'SMS_API_KEY="valeur-secrete-exemple"\n' > .env; echo a > a.md; git add -A; git commit -q -m "Depart"
echo ".env" >> .gitignore
say 'git rm --cached .env'; say 'git add .gitignore'; say 'git commit --amend --all --no-edit'; say 'git show'
cd "$H/kara-github-actions"

echo; echo "== cle aussi dans un commit plus ancien : ligne avec un -"
git switch -q -c alerte-sms-2 main
echo 'SMS_API_KEY="valeur-secrete-exemple"' > config.sh; git add config.sh; git commit -q -m "Ajoute la configuration"
echo 'Alerte SMS' >> config.sh; git add config.sh; git commit -q -m "Ajoute les notes"
echo '# La clé vient du secret SMS_API_KEY' > config.sh
say 'git commit --amend --all --no-edit'
say 'git show'
say 'git switch -c envoi-propre origin/main'
echo '# La clé vient du secret SMS_API_KEY' > config.sh
say 'git add config.sh'
say 'git commit -m "Ajoute la configuration"'
say 'git push -u origin envoi-propre'
say 'git log --all --oneline -S valeur-secrete-exemple -- . | cat'
say 'git log --oneline origin/main..origin/envoi-propre -S valeur-secrete-exemple'
echo "(fin : vide = la branche poussée ne contient pas la clé)"
