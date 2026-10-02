#!/bin/sh
# Regenerate every screen and the board. Run from anywhere.
cd "$(dirname "$0")" || exit 1
for g in s0 s1 s2 s3 s4 s5 s6 s78 s9 sindex; do
  python3 "$g.py" >/dev/null || { echo "FAILED $g"; exit 1; }
done
echo "built $(ls ../j*.html | wc -l | tr -d ' ') screens + index"
python3 lint.py
