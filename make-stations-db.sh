#!/bin/sh
# Builds pyWL/stations.db from the current Wiener Linien reference data.
# Run on your PC (needs python3 and wget) before building the rpm.
set -e
cd "$(dirname "$0")"
ROOT=$(pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

cd "$TMP"
sh "$ROOT/pyWL/bin/fetch_csv.sh"
rm -f "$ROOT/pyWL/stations.db"
PYTHONPATH="$ROOT/pyWL" python3 -m db.importer
echo "Created $ROOT/pyWL/stations.db"
