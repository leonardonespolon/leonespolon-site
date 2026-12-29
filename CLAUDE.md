## Homepage

`index.html` is generated, so do not edit it by hand. Edit `fast-turtle/source.html`, then run `python3 build.py` in `fast-turtle/`. Read [fast-turtle/CLAUDE.md](fast-turtle/CLAUDE.md) first.

# leonespolon-site

Personal website for Leonardo Nespolon.

## Stack
- Plain HTML/CSS/JavaScript, no frameworks. A small Python script puts the homepage together
- Static files served directly

## File Structure
- `index.html` — homepage, generated from `fast-turtle/source.html`. The Strava workflow updates the mileage in it
- `fast-turtle/` — homepage source, build script and poster artwork
- `lab.html` — Lab page, not linked from the homepage
- `article-template.html` — template for articles at root level
- `writing/_template.html` — template for articles in the writing/ directory (use relative paths: `../public/style.css`, `../index.html`)
- `public/style.css` — stylesheet for the Lab page and the article templates; the homepage does not use it
- `public/` — static assets (favicons, shared CSS)

## Design
Always read `DESIGN.md` before making any visual or UI decisions.
All fonts, colors, spacing, and aesthetic direction are defined there.

## Rules
- No frameworks or build tools beyond `fast-turtle/build.py`
- Do not restructure files without asking first
- Prefer editing existing files over creating new ones
