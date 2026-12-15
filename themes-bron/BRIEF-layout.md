# Layoutteam: brief (Studiehub ICT)

Context: "Studiehub ICT" is a Dutch single-page study site (flashcards, quiz, Python/SQL code editor, open questions, mix, practice exams, summaries) for a student.
Themes are switched with `<html data-skin="NAME">`. The student wants the themes to differ in LAYOUT too, not only in colours. Each theme should have its own clear character.

## Your job
Design the layout and typography of ONE theme (named in your prompt, with a concept). Write ONLY `/tmp/srv/themes/NAME.layout.css`.
- Every selector must start with `:root[data-skin=NAME]`, so nothing leaks into other themes.
- NO colour literals at all: no hex, rgb, hsl or named colours. Use only `var(--token)`, `color-mix(in srgb, var(--a) N%, var(--b))`, `transparent` and `currentColor`. A separate colour agent is designing the palette for this theme at the same time. The tokens are --sea (header bg), --land (page bg), --card, --ink, --soft, --brown (secondary accent), --mag (primary accent), --line, --ok, --bad, --on-mag, --on-ok, --on-bad, --on-brown, --good-bg, --bad-bg, --note-bg, --code-bg, --code-ink.
- You MAY set `--font`, `--mono` and `--radius` inside `:root[data-skin=NAME]{}`. Fonts: only system font stacks (for example Georgia/Charter/"Iowan Old Style" for serif, ui-monospace/Consolas for mono), or Overpass / "Overpass Mono", which are already loaded. Do not use @import or external URLs.
- Change structure with CSS only. Examples: header and nav arrangement (sticky top bar, vertical sidebar nav on wide screens, segmented control, underline tabs), card shapes and borders, shadows, spacing and density, heading styles, the flashcard look, the quiz option look, the summary layout, button shapes, and decorative ::before/::after elements.
- Do not edit index.html or any other file. Never write inside /mnt/project-files.

## Read first
The <style> block and the <body> markup of /mnt/project-files/studietool/index.html (read-only). Important ids and classes: header.band, .wrap, #perioden, .skin selects, h1, .lead#sub, #stats .prog, nav#nav a[aria-current], main sections per tab, .chips, button.b(.alt/.mag/.ok), .grid, .side, .fc (flashcard), .qbox, .opt(.good/.wrong/.kies), .uitleg, .codewrap/textarea#ed/pre.hl (code editor overlay: the textarea and pre.hl MUST keep identical font, padding, line-height and border so the caret lines up), .nums, .sumgrid/.sumnav/.sumtopic/.punt/summary.pkop/.pbody, .topics/.topic, .xrev, .big, footer.
/tmp/themes/oude-themas.css shows the old small skin tweaks, for reference.

## Hard requirements (usability first)
1. Everything must keep working. Do not hide functional elements. Tap targets stay at least 44px. Focus outlines stay visible. Do not put text on top of other text.
2. There must be no horizontal overflow at 390px wide. Wide-screen-only layout changes (such as a sidebar nav) must sit inside @media (min-width: …) and fall back gracefully on mobile.
3. The code editor: never change the padding, font, line-height, tab-size or white-space of only one of `.codewrap textarea` and `.codewrap pre.hl`. Change both identically, or leave both alone.
4. Readable typography: body text at least 15px, line-height at least 1.45, max line length around 75ch.
5. The theme must look clearly different from the others and be coherent with its concept. Be tasteful, not gimmicky. A student studies with it for hours.
6. Look at your work. A local server runs on http://localhost:8765, and /tmp/srv/index.html already loads your file (plus the colour file). Run
   `NODE_PATH=$(npm root -g) node /tmp/themes/shot.js NAME` and view the PNGs it writes to /tmp/themes/shots/NAME-layout/ with your Read tool. Pass that folder as the 2nd argument: `node /tmp/themes/shot.js NAME /tmp/themes/shots/NAME-layout`. Check the desktop and mobile shots, in light and dark. Use at most 4 screenshot runs, because the machine is shared by 20 agents.
7. Finish with a reply of at most 6 lines: the layout idea (in English), the key changes, and any risk you noticed.
