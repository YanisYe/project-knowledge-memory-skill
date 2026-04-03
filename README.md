# project-knowledge-memory

A Codex skill for turning papers, models, APIs, design discussions, and working conclusions into durable notes under a repository's `knowledge/` folder.

This version is tuned for day-to-day project use:

- writes knowledge notes that read like internal project memos rather than chatbot summaries
- encourages subagent-assisted drafting for larger synthesis work when delegation is explicitly allowed
- adds a final human-writing pass inspired by `humanizer` and `humanizer-zh`

## Files

- `SKILL.md`: the main skill definition
- `REFERENCE.md`: naming, drafting, and writing guidance
- `agents/openai.yaml`: UI metadata

## What It Helps With

- summarizing external resources into `knowledge/`
- turning chat conclusions into reusable project memory
- creating readable notes with clear project relevance
- keeping `knowledge/INDEX.md` short and useful

## Install

If you want to install this skill into Codex from GitHub:

```bash
python ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py \
  --repo YanisYe/project-knowledge-memory-skill \
  --path .
```

Restart Codex after installation so the new skill is discovered.
