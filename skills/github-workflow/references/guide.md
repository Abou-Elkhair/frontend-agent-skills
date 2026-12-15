# Git runbook

Commands below assume a verified origin, base main and a new branch feature/project-gallery. Substitute the actual names. Run only steps in scope. Do not paste access tokens into URLs. Avoid printing private remote credentials.

## Inspect and sync

```sh
git status --short --branch
git branch -vv
git diff --stat
git diff --cached --stat
git fetch origin
git rev-list --left-right --count HEAD...origin/main
```

On the matching main branch the counts mean local-only and remote-only commits. With a clean tree and zero local-only commits, run `git pull --ff-only origin main`. If ahead, preserve those commits. If diverged, inspect `git log --oneline --left-right HEAD...origin/main` and follow team policy. Avoid switching branches with overlapping edits. To isolate a new task run `git worktree add -b feature/project-gallery ../gallery-work origin/main` and work there. This does not carry uncommitted changes. Never assume the user wanted them moved.

For a fresh checkout use `git clone <verified-url>` then inspect the default branch. For an existing feature, compare against its own upstream before integrating base changes. Do not pull an unrelated branch into the current checkout.

## Deliver on a clean base

```sh
git switch -c feature/project-gallery
```

After implementing and testing, substitute the actual paths.

```sh
git diff -- src/gallery.ts
git add -- src/gallery.ts
git diff --cached --check
git diff --cached
git commit -m "feat: add project gallery"
git push -u origin feature/project-gallery
git rev-parse HEAD
git ls-remote origin refs/heads/feature/project-gallery
git status --short --branch
```

The two SHAs must agree. A successful commit alone is local. Use `git add -p` for separable hunks. Never stage a mixed file wholesale. With preexisting staged work, isolate your change without resetting the index. For an existing authorized branch use its exact name. Verify the PR base, head and diff with GitHub. For example `gh pr create --base main --head feature/project-gallery --title "Add project gallery" --body-file /path/to/review.md` where authenticated and requested.

## Recovery

For conflicts inspect both intents, resolve per file, stage resolved paths and retest before continuing. Never blindly accept one side. Only abort an operation you started when safe. If rejected on push, fetch and inspect remote changes before integrating. Prefer a merge for shared history, or a team-approved rebase of unpublished work. If the requested change must be undone, inspect dependencies and prepare a revert PR from the current base. For merge commits confirm the correct mainline parent. Verify release tags point at the intended commit.

[Git pull](https://git-scm.com/docs/git-pull) · [Worktrees](https://git-scm.com/docs/git-worktree) · [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
