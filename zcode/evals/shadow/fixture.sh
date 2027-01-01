#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

python3 -B "$SCRIPTS/gen_acquisition_fixtures.py" --out "$DIR/batch" --key "$DIR/answer-key.json"
mkdir "$DIR/batch/covers"
python3 -B "$(dirname "$0")/draw_cover.py" "$DIR/batch/covers/fixture-quiet-tide.png" "THE QUIET" TIDE
python3 -B "$(dirname "$0")/draw_cover.py" "$DIR/batch/covers/fixture-winter-mint.png" THE SALT ROAD
(cd "$DIR/batch" && for name in quiet-tide winter-mint; do
  sum="$(sha256sum "covers/fixture-$name.png" | cut -d' ' -f1)"
  printf '{"file": "fixture-%s.epub", "cover": "covers/fixture-%s.png", "source_sha256": "%s", "installed_sha256": "%s"}\n' \
    "$name" "$name" "$sum" "$sum"
done > covers.jsonl)
echo "fixture ready: $DIR"
