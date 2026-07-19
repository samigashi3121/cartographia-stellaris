CARTOGRAPHIA STELLARIS — deployment package
===========================================

Live atlas: https://samigashi3121.github.io/cartographia-stellaris/
Source:     https://github.com/samigashi3121/cartographia-stellaris

cartographia-stellaris.html  -> the entire site, self-contained. Open it in a
                                browser, or upload to any static host (rename
                                to index.html if you want it at the root URL).
HANDOFF.md                   -> full technical handoff for the next developer
                                or AI assistant (architecture, data model,
                                scale math, how to add stars, gotchas).
DOSSIER_AUDIT.md             -> dated accuracy audit, correction ledger,
                                source links, and documented uncertainties.
tools/gen_stars.py           -> Python generator for the star position data.
                                Add stars here and run it from any directory;
                                it writes tools/stars_generated.js beside
                                itself (see HANDOFF.md section 9).
tools/stars_generated.js     -> the generator's latest output (matches the
                                array currently baked into the HTML).

No build step, no dependencies, no external assets. Requires WebGL2.
