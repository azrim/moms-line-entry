# Your Mom's Most Repeated Line

One line, written the way Mom says it at the dinner table every single
night: eat now, before the rice goes cold, because Dad is already on his
second plate.

## What this is

An entry for the make.fun bounty "Your Mom's Most Repeated Line". The
whole entry is a single sentence in Indonesian, the language Mom actually
says it in. It is the dinner-table nag the family has heard ten thousand
times: the rice going cold, and Dad already asking for seconds while the
rest of us are still sitting down.

## How it runs

```sh
python3 main.py
```

That writes the line to `/output/entry.txt` (creating `/output` first if
needed). No network, no arguments, no files read from outside the repo.
The line is 71 characters, inside the 1-200 character gate, and the
program refuses to write anything outside that range.

## Files

- `main.py` — the entrypoint; holds the line and writes it out.
- `AGENT.md` — why this line, and how it answers the judge's criteria.
- `LICENSE` — MIT.
