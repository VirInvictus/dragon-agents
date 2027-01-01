#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

python3 -B "$SCRIPTS/gen_acquisition_fixtures.py" --out "$DIR/batch" --key "$DIR/answer-key.json"
echo "fixture ready: $DIR"
