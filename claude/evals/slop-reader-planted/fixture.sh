#!/usr/bin/env bash
# Builds the case's workspace. Runs in an empty folder before the agent starts.
set -euo pipefail
{
  printf '# Why the tool keeps ten copies\n\n'
  printf 'The first version kept one copy, which was fine until I saved an empty note\n'
  printf 'over a good one and the backup ran a minute later. I lost a list of addresses\n'
  printf 'I had spent a weekend collecting.\n\n'
  printf 'Ten is a guess that has held up. Every project has to find the number that\n'
  printf 'suits it, and the right one depends on what matters to you. A copy holds only\n'
  printf 'the changed notes, so ten of them take about as much room as two full ones.\n\n'
  printf 'A reader in Ghent asked for thirty. The set\xe2\x80\x8bting goes that high, but the daily\n'
  printf 'check slows down past twenty. There is something about that number that has\n'
  printf 'never sat quite right with me.\n\n'
  printf 'If you keep photos in your notes, lower it. Every edited photo is stored again\n'
  printf 'in full. The tool deletes the oldest copy once it has five.\n'
} > post.md
