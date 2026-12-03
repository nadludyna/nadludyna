---
name: tidy-up
description: Put a page, window or app screen in order by running every design skill on it and merging what they find. Renders every state, size and theme; sends the screenshots to independent reviewers at once (ui-review, design-critique, accessibility-review, ui-compare, ux-copy, humanizer, dataviz, design-system); checks each finding against the project's rules; fixes with ui-polish; renders again and re-reviews until nothing sticks out; shows before and after. Use when the maintainer says "наведи порядок", "докрути", "отполируй", "сделай красиво", "убери пустоту/кривизну", or after any change to what a user sees.
---

# Tidy up

The conductor for putting a UI in order. It plays almost nothing itself: it renders the screens,
hands them to the skills that each see one thing well, merges what they find, keeps what the
project's rules allow, has it fixed and looks again. The maintainer judges by looking, so
everything works on screenshots: nothing is done until every state looks right at every size, in
every theme.

A project keeps its own part in `.claude/skills/tidy-up/SKILL.md` (its limits, how to render it,
what was learned there). Read that first, then this.

## The skills it runs

Call each by its exact name. A skill missing in this session: do its part by hand from "What the
eye checks" below, and name the missing ones in the summary.

| When | Skill | What it gets, what it gives |
|---|---|---|
| always | `ui-design-review:ui-review` | the screenshots: a ranked list of what to fix (hierarchy, spacing, consistency, states, mobile) |
| always | `design:design-critique` | the same screenshots: a second critic, usability and hierarchy |
| always | `design:accessibility-review` | both themes, keyboard run: contrast, focus, targets, screen reader names |
| any words on screen | `design:ux-copy` | every label, button, error, empty state, in the project's language rules |
| any prose a person reads (an intro, help, about, a result's text) | `humanizer:humanizer` | strips AI tells; never for one-word labels |
| a screen others also have (onboarding, settings, stats, empty, paywall, pricing) | `ui-design-review:ui-compare` | how real products lay out the same screen, and what this one does differently |
| a chart, stat tile, meter, KPI row | `dataviz` | marks, colours in both themes, the tile's shape |
| colours, gaps, radii or sizes typed by hand | `design:design-system` | values that should be one token and aren't |
| words in more than one language | `deepl:translation-rules` | the other languages follow the changed one; DeepL tools translate |
| the screen needs a new look, not polish | `frontend-design:frontend-design`, `mattpocock-skills:prototype` | variants to choose from: a fork, shown to the maintainer before anything is built |
| fixing | `ui-design-review:ui-polish` | the merged list, fixed in the project's own style (with the project's `ui-change`, if it has one) |
| something moves, jumps or breaks only sometimes | `superpowers:systematic-debugging` | the cause, reproduced before it is fixed |
| the diff is ready | `simplify` | the changed code cleaned up |
| before saying done | `superpowers:verification-before-completion` | the evidence read, not assumed |

## 1. Know the limits

- Read the project's part, its `AGENTS.md`, `DESIGN.md` and decisions. A prettier change can still
  break what the project is for: in a game that measures something, ornament, words, colours and
  sounds must not lean toward an answer; in a tool, nothing may hide a state or a failure.
