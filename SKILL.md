---
name: project-knowledge-memory
description: Creates and maintains structured, readable project knowledge notes in the current repository's `knowledge/` folder, turning papers, models, APIs, docs, and technical discussions into reusable memory. Use when the user asks to summarize, interpret, archive, document, remember, or persist external resources or conversation insights for future project work.
---

# Project Knowledge Memory

## Quick Start

Use this skill when a paper, model, dataset, API, issue, design discussion, or external document should be turned into a durable note inside the current project's `knowledge/` folder.

The saved note should read like a careful teammate's project memo, not like a pasted chatbot answer.

Default outputs:

- create or update `knowledge/<note>.md`
- update `knowledge/INDEX.md`
- keep notes structured, source-linked, project-relevant, and easy for humans to read

Typical triggers:

- “整理到 knowledge”
- “做个摘要”
- “解读这个模型 / 论文 / 仓库”
- “记住这个结论”
- “沉淀一下这次讨论”
- “做成项目文档”

## Workflow

1. Identify the resource type.
   - Paper: prefer `arxivid-slug.md`
   - Model / framework / tool: prefer `model-name.md`
   - Topic / comparison / design note: prefer `topic-name.md`
   - Also decide the note language early if the user or source makes it obvious.

2. Collect authoritative sources.
   - For recent or changing topics, browse first.
   - Prefer official docs, model cards, GitHub repos, technical reports, or primary papers.
   - Mark any project-specific extrapolation as inference.

3. Decide the drafting mode before writing.
   - If the task will create or substantially rewrite a note and the current conversation explicitly allows subagents, use a subagent for the first drafting pass.
   - Good subagent cases: multi-source synthesis, comparisons, bilingual notes, design notes, or large rewrites.
   - Skip the subagent for tiny metadata edits, small append-only updates, or index-only maintenance.
   - Give the subagent a tight brief: note path, note type, target language, required sections, source links, project context, and the user-specific angle.

4. Create or update the note in `knowledge/`.
   - Reuse an existing note if it already covers the same item.
   - Do not create near-duplicate files.
   - If a subagent is used, let it draft prose or section revisions only. The parent agent remains responsible for source verification, duplicate detection, final structure, and the final write.

5. Structure every note so it is reusable later.
   - Metadata
   - One-sentence summary
   - What it is / why it matters
   - Core mechanism or method
   - Strengths and limitations
   - Relevance to the current project
   - Sources

6. Run a human-writing pass before saving.
   - Match the voice and density of strong existing notes in the repository first.
   - If `humanizer` is installed, use its guidance for English notes.
   - If `humanizer-zh` is installed, use its guidance for Chinese notes.
   - Remove chatbot framing, inflated significance claims, vague attributions, promotional wording, filler transitions, formulaic “future work / challenges” sections, forced rule-of-three lists, em-dash-heavy punchiness, and slogan-like endings.

7. Update `knowledge/INDEX.md`.
   - Add a one-line entry with topic and project relevance.
   - Keep the index short and scannable.

## Rules

- Default to the current repository root's `knowledge/` folder. Create it if missing.
- Keep notes concise, decision-useful, and readable on the first pass.
- Prefer durable summaries over long quotations.
- For papers and models, include source links directly in the note.
- Knowledge notes should sound like a careful teammate, not a press release, model card, or pasted chatbot answer.
- Prefer direct statements, concrete details, specific sources, and simple verbs like `is`, `has`, `shows`, and `uses`.
- Trust the reader. Explain less, say more.
- Use first person only when marking project judgment in sections like `Relevance` or `Open Questions`, not when stating sourced facts.
- If subagents are used, treat them as drafting and synthesis help only. The parent agent owns final review and final persistence.
- If the user asks for interpretation, add a project-specific "Relevance" section.
- If the user asks to "remember" a conclusion from the conversation, save it as a structured note instead of leaving it only in chat history.
- If the repository already has strong knowledge notes, match their voice and density before reaching for generic template prose.

## Advanced

See [REFERENCE.md](REFERENCE.md) for naming rules, note templates, subagent drafting patterns, writing rules, source policy, and index maintenance conventions.
