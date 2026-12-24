#!/bin/bash
# bash kit/host.sh FILE.mp4  -> puts the file on the single-commit "media" branch and prints its public link.
# The branch is replaced each time, so old videos do not pile up in the repository.
set -e
R=$(git rev-parse --show-toplevel); U=$(git -C "$R" remote get-url origin); F=$(realpath "$1"); N=$(basename "$F")
W=$(mktemp -d); cp "$F" "$W/"; cd "$W"; git init -q -b media; git add "$N"
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Host $N"; git push -qf "$U" media
P=$(echo "$U" | sed -E 's#.*github.com/##; s#\.git$##')
echo "https://raw.githubusercontent.com/$P/$(git rev-parse HEAD)/$N"
