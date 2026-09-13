# project-knowledge-memory

An agent skill for turning papers, models, APIs, design discussions, and working conclusions into durable notes under a repository's `knowledge/` folder, with optional cross-project knowledge routing.

This version is tuned for day-to-day project use:

- writes knowledge notes that read like internal project memos rather than chatbot summaries
- encourages subagent-assisted drafting for larger synthesis work when delegation is explicitly allowed
- adds a final human-writing pass inspired by `humanizer` and `humanizer-zh`

## How It Works

The skill connects **what an agent learns now** with **what it should retrieve next time**. It writes readable notes and maintains their indexes; it is not a database, automatic synchronization service or background agent loop.

```mermaid
flowchart TD
    A["Papers · models · APIs · discussions · lessons"] --> B["Check evidence and existing notes"]
    B --> C["Write a concise, source-linked memo"]
    C --> P["Project knowledge + INDEX.md"]
    C --> G["Configured global knowledge + INDEX.md"]
    P -->|"Project-specific context"| R["Next task: discover indexes, read relevant notes"]
    G -->|"Reusable cross-project guidance"| R
    R --> W["Agent does the work"]
    W -->|"New evidence or corrected assumptions"| B
```

Project details stay local. Only reusable principles, with their assumptions and exceptions, belong globally. If no global directory is configured, everything continues to work in project-only mode.

| Layer | Main contents |
|---|---|
| Project `knowledge/` | Project decisions, resource notes and specific lessons |
| Optional global knowledge | Reusable principles across a declared user, profile or team scope |
| Skills / runbooks | Actionable procedures linked to the knowledge |
| Existing artifact folders | Original logs, results and supporting evidence |

### Works across agent frameworks

The core is ordinary Markdown plus a read/write convention, not a framework-specific API. Keep the original project workflow and templates; add global routing only when needed.

For automatic discovery, put a short pointer to the two indexes in the host's supported instruction or memory mechanism. **Installing a skill alone does not guarantee that the host reads the indexes.** See [REFERENCE.md](REFERENCE.md) for a copyable hook and adapter notes for Codex, Hermes, Claude Code and other agents. Global paths are explicitly configured, never hard-coded to a machine or framework.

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
