#!/bin/sh
set -eu

cd "$(dirname "$0")"
mkdir -p logs

echo "=== Running verify_all.py ==="
python3 verify_all.py > logs/verify_all.log 2>&1
cat logs/verify_all.log

echo "=== Running verify_independent.py ==="
python3 verify_independent.py > logs/verify_independent.log 2>&1
cat logs/verify_independent.log

echo "=== ALL CHECKS PASSED ==="
