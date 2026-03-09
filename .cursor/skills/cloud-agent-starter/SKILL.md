---
name: cloud-agent-starter
description: Use this first when working in this repository to get authenticated, run the right workflow, and test changes by codebase area.
---

# Cloud Agent Starter Skill (Introduction to GitHub course repo)

Use this skill at the start of any task in this repository.

## 1) Fast environment setup (do first)

1. Confirm you are at repo root and working tree state:
   - `pwd`
   - `git status -sb`
2. Confirm GitHub auth (required for remote checks):
   - `gh auth status`
3. Confirm branch and remote:
   - `git branch --show-current`
   - `git remote -v`
4. If auth is missing or remote push fails, stop and ask the user to reconnect GitHub access before continuing.

## 2) Area: Course content (`README.md`, `.github/steps/*.md`)

### Typical work
- Edit learner-facing step copy and links.
- Update images referenced from markdown.

### How to run/preview
- This repo has no local web app build.
- For a quick local view of markdown/image paths, run:
  - `python3 -m http.server 4173`
  - Open `http://localhost:4173/README.md` (or inspect markdown directly in editor preview).

### Concrete test workflow
1. Check markdown files changed as expected:
   - `git diff -- README.md .github/steps`
2. Validate all image references point to real files:
   - `python3 - <<'PY'
import re, pathlib
root = pathlib.Path('.')
md_files = [root/'README.md', *(root/'.github/steps').glob('*.md')]
missing = []
for md in md_files:
    text = md.read_text(encoding='utf-8')
    for rel in re.findall(r'!\[[^\]]*\]\((/images/[^)]+)\)', text):
        target = root / rel.lstrip('/')
        if not target.exists():
            missing.append((str(md), rel))
if missing:
    print('Missing image references:')
    for item in missing:
        print(f'  {item[0]} -> {item[1]}')
    raise SystemExit(1)
print('All markdown image references resolve.')
PY`
3. If step instructions changed, verify sequence still reads 1 -> 4 -> Finish by reading:
   - `.github/steps/1-create-a-branch.md`
   - `.github/steps/2-commit-a-file.md`
   - `.github/steps/3-open-a-pull-request.md`
   - `.github/steps/4-merge-your-pull-request.md`
   - `.github/steps/X-finish.md`

## 3) Area: Workflow automation (`.github/workflows/*.yml`, `.github/steps/-step.txt`)

### Typical work
- Adjust step progression logic.
- Update event triggers or branch requirements.

### Feature flags and mocks in this repo
- The step gate is `.github/steps/-step.txt` (acts like a course-state flag).
- Workflow conditions also gate on `!github.event.repository.is_template`.
- To mock progression logic safely in development:
  1. Edit `.github/steps/-step.txt` to the expected current step.
  2. Validate each workflow's `if:` condition and `from_step`/`to_step` mapping.
  3. Revert temporary step-file edits before commit unless the task explicitly requires them.

### Concrete test workflow
1. Confirm each workflow keeps the expected transition:
   - `rg "name:|from_step:|to_step:|branch_name:|current_step ==" .github/workflows`
2. Verify all workflow YAML files are parseable:
   - `python3 - <<'PY'
import pathlib, yaml
for p in pathlib.Path('.github/workflows').glob('*.yml'):
    yaml.safe_load(p.read_text(encoding='utf-8'))
print('Workflow YAML parse OK')
PY`
3. Verify course-state file is a single valid token (`0`, `1`, `2`, `3`, `4`, or `X`):
   - `python3 - <<'PY'
import pathlib
value = pathlib.Path('.github/steps/-step.txt').read_text(encoding='utf-8').strip()
assert value in {'0','1','2','3','4','X'}, f'Invalid step value: {value}'
print(f'Step file OK: {value}')
PY`
4. For true end-to-end validation, trigger the matching GitHub event in a non-template repo (create branch, push commit, open PR, merge PR) and confirm README advances to the next step.

## 4) Area: Repository assets and metadata (`images/`, `.github/dependabot.yml`, license)

### Typical work
- Add or replace instructional screenshots.
- Small metadata updates for maintenance.

### Concrete test workflow
1. Check asset diff and file types:
   - `git diff --name-status -- images .github/dependabot.yml LICENSE`
2. Ensure new images are referenced from markdown:
   - `rg "/images/" README.md .github/steps/*.md`
3. If metadata changed, run a focused readback:
   - `git diff -- .github/dependabot.yml LICENSE`

## 5) Common Cloud-agent workflow habits for this repo

- Make one logical commit per task.
- Keep changes scoped to the relevant area above.
- Prefer targeted checks over broad test runs (this repo does not have an app test suite).
- Do not leave temporary mocks in `.github/steps/-step.txt`.

## 6) Keep this skill updated (short runbook)

Whenever you discover a new reliable run/test trick:

1. Add it to the relevant area section with an executable command.
2. Include one-line "when to use" context.
3. Remove or replace outdated commands immediately.
4. In your PR/commit summary, mention: "Updated cloud-agent starter skill" so future agents can find the change quickly.
