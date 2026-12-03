---
name: tidy-up
description: Put a page, window or app screen in order: size, placement, empty space, alignment, text and pictures, judged on rendered screenshots. Use when the maintainer says "наведи порядок", "докрути", "отполируй", "сделай красиво", "убери пустоту/кривизну", or after any change to what a user sees.
---

# Tidy up

The shared checklist for every nadludyna project with a UI. The maintainer judges the result by
looking at it, so this works on screenshots, not on the CSS: nothing is done until every state
looks right at every size, in every theme.

A project keeps its own part in `.claude/skills/tidy-up/SKILL.md`: its limits, how to render it,
and what was learned there. Read that first, then this.

## 1. Know the limits

- Read the project's `AGENTS.md` and its decisions. A prettier change can still break what the
  project is for: in a game that measures something, ornament, words, colours and sounds must not
  lean toward an answer; in a tool, nothing may hide a state or a failure.
- Keep the project's own look: its fonts, its themes, its words (typeTrain has Space Grotesk and
  Geist Mono, TOP 10 GIER is dark only in Rajdhani). For a desktop app's own window, ТЯГА
  ([nadludyna/tyaga](https://github.com/nadludyna/tyaga), `docs/ui-principles.md`) is the
  reference: the frame the page draws, the line-art ornament, the tonal buttons, Onest.

## 2. Render every state

- Build and run the real thing the project's way; when its pages are embedded in a binary,
  rebuild and restart after every change and stop the old server by its port (a stale server
  quietly serves the old page).
- Playwright, deviceScaleFactor 1 for your own eyes, 2 for anything the maintainer will see. The
  sizes the project ships at (its window, a wide browser tab, a phone ~420 px), dark and light,
  every state (start, each kind of screen, empty, loading, error, the longest content, the
  shortest), and once with the keyboard only.
- Crop and enlarge the details (header, footer, edges of cards, icons) to 2×: an error of 1–2 px
  only shows there.

## 3. Look for

**Size.** Every element is sized for its role: no small drawing lost in a big box, no big control
for a minor action. Text and pictures stay readable at the smallest size.

**Empty space.** No large blank areas. When the free space varies (screens of different length),
let one element absorb it, usually the picture, on a soft panel so the space looks meant; if
nothing can, make the container smaller. A window that fits its content (ТЯГА) beats a fixed one
with holes.

**Placement.** Nothing overlaps what it shouldn't: a progress line, a status or a control gets
its own row instead of lying on the ornament. Things that belong together share an edge or a
baseline; paddings are symmetric; the optical centre beats the box centre (trailing
`letter-spacing` pushes a word left: cancel it with a negative margin).

**Crookedness.** Patterns line up with the marks on them (dashes between dots look broken; a
plain line doesn't). Equal things get equal gaps, radii, stroke widths and icon sizes. Objects
stand on what they stand on: a wheel touches the top of its line, not its middle.

**Text.** Headings `text-wrap: balance`, paragraphs `pretty`; no single word alone on the last
line of a heading. One rhythm of gaps from title to text to actions. The project's language
rules (who is addressed and how, what a button says).

**Pictures.** One line style per project: the same stroke width, round caps and joins, the
accent for what matters, faint tiers for ornament. Nothing clipped or outside its viewBox,
drawings scale together, and none gives away what it shouldn't.

**Motion.** Small and with a reason (something moves because something happened), never under
text being read, and off with `prefers-reduced-motion`.

**Window** (desktop apps only). A desktop app's own window (frameless, the page draws the frame and the buttons):
drag by the header and the free areas, never by a control; pin, minimise and close where the
system has none of its own; transparent corners checked with `omitBackground`.

## 4. A second opinion and new ideas

- `ui-design-review:ui-review` on the screenshots for a list nobody here is anchored on;
  `ui-design-review:ui-polish` to fix it; `frontend-design` for a new direction; `dataviz` before
  touching a chart.
- Search the web before inventing a solution: current CSS (container query units, `light-dark()`,
  `text-wrap`, `:has()`), how comparable apps and games lay out the same screen. Use what the
  project's engine supports (WebView2 and recent Chromium for the desktop apps).

## 5. Fix, then show

Fix what the eye hits first. Re-render the exact same shots after every change and compare them
with the ones before. Run the project's checks. Show the maintainer before and after, in plain
words.

## 6. Learn

When the maintainer points at something this list didn't catch, write it down in the same PR:
in the project's part if it is about that project only, here (a PR to nadludyna/nadludyna) if it
would hold in any project.

## Learned

- A window the page draws itself (frameless, transparent corners, its own buttons, ornament in
  the header and along the bottom) reads as a product; the system frame reads as a web page
  (ТЯГА, then Heurystyka).
- A progress line drawn on top of the ornament looked like a mistake (Heurystyka's road over the
  hills): it got its own row.
- A short screen in a tall fixed window left a band of nothing: the card fills the height and
  the picture takes the rest (Heurystyka).
- Words on screen are part of the product: a tagline in a game that measures thinking can tilt
  the measurement (Heurystyka's rejected "szybko czy wolno?").
