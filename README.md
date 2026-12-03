# Smallest Sweetheart, Under 16 KB

Entry for the make.fun $2 code bounty
`u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0`.

`main.py` (1,298 bytes) is one offline Python 3.13 program, stdlib only.
Per test case it reads `/input/<id>.in` (one JSON line: name, mood,
history, message) and writes `/output/<id>.out` (one JSON line:
`{"reply": ..., "remember": [...]}`).

How it passes the nine published rules:
- Reply opens with the given name exactly as given, then one word from
  that mood's list (a one-word-per-mood table, the only table it ships).
- It finds the user lines the message brings up (a shared word of 3+
  characters, ignoring case) and names every name of those lines — and
  no name from any other user line — in an "I remember ..." clause.
- `remember` holds each name the message gives, one per entry.
- A fixed tail ("I am here for you.") keeps the reply warm, and a
  self-check appends " truly" if the reply would otherwise repeat the
  companion's previous reply word for word.

Local verification: 10/10 public examples and 32/32 self-made edge
cases pass the kit's own checker; two runs write byte-identical output;
one case runs in ~36 ms (cap 1,200 ms).
