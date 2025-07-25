# Git

## Hash
 - git rev-parse --short HEAD

## Roll up your commits
### Working on a new branch
 * git checkout -b issue-42
 * git commit -a -m "all broken dammit"
 * ...
 * git commit -a -m "It's done!"


### When it's done
* git checkout dev
* git checkout -b deleteme
* git merge issue-42
* git reset --soft dev
* git commit -a -m "Issue42, all code in one commit"
* git checkout dev
* git merge deleteme
* git branch -d deleteme
* git branch -D issue-42

