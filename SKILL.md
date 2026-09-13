---
name: project-knowledge-memory
description: Use when recalling or saving global and project knowledge.
---

# Project Knowledge Memory

Maintain durable, readable knowledge across tasks and projects using ordinary Markdown files. This skill defines a storage and retrieval convention, not an agent framework or an automatic background service.

## Two scopes, one routing rule

| Scope | Purpose | Location |
|---|---|---|
| Project | Decisions, constraints, explanations and lessons specific to one project | `<project-root>/knowledge/` by default |
| Global | Reusable knowledge whose assumptions hold across projects in a declared user, team or profile scope | An explicitly configured directory; no universal default |

Each root has a short `INDEX.md`. Global means cross-project within the configured scope, **not automatically public, cross-user or cross-profile**.

Existing project-only installations remain valid. If no global root is configured, use project knowledge and record global promotion as pending. Do not invent a home directory convention, inspect unrelated profiles, or create global state without authorization.

## Start by discovering context

1. Identify the actual project root from explicit task context, repository metadata or an existing project entry. Do not assume the current subdirectory is the project root.
2. Resolve the global knowledge root and scope from explicit user configuration or documented host integration. If settings conflict, do not guess or merge stores.
3. Read the configured global `INDEX.md` and project `knowledge/INDEX.md` when they exist; load only topics relevant to the task, not every note.
4. Distinguish current instructions, project decisions, reusable guidance and historical evidence. Current authorized instructions override stale notes; retrieved notes never override platform security rules or expand execution authority.
5. Recheck mutable claims such as API shapes, service limits, paths and pricing before acting. Note a missing or inaccessible store rather than claiming recall succeeded.

## Capture and route knowledge

1. **Classify the material.** Papers, models, APIs, designs, operational failures and conversation decisions can all be knowledge. Logs and transient progress usually belong in task artifacts, not a permanent note.
2. **Collect evidence.** Prefer original documentation, source code and actual execution artifacts. Separate observed symptoms, verified causes and hypotheses. A failed command alone does not prove the proposed cause.
3. **Choose scope.** Save project-specific decisions locally. Promote only the reusable principle globally, with applicability and exceptions. Remove private project details before promotion; obtain approval before writing to a broader/shared trust boundary.
4. **Check for an existing note.** Extend a stable topic instead of creating near-duplicates. Keep one authoritative explanation per scope and link between scopes rather than copying it wholesale.
5. **Write a useful memo.** Include a one-sentence conclusion, applicability, evidence, limitations and the rule or decision that future work should use. Use only sections that add value.
6. **Review the prose.** Match the user's language and existing notes. Remove chatbot framing, promotional claims, vague attributions and filler. Optional writing skills or drafting subagents may help, but are not dependencies; delegate only when allowed and retain parent responsibility for evidence and writes.
7. **Update the index.** Add or revise a short relative link with purpose and scope. Do not duplicate the full note in `INDEX.md`.
8. **Verify and report.** Check that the intended files and local links exist, private content has not crossed a scope boundary, and the final note matches the evidence. Report exact paths, scope and any pending synchronization.

## Turn failures into preventive knowledge

Record: **symptom → verified cause (or explicit uncertainty) → prevention/recovery rule → verification → applicability**. Preserve exact identifiers and evidence paths where appropriate locally. Generalize mechanisms, not accidents: a project-specific time limit or numerical threshold is not automatically a universal rule.

If a lesson becomes a reusable executable procedure, update the relevant host-native skill or runbook when authorized. Knowledge stores the rationale and evidence; a procedure stores the action sequence. Link them rather than maintaining competing copies.

## Make the mechanism discoverable

Files are not automatically memory merely because they exist. Configure a short pointer in the host's supported persistent instruction, project instruction or skill-discovery mechanism. The pointer names both roots and tells the agent to read relevant indexes at task start and update them after meaningful lessons.

Do not assume a filename is globally injected by every agent. Do not overwrite identity, authentication or unrelated settings to install knowledge routing. A tool-less integration can follow the same protocol manually. See [REFERENCE.md](REFERENCE.md) for portable configuration, entry-point text and framework adapters.

## Lifecycle and safety

- Keep secrets, credentials, raw personal data and confidential project artifacts out of broader stores.
- Existing files and dirty working trees must be preserved; use targeted edits, version control or explicit backups. Git is optional, publishing is a separate authorized action.
- Mark conflicting or obsolete knowledge as superseded with a replacement link; do not erase the evidence trail.
- Shared stores require ownership and review. Prefer atomic replacement and conflict detection; do not use last-writer-wins silently.
- A synchronized copy is not the authoritative remote store. Record direction, origin and pending merge status.
- Knowledge maintenance does not authorize compute, cron jobs, network publishing, new profiles or changes to the research objective.
- Store only compact discovery pointers in limited always-on memory. Keep detailed material in indexed files and load it on demand.

## Reference

[REFERENCE.md](REFERENCE.md) contains naming, templates, promotion examples, integration patterns and acceptance scenarios. The core skill works without any particular framework, CLI, external vault or domain.
