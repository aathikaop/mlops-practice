# Git Workflow

## Branching Strategy

- `main` contains stable code.
- New work is done in feature branches.
- Feature branches are merged through pull requests.

## Commit Conventions

Commit messages use the imperative mood.

Each commit should represent one logical change.

## Pull Requests

Every feature branch is reviewed before merging into `main`.

## Merge Conflicts

If two branches modify the same lines, Git creates a merge conflict. The conflict is resolved manually, tested, committed, and then merged.