# Design log: Learn PHP static rebuild (2026-12-28)

A lean, one-round DADA run. It is **not complete** by the skill's rules: see "Not done".

## Traversal Plan
- Brief: the deployed site downloaded instead of rendering; redo it as a static multi-page site.
- Mode: Adaptive (learners). Run type: Full. Cost: lean.
- Inventory: index, features, syntax, benefits, examples, contact, 404, contact error / sent / popup-blocked states.
- Cause (R0, measured with curl): the Vercel deployment returned raw PHP source as `application/x-httpd-php`. The repo's later Laravel app needs a PHP server too. `learnphp.shadw.app` returned 502.
- Palette: php.ini `highlight.*` roles, one hue per page; grounds from the phpinfo() table. Purple darkened to #5f63a6 for contrast. Min pairwise dE76 36.6; white on the hues 5.6 to 12.2:1. Light only.

## Move M1 (BREAK): the landing is one request through PHP
Source file, "PHP runs", what the browser gets, then one tile per page. Advanced pole: the hero is the fact that broke the old deploy. Acceptable pole: five plain links, 56px or taller.
Rejected: a card grid with no claim; keeping the PHP-array listing (needs a second reading to see the rows are links).

## Panel, round 1 (one agent per seat; reports not kept in the repo)
#### Resolutions, round 1
| Finding | Resolution |
|---|---|
| Krug: tiles read as statistics | ADAPT: link arrow, then code tokens replaced the large counts |
| Mace: ink on the purple band about 4.4:1 | ADAPT: #5f63a6 with white text |
| Mace: scrollable code blocks unnamed | ADAPT: role=region and aria-label |
| Mace: aria-invalid and focus unverified | OVERRULE (premise refuted: contact.js sets both) |
| Cairo: hero file lacked `<?php` | ADAPT |
| Cairo: semicolon rule too absolute | ADAPT |
| Cairo: `int` and `:` miscoloured | ADAPT |
| Cairo: "offers to save it" too absolute | ADAPT |
| Debord: counts outshout the demonstration | ADAPT: code tokens |
| Debord: brochure paragraph after the hero | ADAPT: replaced with what the flow shows |
| Debord: outputs described as run for this build | ADAPT: "recorded"; php is not installed here, so not re-run |

## Measured at the final state (Chrome, 1280x800 and 375x812)
All seven pages: sideways overflow 0, non-inline controls under 44px 0, text under 12px 0, console errors 0. Tiles bottom edge 502px and 569px. Contact submit was stubbed; nothing was sent to GitHub.

## Not done
Second panel round (fixes above are measured, not re-judged), Marinetti and Holmes seats, anchor graph labels and ledger, S4 push, ledger import, dark theme, check on a real phone, live deploy check.
