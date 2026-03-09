## Cursor Cloud specific instructions

This is a **GitHub Skills tutorial repository** ("Introduction to GitHub"). It contains no application source code — only Markdown content, tutorial images, and GitHub Actions workflow YAML files.

### Repository structure

- `README.md` — Course landing page / current step instructions
- `.github/steps/*.md` — Step-by-step tutorial content (steps 0–4, plus finish)
- `.github/steps/-step.txt` — Tracks the learner's current step number
- `.github/workflows/*.yml` — GitHub Actions workflows that auto-advance learners through steps
- `images/` — Tutorial screenshots

### Lint / validate

| Tool | Command | What it checks |
|---|---|---|
| `actionlint` | `actionlint` | GitHub Actions workflow syntax and correctness |
| `yamllint` | `yamllint .github/workflows/*.yml .github/dependabot.yml` | YAML style and syntax |
| `markdownlint` | `markdownlint '**/*.md'` | Markdown style (expect warnings from inline HTML used by GitHub Skills) |

`actionlint` is the most important check — it validates the GitHub Actions workflows that power this course.

### Notes

- There is no build step, no test suite, and no runnable application.
- yamllint and markdownlint will report style warnings (line-length, inline HTML, truthy values) that are normal for GitHub Skills template content — these are not bugs.
- The workflows rely on `skills/action-update-step@v2` and run on GitHub.com, not locally.
