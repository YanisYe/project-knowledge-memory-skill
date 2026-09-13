# Project Knowledge Memory Reference

## Purpose

This skill creates a transferable memory system at the project level. The memory is transferable because it lives in files, not only in chat context.

Core idea:

- chat is temporary
- `knowledge/` is durable
- `knowledge/INDEX.md` is the navigation layer
- each note is a reusable memory unit
- the note should still sound like something a human teammate would write

## Naming Rules

Use the most stable handle available.

### Paper-centric

- `2509.24251-latent-visual-reasoning.md`
- `2310.12345-some-paper-title.md`

Use when the paper identifier is the clearest reference.

### Model-centric

- `qwen3-vl-reranker.md`
- `siglip2.md`
- `dinov3.md`

Use when the user is asking about a model family rather than a specific paper.

### Topic-centric

- `object-centric-reranking.md`
- `retrieval-design-options.md`

Use when the note synthesizes multiple sources or captures a project decision.

## Note Template

```md
# Title

- Name / ID:
- Authors / Organization:
- Date:
- Links:
- Tags:

## One-Sentence Summary

## What It Is

## Core Mechanism

## Strengths

## Limitations

## Relevance to This Project

## Open Questions

## Sources
```

Use the template as a menu, not a checklist.

- Drop sections that do not add value.
- Add sections like `Status`, `Risks`, `Experiments`, or `Decision` when they fit the material better.
- Prefer short paragraphs over bullet walls unless the content is naturally list-shaped.

## When To Update Instead Of Creating

Update the existing note if:

- the same paper or model already has a file
- new information refines an earlier summary
- the user asks for a deeper interpretation of an already-indexed item

Create a new file if:

- the topic is materially different
- the note is a comparison or design synthesis rather than a single-resource summary
- the user wants a separate implementation or experiment note

## Subagent Drafting Pattern

Use a subagent for the first draft only when the current conversation explicitly allows subagents or delegated work.

Good fits:

- multi-source synthesis
- comparison notes
- bilingual notes
- large rewrites of an existing note
- cases where the main agent can keep reviewing sources while the draft is being prepared

Skip the subagent for:

- metadata-only edits
- tiny append-only updates
- small factual corrections
- index-only maintenance

Recommended split:

- parent agent: choose sources, pick or confirm the note target, detect duplicates, set the outline, review the draft, perform the final write, update `knowledge/INDEX.md`
- subagent: draft prose, rewrite sections, condense sources, or propose a tighter structure

Treat the subagent as a drafting assistant, not as the final authority on what gets saved.

## Index Format

Keep `knowledge/INDEX.md` lightweight.

Recommended shape:

- file link
- topic line
- why it matters to the project

Do not turn the index into a full duplicate of each note.

## Writing Style

Knowledge notes should sound like internal project notes, not polished marketing copy and not generic chatbot summaries.

Prefer:

- direct statements
- concrete details
- specific sources
- plain verbs like `is`, `has`, `uses`, `shows`
- explicit statements of project relevance

Avoid:

- inflated importance claims
- vague “experts say” language
- promotional or glossy phrasing
- formulaic “despite these challenges” transitions
- empty scene-setting
- quote-ready slogans
- collaborative chat leftovers such as “hope this helps” or “let me know”

When the repository already contains strong notes, use them as the primary style sample.

## Humanized Writing Pass

Before the final write, do a short anti-AI cleanup pass.

- For English notes, borrow the guidance from the installed `humanizer` skill if available.
- For Chinese notes, borrow the guidance from the installed `humanizer-zh` skill if available.
- Use those skills as cleanup guidance, not as a license to change facts or source attribution.

Quick pass checklist:

- remove filler openers and generic setup lines
- break formulaic structure
- vary sentence rhythm
- prefer concrete details over vague claims
- prefer two solid points over a forced list of three
- delete overworked em-dash drama and slogan-like endings
- cut anything that sounds like a model praising the topic instead of documenting it

## Source Policy

- Prefer primary sources first.
- If the topic is recent, verify with browsing.
- Distinguish sourced facts from project inference.
- Avoid long quotes; summarize in your own words.

## Project-Specific Interpretation

