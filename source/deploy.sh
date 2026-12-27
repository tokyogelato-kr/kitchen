#!/bin/bash
# config.js 는 사장님이 GitHub에서 직접 적은 값이라 덮어쓰지 않는다
set -e
cd /home/claude/kitchen && git pull -q --ff-only origin main
cd /home/claude/web && python3 build.py
for f in index.html sched.html ver.txt boot.js logo.png icon.png manifest.webmanifest .nojekyll; do cp site/$f /home/claude/kitchen/; done
mkdir -p /home/claude/kitchen/source && cp /home/claude/app/index.html /home/claude/kitchen/source/app.html && cp /home/claude/app/sched.html firestore.rules /home/claude/kitchen/source/ && cp firestore.rules /home/claude/kitchen/ && cp src/boot.js build.py deploy.sh logo-clean.png /home/claude/kitchen/source/
cd /home/claude/kitchen && git add -A && (git diff --cached --quiet || git commit -qm "$1") && git push -q origin main && git log --oneline -1