- Keep the project's own look: its fonts, themes, words (typeTrain: Space Grotesk and Geist Mono;
  TOP 10 GIER: dark only, Rajdhani). For a desktop app's own window, ТЯГА
  ([nadludyna/tyaga](https://github.com/nadludyna/tyaga), `docs/ui-principles.md`) is the
  reference: the frame the page draws, the line-art ornament, the tonal buttons, Onest.
- Write these limits down in a few lines: every reviewer gets them.

## 2. Render every state

- Build and run the real thing the project's way (its part says how; otherwise the `run` skill).
  When pages are embedded in a binary, rebuild and restart after every change and stop the old
  server by its port: a stale server quietly serves the old page. Without a repo (a screenshot or
  a URL in chat), work from what was given and say what could not be rendered.
- Playwright, deviceScaleFactor 1 for your own eyes, 2 for what the maintainer sees. The sizes the
  project ships at (its window, a wide tab, a laptop at 1366, a phone ~390–420 px), dark and
  light, every state (start, each kind of screen, empty, loading, error, the longest content and
  language, the shortest), and once with the keyboard only.
- Crop the details (header, footer, card edges, icons) and enlarge them 2×: an error of 1–2 px
  only shows there. Keep this set: the same shots are taken again after every fix.

## 3. Review: many eyes at once

- Give each reviewer skill its own sub-agent, all in one message so they run in parallel: the
  screenshot paths, the limits from step 1, the skill to run, and the part of the table it
  covers. Not your own opinion: a reviewer handed a conclusion returns it confirmed.
- Look yourself too, with "What the eye checks", while they work.
- Merge: one list, duplicates joined, each finding with the screen, size and theme it shows on.
  Check every finding against the limits and the code: drop what the project's rules forbid or
  what isn't there, say why in one line. Rank by what the eye hits first.
- A real choice among the findings (a new look, removing something, a new name) goes to the
  maintainer once, with the rendered options and a recommendation. Everything else is just done.

## 4. Fix

- `ui-design-review:ui-polish` on the merged list, in the project's style; the project's own
  change checklist (`ui-change` in typeTrain) for each change. A bug is reproduced first.
- Before inventing a fix, search the web: current CSS (container query units, `light-dark()`,
  `text-wrap`, `:has()`), how comparable apps lay out the same screen. Only what the project's
  engine supports (WebView2 and recent Chromium for the desktop apps).

## 5. Look again

Re-take the exact shots and compare them with the ones before, every one, not only the changed.
Run `ui-design-review:ui-review` once more on the after shots, in a fresh sub-agent: a fix can
make a new problem. Repeat 4–5 until a round finds nothing that matters. Then the project's checks,
`simplify` on the diff, `superpowers:verification-before-completion`.

## 6. Show

Before and after, side by side, the changed screens first; what each reviewer found, what was
fixed, what was dropped and why, in plain words. Which skills ran, which were missing.

## 7. Learn

When the maintainer points at something this list didn't catch, write it down in the same PR: in
the project's part if it is about that project only, here (a PR to nadludyna/nadludyna) if it
would hold in any project.

## What the eye checks

The conductor's own look, and the fallback for a missing skill.

**Size.** Every element sized for its role: no small drawing lost in a big box, no big control
for a minor action. Text and pictures stay readable at the smallest size.

**Empty space.** No large blank areas. When the free space varies (screens of different length),
one element absorbs it, usually the picture, on a soft panel so the space looks meant; if nothing
can, the container gets smaller. A window that fits its content (ТЯГА) beats a fixed one with
holes.

**Placement.** Nothing overlaps what it shouldn't: a progress line, a status or a control gets its
own row instead of lying on the ornament. Things that belong together share an edge or a
baseline; paddings are symmetric; the optical centre beats the box centre (trailing
`letter-spacing` pushes a word left: cancel it with a negative margin).

**Crookedness.** Patterns line up with the marks on them (dashes between dots look broken; a plain
line doesn't). Equal things get equal gaps, radii, stroke widths and icon sizes. Objects stand on
what they stand on: a wheel touches the top of its line, not its middle.

**Text.** Headings `text-wrap: balance`, paragraphs `pretty`; no single word alone on the last
line of a heading. One rhythm of gaps from title to text to actions. A label meant for one line
stays on one line in every language and at every zoom.

**Pictures.** One line style per project: the same stroke width, round caps and joins, the accent
for what matters, faint tiers for ornament. Nothing clipped or outside its viewBox, drawings scale
together, and none gives away what it shouldn't.

**Motion.** Small and with a reason (something moves because something happened), never under text
being read, off with `prefers-reduced-motion`. Nothing that keeps resizing itself frame after
frame: watch a few frames after the page settles.

**Window** (desktop apps only). The app's own frameless window, the page draws the frame and the
buttons: drag by the header and free areas, never by a control; pin, minimise and close where the
system has none of its own; transparent corners checked with `omitBackground`.

## Learned

- A window the page draws itself (frameless, transparent corners, its own buttons, ornament in the
  header and along the bottom) reads as a product; the system frame reads as a web page (ТЯГА,
  then Heurystyka).
- A progress line drawn on top of the ornament looked like a mistake (Heurystyka's road over the
  hills): it got its own row.
- A short screen in a tall fixed window left a band of nothing: the card fills the height and the
  picture takes the rest (Heurystyka).
- Words on screen are part of the product: a tagline in a game that measures thinking can tilt the
  measurement (Heurystyka's rejected "szybko czy wolno?").
- A label that fits its line at one zoom and wraps at a slightly larger one made a screen scaled
  to its window rescale every frame, and run into the footer in some frames only (typeTrain's
  stats): keep such labels short, and check that the zoom settles.
