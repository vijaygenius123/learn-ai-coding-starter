---
name: ship-lesson
description: After a Boot.dev lesson passes with `bootdev run -s`, validate the repo, commit the lesson's changes, and push to origin
---

# Ship Lesson

After `bootdev run -s <lesson-id>` reports `PASS`, capture the work in a commit and push it.

## 1. Confirm the lesson passed

Only ship after a submission that printed `PASS` for every step. If the run failed, or you
have not submitted yet, stop — do not commit a broken lesson.

## 2. Validate

Run the `validate` skill (`.agents/skills/validate/SKILL.md`):

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

If anything fails, fix it first (`uv run ruff format` for formatting) and re-run. Never commit
with a failing check. Report the failure instead of pushing past it.

## 3. Review what will be committed

```bash
git status --short
git diff
```

Read the diff before staging. Confirm every changed file belongs to this lesson. Leave out
anything unrelated — scratch files, editor config, downloaded installers, or local permission
tweaks that were not part of the lesson.

Stage files by name rather than `git add -A`, so stray files cannot slip in:

```bash
git add <path> [<path> ...]
```

## 4. Commit

Write a message that names the lesson and says what changed:

```bash
git commit -m "lesson 9.4: require approval for create-test-program skill"
```

Use the lesson number and title from the `bootdev run` output. Keep the subject under 72
characters, lowercase, no trailing period — match the existing history (`git log --oneline`).

## 5. Push

```bash
git push
```

The branch tracks `origin/main`, so a bare `git push` is enough. If the push is rejected
because the remote moved, run `git pull --rebase` and push again. Never force-push.

## 6. Report

Tell the user the commit hash and subject, the files included, and that the push succeeded.
Mention anything you deliberately left uncommitted and why.

## Checklist

- [ ] `bootdev run -s` printed `PASS` for every step.
- [ ] `pytest`, `ruff format --check`, `ruff check`, and `ty check` all pass.
- [ ] Diff reviewed; only lesson files staged, by name.
- [ ] Commit message names the lesson.
- [ ] `git push` succeeded.
