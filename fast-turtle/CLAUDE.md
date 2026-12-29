# Fast Turtle — Leonardo Nespolon

Leonardo chose this exact design for his personal website. Open the root index.html locally to see it. Click the poster (the turtle) to move to the next section: Home, Running, Projects, Reads, Find me. Each section has its own pose (Find me uses the Explore pose). Home shows the full poster with LEONARDO NESPOLON. In the other sections it shrinks to a banner with the section title on the left and a smaller turtle on the right, and the turtle sprints between the two (CSS .side and .moving, move() in the script). The letters U, I, G, J, C, T, F and M were drawn to match the original alphabet. The poster exports in artwork/ keep the name. Leonardo wants one section at a time, not a long scroll, and an animated transition between Home and the section banners. The menu goes straight to a section. Each section has its own link (#running and so on). The poster is one button, and the cue in its red margin names the next section. Click the pace stamp in Running to cycle through the mileage facts. The mileage stamp on Home is a link to Running. Click the LN logo ("Behind the mark") for the close-up; the logo, the poster and the stamp there all lead back to the section it was opened from.

## Editing

Edit source.html, the original self-contained HTML fragment with inline CSS, editable SVG paths and JavaScript. From fast-turtle/ run python3 build.py to regenerate the root index.html and artwork/*.svg. Never edit index.html by hand. The {{placeholders}} in source.html are filled in by the build. It keeps the mileage and its date already in index.html, so a rebuild never restores an old number. It also uses the Home text as the page description. The build needs only the Python standard library. The SVG exports omit the CSS paper grain. Keep the existing vector paths as the starting point.

## Mileage

The total lives in index.html, on the single running-km-number element (data-target, plus data-updated once a date is known). To record a new one, run `python3 build.py --km 2400.5 --date 2026-12-29`. The Strava workflow runs the same command with the numbers typed into it; there is no live Strava sync. The build stops without writing anything if the number is negative or not a plain number, if the date is not valid, or if the element is missing or appears twice.

The date is the day the total was supplied. Never fill it from a page load or an ordinary rebuild. The current total has no recorded date, so the page shows none. The track in Running shows the way between two 1,000 km markers: call the next one a milestone, never a goal. data/running-log.json has only five weeks with gaps, so do not work out months or streaks from it.

## Browser support

The page has to work in every current browser and on every device, and degrade cleanly in older ones. Test in Chromium, Firefox and WebKit. Size things with calc(N*var(--u)), not cqw directly: --u has a fallback for browsers without container units. Keep the text variation selector (U+FE0E) after the ↗ arrows, or iPhones may show them as emoji. The paper grain is plain black noise because blend modes failed in WebKit. Put hover movement inside @media(hover:hover). Phones and portrait tablets fill the screen with cream and keep the footer after the content (100vh, then 100svh). On phones the two lines of the name move apart and the turtle runs between them; never stretch the drawing.

## Design decisions

Keep the vermilion #ff4321, cream #fff0cc and ink #13120f print palette, custom condensed lettering, interlocking LN mark, star, racing shades, knotted judo belt, branded shoes, and 03:28:59 shell inscription. The poses are Sprint, Jog, Build, Read and Explore. Keep Serravalle and the town game out of this version. Avoid generic portfolio cards and decorative effects that compete with the poster.

## Adding a read

Reads is a pile of books; podcasts are cassette tapes. Leonardo chose the pile over an upright shelf because the titles are easier to read. To add a read, put a new list item on top and update the number on the stamp.

## Homepage

build.py writes the root index.html, including the Clarity analytics snippet. #stuff, the old name of Reads, still opens Reads.

GitHub Pages deploys from main. Leonardo asked for all work to stay on the fast-turtle branch until Leonardo approves deployment.

## Still open

- lab.html and the article templates keep the older design. Leonardo removed the Lab link until there is a first experiment to show. Restyle these pages before linking them again.
- The dark theme, the Konami retro mode and the empty Writing section of the previous homepage are left out.
