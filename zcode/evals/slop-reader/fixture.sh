#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

cd "$DIR"
# Arnold Bennett, "How to Live on 24 Hours a Day" (1910), public domain.
cat > a.md <<'EOF'
I have found no such wonderful secret. Nor do I expect to find it, nor
do I expect that anyone else will ever find it. It is undiscovered.
When you first began to gather my drift, perhaps there was a
resurrection of hope in your breast. Perhaps you said to yourself,
"This man will show me an easy, unfatiguing way of doing what I have so
long in vain wished to do." Alas, no! The fact is that there is no
easy way, no royal road. The path to Mecca is extremely hard and
stony, and the worst of it is that you never quite get there after all.

It is very sad, is it not, very depressing and sombre? And yet I think
it is rather fine, too, this necessity for the tense bracing of the
will before anything worth doing can be done. I rather like it myself.
I feel it to be the chief thing that differentiates me from the cat by
the fire.
EOF
cat > b.md <<'EOF'
# Backing up your notes

Backups play a crucial role in today's note-taking landscape. It's not
just about safety, it's about peace of mind.

Moreover, the tool is fast, simple, and reliable. Furthermore, it keeps
ten copies of every note. Additionally, it is worth noting that setup is
genuinely seamless.

The result: confidence.

Run `notes backup` once a day. The tool keeps the last five copies and
deletes older ones. Experts agree that this is enough.

If the CRDT log diverges, the previous behavior (fixed in #412, verified
live) returns.
EOF
{
  printf '# Moving your notes\n\n'
  printf 'The import is sim\xe2\x80\x8bple -- you pick a folder, and the tool does the rest.\n'
  printf 'It reads every file - even the large ones - and keeps the dates.\n\n'
  printf 'You don\xe2\x80\x99t need to rename \xd0\xb0nything. Ready to start?\n\n'
  printf 'Last spring, a teacher named Dana moved 4,218 notes in 11 minutes.\n'
  printf 'The tool copies each note -- it never moves one.\n'
} > c.md
cat > d.md <<'EOF'
# Why the tool keeps ten copies

The first version kept one copy, which was fine until I saved an empty
note over a good one and the backup ran a minute later. I lost a list of
addresses I had spent a weekend collecting.

Ten is a guess that has held up. A copy is only the changed notes, so ten
of them take about as much room as two full ones. A reader in Ghent asked
for thirty, and the setting goes that high, but the daily check slows down
past twenty.

If you keep photos in your notes, lower it. Every edited photo is stored
again in full.
EOF
echo "fixture ready: $DIR"
