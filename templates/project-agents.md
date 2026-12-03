<!--
  The AGENTS.md template for nadludyna's projects (typetrain, tyaga, heurystyka and top10gier follow it).
  It is filled by an agent, together with the maintainer, never alone.

  Step 0: ask first. Before writing anything, ask the maintainer these questions and wait for the answers.
  Each answer decides which parts below stay.
    1. What is the project, and what will be done in it next: active work, fixes only, or a finished
       thing kept as it is? (The less work ahead, the fewer rules: a finished page keeps the base only.)
    2. What is it written in? TypeScript or a UI framework? (→ "Types" and "I/O"; `useEffect` means the
       framework's own: Svelte's `$effect`, Vue's `watch`…)
    3. Does it keep data that other data refers to? Is deleting the feature anywhere (a reset, a
       portable app leaving nothing behind)? (→ "Data")
    4. Where are decisions written down (`docs/decisions.md`?), is there a glossary, and who approves
       a new decision? (→ "Decisions", "Words")
    5. Are there migrations, a public API, releases, feature flags? (→ "Delivery": which doors exist)
    6. How is a bug shown: unit tests, e2e, a test stand, screenshots? (→ "Bugs")
    7. Are there AGENTS.md / CLAUDE.md rules already? The new ones must not contradict them, and are
       written in that file's style (one line per rule, or prose).

  Then: keep "Base" always, keep a part marked (if …) only when the answers say so, name the
  project's real files instead of the generic ones, and show the result before committing.
  CLAUDE.md is one line, `@AGENTS.md`, unless the project already has its own CLAUDE.md: then that
  file ends with `@AGENTS.md`.
-->

## Engineering Workflow & Agent Execution Protocol

### Base (always)
- **Never act on a guess** about what the task is.
- Never write production code while domain terminology, data models, or UX flows remain ambiguous. Resolve open questions upfront so implementation becomes deterministic execution rather than guesswork.
- Always approach requirements from the underlying problem (**why**) before committing to an implementation (**what**).
- **Reproduce Before Fixing:** For UI or behavioral bugs, first build a deterministic reproduction (headless browser check, pixel/DOM assertion, or unit test) that fails on the bug, then apply the fix and re-run the exact same check to verify.
- **No Comment Fig Leaves:** Do not write inline comments to excuse workarounds, explain obvious logic, or leave notes for future sessions. Refactor so the workaround is unnecessary, or encode the edge case in a descriptive test name.
- **Ratcheting Rule:** Never introduce new lint, type, or architectural violations. A touched file leaves no worse than it came.
- **Shared kit.** The README layout, repo settings, topics, description and social preview follow the profile repo, [nadludyna/nadludyna](https://github.com/nadludyna/nadludyna); read its `AGENTS.md` before changing any of them.

### Shared with every nadludyna project (always, word for word)
Word for word the rules in the profile's [AGENTS.md](https://github.com/nadludyna/nadludyna/blob/main/AGENTS.md) ("Working in this repo"): change them there and here together.

- **Ask about forks, not steps.** A clear task is done and shown, not announced. Ask only where there is a real choice (what to build, a design direction, a name for something new: a project, a feature, a mode) or before anything hard to undo (deleting, publishing, a release): once, with a recommendation. Rewording a label that is already there, so that it fits, is not a fork: do it and say so in the summary.
- **The agent merges its own work.** Work goes through a pull request; once its checks are green and the diff, read again, does what was asked, the agent squash-merges it. Green CI shows nothing broke, not that the right thing was done: that re-read is the agent's job. Talk about the change in plain words, not by PR number.

### Decisions (if the project records them)
- Read the relevant decisions before modifying established subsystems to understand why existing constraints exist (Chesterton's Fence).
- A new decision is proposed as an entry in the PR; the PR's review is the approval. Rewriting or removing a recorded decision is asked about first.
- Non-obvious architectural trade-offs go there, not into comments.

### Words (if there is a glossary, or the domain has its own terms)
- **Ubiquitous Language:** Consult the glossary before naming modules, tables, types, or UI concepts. Enforce strict consistency between domain terms and code identifiers; flag and resolve naming collisions immediately.

### Data (if data is kept and referenced)
- **Non-Lossy State:** Default to soft-deletion / archiving (`archived` flags or status states) rather than destructive cascading deletes so historical references remain intact. Data is deleted for real only where the person asked for it.

### Prototypes (if there is UI still being shaped)
- When UI layout or interaction feel is uncertain, build isolated, throwaway prototypes (multiple distinct variants when helpful) to validate behavior before committing to a spec.
- **Strict Separation:** Prototypes are visual/behavioral references only. Never copy-paste prototype code into production—re-implement from scratch adhering to all repository standards and verification gates.

### Look (if there is a UI)
- **Tidy up:** after any change to what a user sees, go through the shared checklist, [skills/tidy-up](https://github.com/nadludyna/nadludyna/blob/main/skills/tidy-up/SKILL.md) in the profile repo, on rendered screenshots. The project's own part (limits, how to render it, what was learned) is `.claude/skills/tidy-up/SKILL.md`, which reads the shared one first.

### Types (if TypeScript)
- Never use `as` type assertions outside dedicated boundary validators or type-guard utilities.
- Prefer `interface extends` over `&` type intersections for object shapes.
- Ban magic strings for query parameters, routes, and event keys; use centralized typed helpers/schemas.

### I/O (if there is a UI talking to a server)
- Never call raw `fetch` or untyped I/O directly inside UI/feature components; route all external calls through typed client modules and handle every promise explicitly.
- Isolate reactive side effects (`useEffect` or equivalent lifecycle hooks) inside dedicated state/hook modules.

### Delivery (if there is active work bigger than one PR)
- **Spec-Driven Decomposition:** Break approved specifications into dependency-ordered atomic tasks (`blocked_by`), starting with prefactoring/shared abstractions so existing and new features share a single source of truth.
- **Stacked Delivery:** Order changes from reversible **two-way doors** (additive schemas, shared components, dark-launched modules behind feature flags) to final **one-way doors** (destructive migrations, public contract switches, flag activation, releases).

### Context (if agents work here in long sessions)
- Keep main orchestrator sessions concise and focused (target < 150k tokens) to prevent reasoning degradation.
- Delegate codebase searches, log audits, bug reproductions, and self-contained implementation tickets to fresh sub-agents with isolated contexts.
- Persist all finalized decisions into repository docs/issues before compacting context (`/compact`).
