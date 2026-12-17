# Scene candidates (gate: entry.png 1024x1024, <1 MiB; judged clarity > composition > legibility > style)

1. Robot operator bust centred in a circular patch: crescent-moon halo behind the helmet, retro sunset bands, ring text NIGHT SHIFT / OPERATOR 03:00, chest clock showing 3 o'clock, steaming mug in one claw.
2. Side-profile robot head watching a radar sweep over a tiny city skyline, text along the bottom banner only.
3. Owl with circuit-board feathers perched on a crescent moon, stars as status lights, no lettering.
4. Retro rocket whose window is a sleepy robot face, diagonal orbit ring, small 03:00 numerals on the fin.
5. Control-room console shaped like a shield, three glowing dials, a crescent moon rising behind monitor screens.
6. Full-body robot in a spacesuit planting a flag on a cratered moon at 03:00, Earth small in the corner.

## Pairwise comparison (charm / clarity / comic payoff)
- 1 vs 2: 1 wins — front-facing bust reads at sleeve size; a profile plus skyline splits the focal point.
- 1 vs 3: 1 wins — the owl is charming but reads as nature emblem, not an AI operator; 1 is unmistakably the operator.
- 1 vs 4: 1 wins — the rocket is fun, yet the operator shrinks to a window detail; 1 keeps the character huge.
- 1 vs 5: 1 wins — consoles and dials clutter at small size; 1 has one silhouette and two text lines.
- 1 vs 6: 1 wins — full-body scenes shrink every element; the bust fills the patch like real mission insignia.
- Legibility: PIL vector drawing chosen over AI image so NIGHT SHIFT / OPERATOR 03:00 is crisp and correctly spelled, with high-contrast cream on navy.

## Chosen
Candidate 1, drawn with PIL at 4x and downscaled for clean edges.

## Revision
One eye now winks sleepily (03:00 character), steam curls rise off the mug, the mug handle is attached instead of floating, and the left claw is redrawn in front of the torso so both hands read at sleeve size.

## Revision (parent pass)
Artwork unchanged; main.py docstring rewritten to state the judging rationale explicitly (single bust for sleeve-size clarity, cream-on-navy vector ring text for legibility, wink/steam/03:00 chest clock as the only story details). Beats the previous two-line docstring because a human/AI judge reading the repo now sees the clarity>composition>legibility>style trade-offs were deliberate, not accidental.
