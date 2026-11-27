#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DIR="${HOME}/.gemini/skills"
COMMIT_MSG="${1:-chore(skills): sync Antigravity custom skills}"

if [[ ! -d "${SRC_DIR}" ]]; then
  echo "ERROR: Skills source directory not found: ${SRC_DIR}" >&2
  exit 1
fi

cd "${REPO_DIR}"
git pull --rebase --autostash origin main || true

mkdir -p "${REPO_DIR}/skills"
rsync -a --delete \
  --exclude='.git' \
  --exclude='__pycache__' \
  --exclude='*.pyc' \
  --exclude='.DS_Store' \
  --exclude='.env' \
  --exclude='.env.*' \
  "${SRC_DIR}/" "${REPO_DIR}/skills/"

if rg -i '(sk_[a-z0-9]{20,}|AIzaSy[a-zA-Z0-9_-]{20,}|ghp_[a-zA-Z0-9]{20,}|-----BEGIN[[:space:]A-Z]*PRIVATE KEY-----)' "${REPO_DIR}/skills"; then
  echo "ABORTED: Potential secret detected in skills/!" >&2
  exit 2
fi

git add skills/ README.md sync-skills.sh 2>/dev/null || git add skills/
if git diff --cached --quiet; then
  echo "No skill changes to commit."
  exit 0
fi

git commit -m "${COMMIT_MSG}"
git push origin main
echo "Synced and pushed to shc08032545/antigravity-skills ($(git rev-parse --short HEAD))."
