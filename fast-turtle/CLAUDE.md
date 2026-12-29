# Fast Turtle — Leonardo Nespolon

Leonardo chose this exact design for his personal website. Open index.html locally to see it. Click the poster to cycle through five poses. The menu shows one section at a time, as Leonardo asked; do not turn it into one long scroll. Each section has its own link (#running and so on). Click the pace stamp in Running to cycle through the mileage facts. Click the LN logo or the mileage stamp for the detail view.

## Editing

Edit source.html, the original self-contained HTML fragment with inline CSS, editable SVG paths and JavaScript. From fast-turtle/ run python3 build.py to regenerate index.html and artwork/*.svg. The build copies the current mileage from the root index.html, so a rebuild never restores an old number. The build needs only the Python standard library. The SVG exports omit the CSS paper grain. Keep the existing vector paths as the starting point. The letters U, I, G, J, C, T and X were added later for the section headings, and are defined in the Running heading so the artwork exports stay unchanged.

## Design decisions

Keep the vermilion #ff4321, cream #fff0cc and ink #13120f print palette, custom condensed lettering, interlocking LN mark, star, racing shades, knotted judo belt, branded shoes, and 03:28:59 shell inscription. The poses are Sprint, Jog, Build, Read and Explore. Keep Serravalle and the town game out of this version. Avoid generic portfolio cards and decorative effects that compete with the poster.

## Production work still open

Leonardo asked to preserve the approved visual identity and to work only on the fast-turtle branch until he approves deployment. GitHub Pages deploys from main.

Already in the preview: the full reading list, working links, page description, favicon and the running-km-number markup that the Strava workflow patches.

Still to do on integration into the root homepage (original reviewed at ec2c2f2):
- Verify the copy with Leonardo.
- Change ../lab.html to lab.html and add the Clarity snippet (left out of the preview so it does not count test visits).
- Keep the custom domain (CNAME), and point build.py's output at the root page.
- Update DESIGN.md and decide how lab.html and the article templates should look.
- Decide on the dark theme and Konami retro mode, which the preview does not have. The empty Writing section is also left out.
