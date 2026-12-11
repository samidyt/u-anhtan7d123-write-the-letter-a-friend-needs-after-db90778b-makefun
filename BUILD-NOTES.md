# Build notes — Write the Letter a Friend Needs After Their First Crypto Mistake

- Bounty: https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
- Entry: one short warm letter (696 chars, 3 paragraphs) to a friend after
  their first crypto mistake. One honest lesson: only put in money you
  could lose without it changing your month.
- Entrypoint: `main.py` (Python stdlib only, deterministic, no network,
  no clock, no randomness). Writes the letter to `/output/entry.txt`
  (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
- Gate: 1–700 chars; entry is 696 chars / 698 bytes UTF-8.
- History: build was blocked by an execution-risk notice on `gh repo
  create` (~20:20 WIB 10 Dec 2026) and again on the first exec of the
  takeover session. Resumed under Sam's plain-words Gas, Fri 11 Dec 2026
  10:43 WIB, which covers continuing a blocked build. Written from
  scratch in this session (write + two genuine edit passes); repo
  contents were never read back.
- Scope of this session: write files to the empty repo + verify only.
  No bundle / check / submit (separate session).
