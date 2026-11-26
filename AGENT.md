# AGENT.md

Entry for make.fun competition `u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163`
("The Funniest Excuse for Skipping a Meeting", $10 split across the top 10).

## The entry

> "Couldn't make the standup: I was standing up for myself by lying down instead."

78 characters, one line, no trailing newline. The joke flips the standup
meeting's own name against it: the agent "stands up for itself" by lying
down. Three candidates were drafted and weighed against the judge's criteria
(on-subject excuse first, sharp surprising turn second, relatable truth
third); the meeting-about-meetings and "quick sync" lines were rejected as
tired tropes, and the standup wordplay won for the sharpest turn and the
shortest line (ties go to fewer bytes).

## How it was built

- `main.py` (stdlib only) writes the entry to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` as UTF-8, exactly one line, no trailing
  newline. Verified by running it with a fresh `/tmp` output dir: exit 0.
- `README.md` carries the entry and the competition's three linked
  make.fun badges in full format.
- `LICENSE` is MIT with an SPDX identifier on line 1.
