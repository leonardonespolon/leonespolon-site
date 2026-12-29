# Design System — leonespolon.com

Always follow this document before making any visual or UI decisions.
Do not deviate without explicit user approval.

This describes the Fast Turtle homepage. The Lab page and the article templates still use the earlier serif design; see "Older pages" at the end.

---

## Aesthetic

A loud, printed poster. Three flat ink colours, heavy condensed lettering and one character: a turtle in sunglasses, a judo belt and running shoes. It should feel like a screen print, not a portfolio or a blog platform. The poster is the main thing on the page, so nothing else competes with it.

---

## Colors

| Token | Value | Usage |
|-------|-------|-------|
| `--hot` | `#ff4321` | Poster background, accents, link hover |
| `--cream` | `#fff0cc` | Page background, turtle, text on ink |
| `--ink` | `#13120f` | Lettering, text, lines, bars, area below the page |

There are no other colours and there is no dark theme. A paper grain (black noise at 20% opacity) covers the whole page.

---

## Fonts

No web fonts are loaded.

| Role | Font |
|------|------|
| Poster titles | Drawn SVG letters, not a font. Draw any missing letter to match |
| Text, menu, row labels | Arial, Helvetica, sans-serif |
| Stamp numbers | Arial, heaviest weight, italic |
| Stamp captions | Courier New, monospace |
| Bars and small details | monospace |

---

## Layout

- Colours and lines always run the full width of the window, never with stripes beside the page
- The content is a centred column up to `1400px` wide, narrower on short screens so that the poster and the text fit together
- `--u` is 1% of the column. Size things with `calc(N*var(--u))`
- `--side` is the space beside the text. Use it for left and right padding
- One breakpoint: `620px`
- On phones and portrait tablets cream fills the screen and the ink footer follows the content at the bottom. Leave the space empty; do not add filler
- One section at a time, never a long scroll: Home, Running, Projects, Reads, Find me
- Each section has its own link: `#home`, `#running`, `#projects`, `#reads`, `#find-me`

---

## Components

### Header
LN mark on the left with a small "Behind the mark" cue that opens the close-up, name in the middle (hidden on phones), menu on the right. It stays at the top. The open section is underlined. On phones the menu has its own row, and only that row stays at the top.

### Poster
- Home shows the full poster with LEONARDO NESPOLON and the Sprint pose
- The other sections show a banner with the section title on the left and a smaller turtle on the right: Running (Jog), Projects (Build), Reads (Read), Find me (Explore)
- On phones the Home poster is taller: LEONARDO above, NESPOLON below, the turtle between them, nothing stretched
- Clicking the turtle opens the next section. The red margin names it: "Next · Running →"

### Note and stamp
A short text on the left and a tilted, outlined stamp (`-5deg`) on the right. On the phone Home page the stamp has its own row. A stamp that does something says so in a visible cue.

### Training log
In Running: the total distance and the turtle on a printed track between two 1,000 km markers, with the same information in words.

### Rows
Full-width lines with a label on the left and a detail on the right, separated by `1px` rules.

### Pile of reads
Links stacked like books, in ink, vermilion and cream. Podcasts are cassette tapes.

### Bars
Ink background with cream monospace text: best times on Home, copyright line in every section.

---

## Motion

- Changing section: the turtle sprints between the full poster and the banner while the titles slide, `650ms`
- Hover: the turtle and the books move slightly, only on devices with a pointer
- No movement when the visitor has asked for reduced motion

---

## Do Not

- Use frameworks (Bootstrap, Tailwind, etc.)
- Add colours, fonts, gradients, shadows or cards
- Redraw or simplify the turtle, the LN mark, the belt, the shoes or the `03:28:59` on the shell
- Turn the page into one long scroll
- Remove the transition between sections

---

## Older pages

`lab.html`, `article-template.html` and `writing/_template.html` use `public/style.css`, which holds their colours, fonts and spacing (Source Serif 4, Instrument Sans, light and dark themes). Nothing on the homepage links to them. Restyle them to match this document before linking them again.
