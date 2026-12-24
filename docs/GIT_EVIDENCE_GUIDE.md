# Git Evidence Guide - Genuine Contribution Record

## 1. Repository facts (checked 25 December 2026)

| Item | Value |
|---|---|
| GitHub repository | https://github.com/Matrified/Advanced-Database-G2 |
| Visibility | Public |
| Default branch | `main` |
| Created | 12 December 2026 (empty: 0 commits, 0 branches) |
| Owner account | Matrified (Hadi Abdulla) |
| Local project folder | `C:\Users\hadia\Desktop\CLASSWORK\2630  (Current Classwork)\Advanced Database\Assignment 1` |
| Local Git before 25 Dec 2026 | None (the project folder was not a Git repository) |

The repository was empty until 25 December 2026. On that day the real project work was committed
in logical groups by Hadi Abdulla (GitHub account Matrified). No earlier history was invented and
no commits were backdated. Other members can add their own genuine commits from their own
accounts from now on (section 4).

## 2. Commits made on 25 December 2026

The commit list is generated from the real repository history:

```bash
git log --reverse --pretty=format:"%h | %ad | %an | %s" --date=short
```

The same list appears in report Appendix C (generated when the report is built).

## 3. Files kept out of the public repository (`.gitignore`)

- `data/raw/` (5.3 GB source dataset - download it from the dataset page, link in README)
- `data/cleaned/`, `data/staging/` (large generated files; rebuild with the cleaning scripts)
- Course reference documents (`references/`, assignment PDF, rubric, old sample report)
- `.freebuff/`, `.audit/`, temporary lock files, `__pycache__`
- `evidence/raw/` (keep original screenshot files locally; put final chosen evidence in
  `evidence/selected/` if you want to publish it)

Small generated evidence is kept: `data/metadata/`, `data/rejected/`, `logs/`, `evidence/benchmarks/`,
`evidence/rag/`, `diagrams/`, `report/`, `docs/`.

## 4. How each member records their own genuine work

Every member must use **their own GitHub account** and **their own commit identity**. Do not
commit under someone else's name and do not share passwords.

1. Accept the collaborator invitation (check your email or the repository link).
2. Install Git (or use GitHub Desktop) and clone the repository:
   ```bash
   git clone https://github.com/Matrified/Advanced-Database-G2.git
   cd Advanced-Database-G2
   git config user.name "<Your Name>"
   git config user.email "<the email on your GitHub account>"
   ```
3. Create a branch for your work:
   ```bash
   git checkout -b feature/<your-topic>
   ```
4. Make a real change you are responsible for. Examples: improve a SQL script, add a missing
   screenshot to `evidence/selected/`, write your reflection in the report source, correct a
   contribution line in `CONTRIBUTIONS.md`, add your meeting notes to `docs/MEETING_LOG.md`.
5. Commit only what you actually changed:
   ```bash
   git add <files>
   git commit -m "Add <short description of what changed>"
   git push -u origin feature/<your-topic>
   ```
6. Open a Pull Request on GitHub from your branch to `main`, describe what you changed, and ask a
   teammate to review it. Merge after review.
7. Never create empty or repeated commits just to raise the count. Do not change the author
   name or date of a commit.

## 5. Where to get the evidence (for the report or viva)

Open these pages while logged into GitHub and take a screenshot if you want extra evidence:

| Evidence | Where |
|---|---|
| Commit history | Repository page -> **Commits** (`https://github.com/Matrified/Advanced-Database-G2/commits/main`) |
| Contributor list | Repository page -> **Insights** -> **Contributors** (`https://github.com/Matrified/Advanced-Database-G2/graphs/contributors`) |
| Branches | Repository page -> branch selector, or `git branch -a` |
| Pull requests (after members create them) | `https://github.com/Matrified/Advanced-Database-G2/pulls` |
| Issues (if you open any) | `https://github.com/Matrified/Advanced-Database-G2/issues` |
| Files changed in one commit | Commits page -> click a commit |
| Local history | `git log --oneline --graph --all` |
| Your own commits | `git log --author="<your name>" --oneline` |

A screenshot of the GitHub **Commits** page can be attached in report Appendix C under the
generated commit table if the lecturer wants proof.

## 6. Rules for honest contribution evidence

- Commit only when the change actually exists.
- Do not backdate commits or change author information.
- Do not invent pull requests, reviews or approvals.
- Do not claim someone did work they did not do. If previous work was done without Git, the
  current commit records it truthfully with the real date (25 Dec 2026).
- Keep `CONTRIBUTIONS.md` and `docs/MEETING_LOG.md` up to date with real entries only.
