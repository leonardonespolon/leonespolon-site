# Fast Turtle — Leonardo Nespolon

Leonardo chose this exact design for his personal website. Open index.html locally to see it. Click the poster (the turtle) to move to the next section: Home, Running, Projects, Reads, Find me. Each section has its own pose (Find me uses the Explore pose). Home shows the full poster with LEONARDO NESPOLON. In the other sections it shrinks to a banner with the section title on the left and a smaller turtle on the right, and the turtle sprints between the two (CSS .side and .moving, move() in the script). The letters U, I, G, J, C, T, F and M were drawn to match the original alphabet. The poster exports in artwork/ keep the name. Leonardo wants one section at a time, not a long scroll, and an animated transition between Home and the section banners. The menu goes straight to a section. Each section has its own link (#running and so on). Click the pace stamp in Running to cycle through the mileage facts. Click the LN logo or the mileage stamp for the detail view.

## Editing

Edit source.html, the original self-contained HTML fragment with inline CSS, editable SVG paths and JavaScript. From fast-turtle/ run python3 build.py to regenerate index.html and artwork/*.svg. The build copies the current mileage from the root index.html, so a rebuild never restores an old number. The build needs only the Python standard library. The SVG exports omit the CSS paper grain. Keep the existing vector paths as the starting point.

## Browser support

The page has to work in every current browser and on every device, and degrade cleanly in older ones. Test in Chromium, Firefox and WebKit. Size things with calc(N*var(--u)), not cqw directly: --u has a fallback for browsers without container units. Keep the text variation selector (U+FE0E) after the ↗ arrows, or iPhones may show them as emoji. The paper grain is plain black noise because blend modes failed in WebKit. Put hover movement inside @media(hover:hover).

## Design decisions

Keep the vermilion #ff4321, cream #fff0cc and ink #13120f print palette, custom condensed lettering, interlocking LN mark, star, racing shades, knotted judo belt, branded shoes, and 03:28:59 shell inscription. The poses are Sprint, Jog, Build, Read and Explore. Keep Serravalle and the town game out of this version. Avoid generic portfolio cards and decorative effects that compete with the poster.

## Production work still open

Reads is a pile of books; podcasts are cassette tapes. Leonardo chose the pile over an upright shelf because the titles are easier to read. To add a read, put a new list item on top and update the number on the stamp.

Leonardo asked to preserve the approved visual identity and to work only on the fast-turtle branch until he approves deployment. GitHub Pages deploys from main.

Already in the preview: the full reading list, working links, page description, favicon and the running-km-number markup that the Strava workflow patches.

Still to do on integration into the root homepage (original reviewed at ec2c2f2):
- Verify the copy with Leonardo.
- Add the Clarity snippet (left out of the preview so it does not count test visits).
- Keep the custom domain (CNAME), and point build.py's output at the root page.
- Update DESIGN.md and decide how lab.html and the article templates should look.
- Leonardo removed the Lab link until there is a first experiment to show. lab.html itself stays; restyle it before linking it again.
- Decide on the dark theme and Konami retro mode, which the preview does not have. The empty Writing section is also left out.
