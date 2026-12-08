# Sales Data Analysis – Git Assignment

Course: Introduction to Git and GitHub

## Run the project

```bash
python3 sales_data.py
```

Expected output:

```text
Sales data for the week: [230, 200, 310, 290, 400, 150, 180]
Total sales: 1760
Average sales: 251.43
```

## Assignment stages

| Stage | Implementation | Evidence |
| --- | --- | --- |
| 1. Initialize Git | Initialize `main`, stage and commit `sales_data.py`. | 01–03 |
| 2. Add analysis functions | Create `analyze-sales`, implement and test total and average, commit. | 04–06 |
| 3. Modify main | Document the weekdays in the data list and commit. | 07 |
| 4. Resolve a merge conflict | Both branches intentionally add different comments in the same location; merge, inspect conflict, combine changes, test and commit. | 08–11 |
| 5. Inspect history | `git log --oneline --graph --all --decorate` and `git diff HEAD^1 HEAD -- sales_data.py`. | 12–13 |
| 6. Restore previous version | Create `data-cleaning`, test filtering values below 200, discard the uncommitted function using `git restore sales_data.py`, return to `main`. | 14–17 |

## Verify Git history

```bash
git status
git branch
git log --oneline --graph --all --decorate
git diff HEAD^1 HEAD -- sales_data.py
git fsck --full
```

The repository contains four actual commits, including a two-parent merge commit, and three local branches. The temporary cleaning function was deliberately not committed; the test and restoration are recorded in screenshots 15–16 and in `terminal-log.txt`.

## Evidence and provenance

The PNG files are actual screenshots of commands executed in a Linux terminal in the assistant's working environment. They are not screenshots of the student's Mac or evidence of personal execution by the student. The local Git author is the neutral placeholder `Course Assignment` (`course-assignment@example.invalid`). The screenshots, this README and terminal log are excluded locally through `.git/info/exclude` to keep the four assessed commits focused on the source code. The complete `.git` directory is included in the archive. No remote repository is configured.
