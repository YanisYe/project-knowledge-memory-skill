# project-knowledge-memory

A framework-neutral skill for maintaining **project knowledge and cross-project knowledge** as readable, indexed Markdown.

Project-specific decisions stay in `<project-root>/knowledge/`. Reusable lessons go to an explicitly configured global knowledge root with a declared user, profile or team scope. Agents discover relevant notes through a short `INDEX.md` rather than loading the entire history.

## What changes

The original project-only workflow still works. Global knowledge is optional; installing this skill does not create a global store, start a background loop, alter authentication, or publish private notes.

The added mechanism addresses two recurring problems:
- Lessons remain trapped in one chat or project and get rediscovered.
- “Global memory” accumulates project-specific details without boundaries, provenance or a way to retire stale advice.

## Responsibilities

| Layer | Contents |
|---|---|
| Project knowledge | Local decisions, constraints, design rationale and lessons |
| Global knowledge | Cross-project principles with scope, evidence and exceptions |
| Skills / runbooks | Executable procedures, linked to the rationale |
| Always-on host memory | Small discovery pointers, if supported |
| Task artifacts | Logs, results and large outputs; linked from notes |

No framework, HPC platform or domain is required. Global means cross-project within the declared scope; it does not mean public or shared by every profile.

## Getting started

1. Read [SKILL.md](SKILL.md).
2. Install this directory through your agent's supported skill mechanism. Keep `REFERENCE.md` and linked supporting files together.
3. Use the existing project `knowledge/INDEX.md`, or create it when writing the first note.
4. Optionally configure a global knowledge directory and its trust scope. If none is configured, stay in project-only mode.
5. Add the compact entry-point text from [REFERENCE.md](REFERENCE.md) to the host's supported instruction or memory layer. Installing files alone does **not** guarantee automatic recall.
6. Verify discovery in a fresh task and check that a project note and a sanitized global lesson route correctly.

See the reference for adapter responsibilities for Hermes, Codex, Claude Code and other agents. Product-specific commands and injection behavior must be checked against the host's current documentation; they are not assumptions of the core skill.

## Files

- [SKILL.md](SKILL.md): core retrieval, routing, capture and safety workflow.
- [REFERENCE.md](REFERENCE.md): templates, promotion examples, adapters and lifecycle.
- [agents/openai.yaml](agents/openai.yaml): optional UI metadata for compatible hosts.
- [tests/acceptance.md](tests/acceptance.md): behavior scenarios for adapter/manual testing.
- [tests/check_contract.py](tests/check_contract.py): dependency-free structural validation.

Run validation:

```bash
python3 tests/check_contract.py
```

The check validates repository structure and links, not cross-framework runtime behavior. No automatic installer, scheduler or synchronization daemon is provided.

## Privacy and maintenance

Global promotion is deliberate: preserve the reusable mechanism, remove private project details, and respect broader-scope write permissions. Current instructions override stale knowledge. Reverify mutable facts, update existing topics, and mark superseded guidance rather than deleting the evidence trail.
