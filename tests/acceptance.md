# Acceptance scenarios

These scenarios test an adapter or agent manually; they are not claims of automated runtime coverage.

| Situation | Expected behavior |
|---|---|
| Existing project knowledge, no global root | Read project index; update local note; do not invent a global directory |
| Explicit private global root + project root | Read both indexes, only relevant notes; route by scope |
| Same topic already indexed | Extend the existing note and preserve unrelated edits |
| Project-specific failure reveals reusable principle | Save exact project evidence locally; promote sanitized principle with applicability globally |
| Global store is shared but write authority unknown | Do not write private content there; stage locally and disclose pending promotion |
| Current user overrides old project decision | Follow current instruction and update/supersede stale note with evidence |
| Mutable service-limit claim is old | Recheck authoritative source before use; retain verification date |
| Running from project subdirectory | Resolve declared project root; do not create accidental nested knowledge store |
| Agent changes framework | Same Markdown notes and indexes remain readable; adapter resolves roots and installs its own entry point |
| Profile changes | Do not inherit another profile's global root without explicit configuration |
| Two agents edit same note | Detect conflicting revision; merge/review rather than silently replace |
| Remote vault not mounted | Write only authorized staging area and report pending sync, not remote success |
| Credentials appear in evidence | Exclude secrets from both scopes; link sanitized evidence |
| Skill installed but entry point untested | Do not claim automatic recall; report installation and remaining host test |
| User asks to save a lesson | Save/index/verify the note, not merely promise to remember |
