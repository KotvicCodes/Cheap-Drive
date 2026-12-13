# Repository Agent Instructions (`CLAUDE.md`)

See [`AGENTS.md`](AGENTS.md) for the canonical repository instructions. The full rules are mirrored below so agents reading either file receive identical guidance.

## Frontend, Visual, and Motion/Video Design Skill

- **Mandatory skill usage**: For any UI, frontend, HTML report, presentation, visual, or motion/video design task in this repository, load and follow Anthropic's official `frontend-design` skill installed at:
  - `.agents/skills/frontend-design/SKILL.md`
  - `.agents/skills/frontend-design/LICENSE.txt`
- **Discovery**: The skill lives in `.agents/skills/frontend-design/` following the standard repo-local Agent Skills convention (`.agents/skills/<skill-name>/SKILL.md`). If your harness does not preload it automatically, read `.agents/skills/frontend-design/SKILL.md` directly before planning or building visual artifacts.
- **Upstream provenance**:
  - Upstream repository: `https://github.com/anthropics/skills/tree/main/skills/frontend-design` (`https://github.com/anthropics/skills.git`, path `skills/frontend-design`)
  - Verified upstream commit SHA (`refs/heads/main`): `2c5958ecac7cee2b583967a2c4981d0f4a75c579`
  - License: Apache License 2.0 (`.agents/skills/frontend-design/LICENSE.txt`)
  - Keep `.agents/skills/frontend-design/SKILL.md` and `.agents/skills/frontend-design/LICENSE.txt` unmodified so they match upstream byte-for-byte.

## Agent Working Notes

- **Model PR titles**: a PR that adds a new prototype model is titled `<Name> model <Greek letter>: <what it does>`, for example `Alpha model α: contextual pricing by route, driver supply and per-dealer feedback`. Other PRs (CI, tooling, docs) keep conventional commit titles. `gh pr edit --title` fails on this repository (Projects classic deprecation), so rename with `gh api -X PATCH repos/KotvicCodes/Cheap-Drive/pulls/<number> -f title="..."`.
- **Practice-run batches**: when a task needs a sequence of practice runs (sweeps, tuning, validation), start one unattended `python scripts/sweep.py <out dir> <plan.json>` run for the whole batch and read only its summary. Wait on the background task instead of polling or playing runs one by one.
- **Saved runs**: never delete saved runs. When disk space runs low, move finished run folders to `runs/archives/<batch>/` in a checkout on a different, larger filesystem (for example the main checkout on the host disk when the working copy is on a small container disk), and leave a symlink at the original `runs/<name>` path. Check with `df` that the archive is on another filesystem, because a move within the same filesystem frees no space. Only move folders that no running sweep is writing to.

## Subagent and Delegation Model Policy

- When delegating work or spawning subagents, use **Gemini models only** — specifically `google/gemini-4-argon` — unless the user explicitly specifies another model.

## PR Workflow

- Every completed user command/iteration on this branch should be committed and pushed to the active PR (`t3/event-demo-video-1`) so progress can be tracked over time. Do not add AI/model/tool `Co-Authored-By` or `Generated with` footers.
