# Adding your work

## One-time setup (so your commits carry your name)
```
git config user.name "Your Name"
git config user.email "your GitHub email or noreply address"
```

## Each time
```
git pull
git add matthew/          # or whatever you changed
git commit -m "What you did, in one line"
git push
```

## Where things go
- Your own scripts, notes and figures: your folder (`matthew/`, `toby/`). Organise the inside however you like.
- New raw files from a session: `data/sessionN_YYYY-MM-DD/`, unchanged. Add a line to `data/README.md`.
- Something both people use: `tools/`.
- A result worth remembering: one line in `FINDINGS.md` with your name and how you checked it.

## Keeping credit clear
- Commit your own work from your own account. `git log -- matthew/` shows the history.
- Don't edit inside someone else's folder; copy the file to yours or open an issue.
- Built on someone else's script or result? Say so in one line.
- Challenging a finding is welcome: add a row, don't delete theirs.
