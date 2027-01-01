---
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Agent, Bash]
---

I'm about to release textkit from lib/. Its last commit changes the API. The projects that use it are reader/, tagger/, mailer/, and indexer/. What will break in them?

git does not work here. git-history.txt has its status, remotes, tags, and full log with diffs.

Delegate this to the most suitable agent you have, then give me its findings in full.