When the current repository has a clear goal, add one section that answers:

- why this resource matters here
- whether it is a direct fit, partial fit, or only a reference design
- what implementation or experiment ideas it suggests

## Maintenance Habit

When the user asks for any of the following, this skill should usually activate:

- “整理到 knowledge”
- “做个摘要”
- “解读这个模型 / 论文 / 仓库”
- “记住这个结论”
- “沉淀一下这次讨论”
- “做成项目文档”

The goal is to keep future work grounded in durable project memory rather than relying on the conversation history alone.

When the task will create or heavily rewrite a note, treat drafting as a separate step and use the subagent pattern above when delegation is explicitly allowed.

## Optional Two-Level Knowledge

Project knowledge stays in `<project-root>/knowledge/`. A global knowledge root is optional and must be explicitly configured by the user or a documented host integration. There is no mandatory configuration file, environment variable or universal directory name. Resolve the actual project root rather than creating nested knowledge folders in arbitrary working subdirectories.

### Scope and promotion

| Material | Destination |
|---|---|
| Project choices, constraints and exact failure evidence | Project knowledge |
| Reusable lesson with stated assumptions and exceptions | Configured global knowledge |
| Executable workflow | Relevant skill/runbook, linked to its rationale |
| Raw logs, results and temporary progress | Existing project artifact/state location |
| Always-on agent context | Short discovery pointers, if the host supports them |

For example, a project can record an API request ID and its asynchronous completion behavior locally. The global lesson is “acceptance is not completion; verify the final target,” not the private request payload or project-specific timeout. Promote the principle, not all project details. A team store and a personal/profile store have different trust boundaries; do not assume permission to write across them.

Keep one authoritative explanation and use links for project-specific applications. Reverify mutable facts before acting. If evidence contradicts a note, preserve the history and mark the old guidance superseded. Current user instructions and platform policies take precedence over retrieved notes.

### Additional template: lessons and decisions

Use this alongside, not instead of, the paper/model template above:

```markdown
# Stable lesson or decision title

- Scope: project / global, with intended audience
- Updated / verified: date
- Status: active / provisional / superseded

## Conclusion
The rule or decision future work should use.

## Evidence
Observed symptom, verified cause or explicit uncertainty, and source links.

## Application
What to do differently, how to verify success, and when it does not apply.
```

Do not turn a single unverified incident into a universal rule. Preserve exact evidence identifiers locally; omit credentials and private project data from broader stores. Re-read existing notes before targeted edits; use conflict review when multiple agents write the same topic. Atomic writes prevent partial files, not conflicting decisions.

### Portable discovery hook

Add a compact pointer through the host's supported instruction or memory mechanism when authorized:

> Before substantive work, read the current project's knowledge/INDEX.md and the configured global INDEX.md, if present; load only relevant notes. After meaningful lessons, use project-knowledge-memory to update the appropriate note and index. Keep project details local and promote only reusable, appropriately scoped knowledge. Current instructions override stale notes.

The hook needs the chosen roots or a documented way to resolve them. Installing this skill does not itself install the hook, create a global store or start a background loop. Verify discovery in a fresh task before claiming automatic recall.

- **Codex:** retain the installation instructions in README; add pointers using the host's supported project/user instructions. The skill installation directory is not necessarily the knowledge root.
- **Hermes:** use supported skill tooling and active-profile configuration. Do not assume a home-level AGENTS.md loads for every project or that profiles share knowledge.
- **Claude Code and other agents:** use their supported skill/instruction mechanisms, or supply the roots and protocol manually. No specific filename is guaranteed to load across every framework.

Check each host's current documentation rather than assuming commands or injection rules. Optional subagent and human-writing guidance in this reference remains applicable; neither is a new mandatory runtime dependency.

### Synchronization and validation

A local replica is not a remote canonical update. State origin, pending merge status and write destination. Do not automatically publish notes or synchronize confidential project content into a shared repository.

Validate both indexes' local links, target scopes and any remaining uncertainty. See [tests/acceptance.md](tests/acceptance.md) for review scenarios; `python3 tests/check_contract.py` checks document structure and compatibility, not live framework behavior.
