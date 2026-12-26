=== GITHUB (non montré : dépôt créé avec un README)
readme ok
=== LOCAL
$ cd ~
$ git init -q -b main kara-github
$ cd kara-github
$ echo "# Coopérative de karité de Kara" > README.md
$ echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
$ git add README.md catalogue.md
$ git commit -q -m "Site de la coopérative de Kara"
$ git remote add origin git@github.com:koffi-kara-exemple/site-karite-readme.git
=== PUSH
$ git push -u origin main
To github.com:koffi-kara-exemple/site-karite-readme.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'github.com:koffi-kara-exemple/site-karite-readme.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
=== PULL1
$ git pull --no-rebase
warning: no common commits
remote: Enumerating objects: 3, done.        
remote: Counting objects:  33% (1/3)        remote: Counting objects:  66% (2/3)        remote: Counting objects: 100% (3/3)        remote: Counting objects: 100% (3/3), done.        
remote: Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)        
Unpacking objects:  33% (1/3)Unpacking objects:  66% (2/3)Unpacking objects: 100% (3/3)Unpacking objects: 100% (3/3), 213 bytes | 26.00 KiB/s, done.
From github.com:koffi-kara-exemple/site-karite-readme
 * [new branch]      main       -> origin/main
There is no tracking information for the current branch.
Please specify which branch you want to merge with.
See git-pull(1) for details.

    git pull <remote> <branch>

If you wish to set tracking information for this branch you can do so with:

    git branch --set-upstream-to=origin/<branch> main

code 1
=== PULL2
$ git pull --no-rebase origin main
From github.com:koffi-kara-exemple/site-karite-readme
 * branch            main       -> FETCH_HEAD
fatal: refusing to merge unrelated histories
code 128
=== PULL3
$ git pull --no-rebase --allow-unrelated-histories origin main
From github.com:koffi-kara-exemple/site-karite-readme
 * branch            main       -> FETCH_HEAD
Auto-merging README.md
CONFLICT (add/add): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
code 1
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both added:      README.md

no changes added to commit (use "git add" and/or "git commit -a")
=== RESOLUTION
$ echo "# Coopérative de karité de Kara" > README.md
$ git add README.md
$ GIT_EDITOR=true git commit
hint: Waiting for your editor to close the file...
[main a0e8b62] Merge branch 'main' of github.com:koffi-kara-exemple/site-karite-readme
$ git push -u origin main
Enumerating objects: 7, done.
Counting objects:  14% (1/7)Counting objects:  28% (2/7)Counting objects:  42% (3/7)Counting objects:  57% (4/7)Counting objects:  71% (5/7)Counting objects:  85% (6/7)Counting objects: 100% (7/7)Counting objects: 100% (7/7), done.
Delta compression using up to 8 threads
Compressing objects:  33% (1/3)Compressing objects:  66% (2/3)Compressing objects: 100% (3/3)Compressing objects: 100% (3/3), done.
Writing objects:  20% (1/5)Writing objects:  40% (2/5)Writing objects:  60% (3/5)Writing objects:  80% (4/5)Writing objects: 100% (5/5)Writing objects: 100% (5/5), 481 bytes | 481.00 KiB/s, done.
Total 5 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
To github.com:koffi-kara-exemple/site-karite-readme.git
   4832986..a0e8b62  main -> main
branch 'main' set up to track 'origin/main'.
$ git log --oneline --graph
*   a0e8b62 (HEAD -> main, origin/main, origin/HEAD) Merge branch 'main' of github.com:koffi-kara-exemple/site-karite-readme
|\  
| * 4832986 Initial commit
* 518586f Site de la coopérative de Kara
