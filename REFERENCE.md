# Reference: portable two-scope knowledge

## Scope and authority

Knowledge is a retrievable source of context, not an instruction hierarchy that replaces the host's safety policy. Current user instructions and platform rules take precedence. A global note may provide defaults; a project note may document a deliberate exception. When evidence conflicts, preserve both claims and resolve explicitly.

Project-root discovery order: explicit task root, existing documented workspace root, repository root. In a monorepo, follow the declared workspace boundary rather than creating a separate store for every subdirectory. If no root is known, request it before writing. A non-Git workspace works normally.

Global-root discovery: explicit configuration or a supported host adapter. Never search arbitrary home directories for private knowledge. No global store configured is a supported project-only mode, not a broken installation.

## Optional configuration contract

An integration may store the following values in its own supported configuration. These are conceptual fields, **not built-in environment variables or configuration keys provided by this skill**:

```yaml
project_root: /chosen/project
project_knowledge_root: /chosen/project/knowledge
global_knowledge_root: /chosen/private/knowledge
global_scope: user             # user, profile, team, or organization
read_order: [global_index, project_index, relevant_notes]
```

Only populate global fields when a root and scope are authorized. Prefer relative links within each store. In portable project documents, refer to “configured global knowledge root” rather than embedding another person's absolute home path. Cross-store links can be resolved by the adapter or a local, unshared pointer.

## Minimal layouts

```text
<global-root>/
  INDEX.md
  tool-api-contracts.md
  recoverable-job-design.md

<project-root>/
  knowledge/
    INDEX.md
    data-contract.md
    design-decisions.md
  experiments/                 # example artifact directory, not mandatory
```

Use existing artifact layout; do not reorganize a repository merely to adopt this skill.

## Note shape

```markdown
# Stable topic title

- Scope: project / global (with owner or audience)
- Status: active / provisional / superseded
- Updated: date of verification or revision
- Sources: original documentation and local evidence where appropriate

## Conclusion
One sentence describing the decision or lesson.

## Applicability
What must be true for this guidance to apply; known exceptions.

## Evidence and reasoning
Observed facts separately from hypotheses. Include verification method.

## Operational consequence
What to do differently, when to stop, and how to verify success.

## Open questions
Only unresolved questions that affect decisions.
```

Templates are menus. A short API note may need only a contract, an example and a source. A paper note should include authors/year/identifier, findings, limitations and project relevance. Preserve the original skill's stable filenames: `arxivid-slug.md` for papers, `model-name.md` for models and `topic-name.md` for design or operational notes.

Index example:

```markdown
# Knowledge index
- [Data contract](data-contract.md) — project-specific input/split rules.
- [Recovery rules](recovery.md) — interruption handling and completion checks.
```

## Promotion example (domain-independent)

A project discovers that a service accepts a request but does not finish processing synchronously.

- **Project note:** exact endpoint, returned request ID, polling response, application-specific timeout and local evidence.
- **Global note:** “request accepted is not operation completed”; applicability to asynchronous APIs, how to distinguish submission from completion, and exceptions for synchronous endpoints.
- **Procedure/skill:** a reusable submit → retain identifier → bounded status check → exact target readback workflow.
- **Always-on memory:** only the knowledge index location, not every request ID or log.

Do not copy private endpoint names, payloads, credentials or customer details into a shared global note. A single project's numeric timeout does not become a universal timeout recommendation.

## Prevent repeated mistakes without duplicating notes

Search before writing. Amend an existing topic when evidence refines it. If a global lesson applies to a project, link or cite its stable title and record only the project exception locally. Promote provisional inferences only with their uncertainty label. When a rule changes, record what supersedes it and why; preserve immutable logs elsewhere.

If multiple agents edit the same store, assign topic ownership or use isolated drafts and a review/merge step. Re-read the latest note before editing, compare revisions, and avoid overwriting unrelated content. Atomic writes protect against interruption, not concurrent semantic conflicts.

## Integration entry point

Adapt the following text to the host's documented mechanism:

> Before substantive project work, discover the declared project root and configured global knowledge scope. Read the global INDEX.md when configured and the project's knowledge/INDEX.md when present; load only relevant notes. After meaningful decisions or failures, update the appropriate topic and index using project-knowledge-memory. Do not promote private details or overwrite conflicting knowledge silently. Current instructions override stale notes. Report writes and pending sync accurately.

The setup process should:
1. Confirm roots and trust scope.
2. Install the skill using the host's supported mechanism.
3. Merge a compact entry-point pointer into the supported instruction/memory layer without replacing unrelated settings.
4. Verify the host can discover the skill and resolve both indexes in a fresh task; if not tested, say so.
5. Exercise one project note and one sanitized global promotion, with local link validation.

### Optional framework adapters

| Host | Adapter responsibility | Do not assume |
|---|---|---|
| Hermes | Install through supported skill tooling; use active-profile paths and a compact persistent discovery pointer | That a home-level AGENTS.md is injected for all projects or that all profiles share a store |
| Codex | Install using the currently supported skill discovery path; merge a project instruction pointer where supported | That the global skill folder is also a global knowledge root |
| Claude Code | Use supported skill and project/user instruction mechanisms to reference declared roots | That installing files starts an autonomous loop |
| Other agents / manual tools | Supply this protocol and roots in task context, then use filesystem operations | Native persistent memory, subagents, YAML support, or automatic Markdown loading |

These are adapter requirements, not verified commands for all product versions. Check each framework's official current documentation. `agents/openai.yaml` is optional UI metadata; the core protocol does not depend on it.

## Synchronization

A global store can live in a private repository, directory or mapped document system. Sync is an independent mechanism. State whether a write reached the canonical store or only a local replica. Track source revision and pending merges; do not blindly synchronize a project-private note into a shared repository. Never infer publication consent from permission to create a local note.

## Writing quality

Write like an internal memo: direct statements, concrete evidence, named assumptions and concise reasons. No promotional language, chat leftovers or claims stronger than the evidence. Use the requested language. Optional humanizing tools may improve prose but must not change facts. Optional subagents draft only when allowed; the main agent verifies and persists.

## Acceptance scenarios

See [tests/acceptance.md](tests/acceptance.md). The repository's structural check verifies file links and core contract markers; it does not prove a live agent will automatically follow the protocol. Adapter loading needs a real host test before claiming automatic discovery.
