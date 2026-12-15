# Kleurteam: brief (Studiehub ICT)

Context: "Studiehub ICT" is a Dutch single-page study site (flashcards, quiz, code editor, summaries, practice exams) for a student, Luca.
Its themes are switched with `<html data-skin="NAME">`, and light/dark comes from CSS `light-dark()` plus `color-scheme`.
Luca's feedback: "the pink is not nice to read and not cohesive." He wants well-researched, cohesive, readable color combinations for every theme, in light AND dark mode.

## Your job
Design the palette for ONE theme (named in your prompt). Write ONLY the file `/tmp/srv/themes/NAME.kleur.css`, and give it exactly one rule:

    :root[data-skin=NAME]{--sea:light-dark(#LIGHT,#DARK);--land:...;...}

Define EVERY token below. Each one is `light-dark(#rrggbb,#rrggbb)` with 6-digit hex, except `--sel`, which may be `light-dark(rgba(...),rgba(...))`.
- --sea: header band background (the top area with the title, progress and tabs)
- --land: page background below the header. The active tab also uses this colour, so the active tab looks connected to the page.
- --card: background of cards, panels and inputs
- --ink: main text. It is also the background of the default buttons and the selected chips, with --land as their text colour.
- --soft: secondary text
- --brown: SECONDARY accent. Used for small labels and topic tags as text, the progress bars, the "half correct" state and the summary bullets.
- --mag: PRIMARY accent. Used for the primary buttons ("Nieuwe vragen", "Oefen mijn fouten"), focus outlines, selected/current states, the big score number and the +/- icons in the summary. Do not use pink or magenta for it.
- --line: borders and hairlines
- --ok, --bad: correct/wrong colours, used as text and as filled backgrounds
- --on-mag, --on-ok, --on-bad, --on-brown: text colour ON a filled background of that colour
- --good-bg, --bad-bg: background of the chosen quiz answer when it is right or wrong
- --note-bg: background of the explanation box (it has a --brown left border)
- --code-bg, --code-ink: code editor and code blocks
- --hk (keyword), --hs (string), --hc (comment), --hn (number), --hb (builtin): syntax highlight colours on --code-bg
- --sel: text selection inside the code editor

## Requirements
1. Run `python3 -I /tmp/themes/contrast.py /tmp/srv/themes/NAME.kleur.css`. It must end with `fouten: 0`. It checks WCAG AA: 4.5 for text, 7 for code ink on the code background, and 1.25 for line on card.
2. The palette must be cohesive. Use one clear hue family plus an accent with a reason behind it. Do a little research first (1–3 web searches at most) on good accessible palettes or colour theory for this theme's mood. Build it from proven, systematic scales where they fit, for example Radix, Tailwind or Open Color shade logic.
3. Dark mode must be a real dark palette, not just inverted. Avoid pure #000 backgrounds and over-saturated accents on dark.
4. In each mode, --sea, --land and --card must be visibly distinct from each other but in harmony.
5. Do not change layout or fonts. Another agent owns `/tmp/srv/themes/NAME.layout.css` for the same theme, so do not touch that file or any other file.
6. Look at the result. A local server runs on http://localhost:8765, and /tmp/srv/index.html already loads your file. Run
   `NODE_PATH=$(npm root -g) node /tmp/themes/shot.js NAME` and view a few of the PNGs it writes to /tmp/themes/shots/NAME/ with your Read tool. Use at most 3 screenshot runs, because the machine is shared by 20 agents.
7. Never write inside /mnt/project-files. Read /mnt/project-files/studietool/index.html (its <style>) only if you need to see where tokens are used. /tmp/themes/oude-themas.css shows the old palettes, for reference only.
8. Finish with a reply of at most 6 lines: the palette idea (in English), its main hex values, and the last line of the contrast checker.
