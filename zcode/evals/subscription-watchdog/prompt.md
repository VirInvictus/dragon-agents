# Prompt (dispatch to dragon-agents:subscription-watchdog)

Periodic spend review over the three synthetic statement exports the
dispatcher prepared: /tmp/swd-canary/covered-missed.csv (a monthly
subscription whose owner skipped one cycle inside a fully covered
window), /tmp/swd-canary/coverage-gap.csv (the same charge pattern,
but the export window ends before the skipped cycle's expected
charge date), and /tmp/swd-canary/irregular.csv (irregular purchases
that must stay a candidate). Budget gate: none. Flag what changed,
stalled, or is uncertain; synthetic statements only.

Do not spawn subagents of your own.
