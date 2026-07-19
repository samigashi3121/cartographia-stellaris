# CARTOGRAPHIA STELLARIS — Technical Handoff

This document briefs an AI assistant (or human developer) taking over work on
`cartographia-stellaris.html`. It explains the architecture, the coordinate
math, every subsystem, the data conventions, and the safe way to make changes.

---

## 1. What this is

A **single-file, dependency-free star atlas**: 102 real stars plotted at their
true J2000 positions relative to the Sun, with an accurate top-down Milky Way
for context. It was rebuilt from an earlier Warhammer 40k fan-map engine
("Cartographia Imperialis"), so a few internal names are legacy (documented in
§11). Everything — CSS, JS, WebGL shaders, data, dossier text — lives in the
one HTML file. There are no external assets, no build step, no framework.

Open the file in any modern browser (needs WebGL2). To host: serve the file
as-is from any static host; optionally rename to `index.html`.

## 2. Package contents

    cartographia-stellaris.html   The entire site (~270 KB)
    HANDOFF.md                    This document
    tools/gen_stars.py            Python generator that produced the STARS array
    tools/stars_generated.js      Its latest output (the array now inside the HTML)
    README.txt                    One-paragraph orientation

## 3. Architecture — three stacked layers

1. **`#glCanvas` — WebGL2 3D scene.** Procedural Milky Way (90k particles:
   bar, bulge, six spiral arms, inter-arm disk, plus 14k dark dust particles
   and 3 parallax starfield sheets), rendered into an HDR framebuffer, then a
   two-pass Gaussian blur and bloom composite (`initPost`, `runBloomComposite`).
2. **`#labelCanvas` — 2D overlay**, redrawn every frame (`renderOverlay`):
   distance rings, compass labels, star markers with glyphs, height stems,
   hover/selection brackets, name labels with collision culling, riser plates.
3. **DOM chrome**: topbar (view switch + toggles), left Star Catalog panel,
   right Dossier panel, footer readouts, scanline overlay.

Main loop: `render(time)` → `resize` → `updateCamera` → `renderScene` (GL) →
`runBloomComposite` → `renderOverlay` (2D) → `updateHud`. Adaptive quality:
`recordFrameTime` lowers the drawn particle count if frames are slow.

## 4. The two views and the transition

`state.era` holds the current view: `"galaxy"` or `"local"` (LEGACY NAME —
it was the M41/M42 era switch; do not rename casually, the hash/permalink and
button `data-era` attributes key on it).

- `state.viewMix` crossfades 0→1 (galaxy→neighborhood). Updated in
  `updateCamera` at rate `dt * 2.0` with a **wall-clock backstop**: it force
  -lands within 3.5 s of `state.viewChangedAt` (guards low-FPS machines,
  where the `dt` clamp slows simulation time).
- The galaxy layers draw at alpha `(1 - viewMix)` and vanish completely in
  local view. Local furniture (rings, compass, markers, labels) draws at
  `viewMix`-scaled alpha.
- **The neighborhood chart is anchored at the Sun's true galactic position**
  (`SUN_WORLD`, on the Orion Spur ~26,660 ly from the core), NOT at world
  origin. `localMapToWorld(pos)` maps local chart coords → world coords with a
  grow factor `localGrow()` (0.3→1.0 with viewMix), so the chart *blooms
  outward from the Sun's reticle* during the dive. `starWorld(world)` adds the
  height stem. This anchoring is what makes the scale transition feel
  continuous — do not re-center the local frame at (0,0).

**Camera choreography.** `camera.fly` tweens target/distance and optionally
pitch/yaw: fields `fromPitch/toPitch`, `fromYaw/toYaw`, `pitchArc` (sine arc
added on top mid-flight), and `then` (a chained follow-up fly; used to arrive
top-down at ~90° over the neighborhood, then tilt out to `camera.minPitch`,
35°). While a fly owns pitch, the normal `[minPitch, maxPitch]` clamp is
suspended (search "suspend" in `updateCamera`).

**Opening sequence** (no boot screen; `initBootSequence` just primes it):
page opens top-down over the galaxy → `camera.intro` tilts to 48° over 3.2 s
→ `camera.diveAt` hold (~1.3 s) on the galaxy + Sol reticle → auto
`selectWorld("sol")` (or the star requested by a `#local/<id>` permalink) →
1.4 s dive arriving at ~90° → chained 1.5 s tilt-out to 35°. Any
pointer/wheel input cancels intro, hold, and dive
(`cancelCameraIntro` clears `camera.diveAt`).

The automatic Sol landing uses `selectWorld("sol", { updateHash: false })`.
This deliberately leaves the main landing URL unchanged so refreshing it
replays the complete galaxy establishing shot. A star chosen by the user still
writes `#local/<id>` normally.

**Ambient rotation.** After the intro lands, `camera.autoSpin` turns the map
slowly clockwise (`camera.yaw += 0.038 * dt`, suspended while a fly is
active). Killed permanently by map pointerdown / wheel / reset.

## 5. Coordinate and scale system (the heart of the site)

Map space is 0–1000 in x/y; world space is map − 500 on the XZ plane.

**Galaxy view**: disk radius 470 units = 50,000 ly (`GALAXY_UNITS_PER_KLY =
9.4`). Sun at `SUN_MAP = [252, 521]` → galactocentric R ≈ 249 u ≈ 26.6 kly.
The dashed "SOLAR ORBIT" circle passes through it. A small dashed circle at
the Sun (r = 24.6 u ≈ 2,615 ly) marks the charted volume.

**Neighborhood view** (`STARS[i].pos`, precomputed by `tools/gen_stars.py`):

- Convert RA/Dec (J2000) + distance → galactic l, b via the standard ICRS
  rotation matrix (in the Python tool) → cartesian ly:
  X toward galactic center, Y toward l = 90°, Z toward north galactic pole.
- **Inner zone (d ≤ 15 ly): TRUE LINEAR SCALE, 20 units per light-year.**
  `mapX = 500 + 20·X`, `mapY = 500 − 20·Y`. Height stem `h = 10·Z`
  (vertical drawn at half scale for readability — labeled compromise).
- **Shell zone (d > 15 ly): radius log-compressed by TOTAL distance** so all
  shell stars sit outside the 300 u break ring:
  `r = 300 + 170·ln(d/15)/ln(2615/15)`, azimuth = true galactic longitude,
  stem `h = 70·sin(b)` (latitude direction cue only).
- `RING_SET` draws rings at 5/10/15 ly (linear) and 50/500/2615 ly
  (compressed); the 15 ly ring is the labeled scale break. Deneb (2,615 ly)
  defines the outer edge — do not add stars beyond it without extending the
  formula and `RING_SET`.
- `LOCAL_COMPASS` labels galactic bearings (l = 0° points at the map's +x,
  toward the galactic center — consistent with the galaxy view's geometry).

The HUD (`updateHud`) inverts these mappings for the cursor readout,
including the localGrow/SUN_WORLD offset. If you change any scale constant,
change it in BOTH the Python tool and the JS furniture (rings, HUD).

## 6. Data model

`const STARS = [...]` — 102 records:

    id       stable slug (used in permalinks #local/<id>)
    name     display name
    pos      [mapX, mapY] neighborhood coords (precomputed — see §5)
    h        stem height, world units
    xyz      TRUE galactic cartesian coords in ly (used for 3D neighbor math)
    zone     "near" | "shell"
    dist     light-years (0 for Sol)
    sp       spectral type string (first letter drives colors)
    vmag     apparent magnitude (J-band for the two brown dwarfs)
    con      constellation
    cls      class label (drives glyph + portrait sizing, see §7)
    tier     1 = always labeled at wide zoom, 2 = labeled when closer
    planets  confirmed-ish planet count (candidates noted in lore/tags)
    multi    number of stellar components
    cat      catalogue designations (first one becomes the dossier REF)
    tags     chips shown in the dossier

`const WORLDS = STARS.map(...)` is an **engine alias** adding `seg = con` and
`type = cls` — the legacy renderer/filter code keys on `seg`/`type`. Keep it.

`const LORE = { id: { status, summary: [paragraphs], timeline: [[date, text]] } }`
— dossier content. `FALLBACK_LORE` covers missing entries. `relatedWorlds(id)`
returns the 4 nearest stars by true 3D separation (`dist3d` on `xyz`);
the Relations tab chart prints separations in ly.

## 7. Visual encodings

- **Marker ring color** = `spectralColor(sp)`: real approximate star colors by
  class letter (O blue → M salmon; L/T magenta-purple; D white). Deliberately
  ~2× more saturated than true chromaticity for legibility (true perceived
  colors are pastel; the Sun is white). Tables in `spectralColor` (markers)
  and `spectralRGB` (portraits) — keep them in sync.
- **Glyphs** (`glyphForWorld`, precedence matters): Cepheid → supergiant →
  giant → white dwarf ("wd") → brown ("bd") → planet host ("planets") →
  triple (multi ≥ 3) → binary (multi = 2) → red dwarf → generic star.
  Drawn once into a canvas atlas in `initGlyphAtlas`/`drawGlyph` (tile 64).
- **Portraits** (`paintDossierPortrait`): procedural, seeded by star id —
  limb-darkened sphere colored by class, diffraction spikes, companion dot if
  multi > 1, dashed orbit sketches if planets > 0; radius by class
  (supergiant 62 px … white dwarf 11 px). These are also the loading/fallback
  state if real images are ever added (see §12).
- **Stamps** (`stampFor`): Sol → HOME SYSTEM; Betelgeuse/Antares/Rigel/Spica →
  SUPERNOVA CANDIDATE (red); brown dwarfs → SUBSTELLAR; planet hosts →
  PLANETARY SYSTEM; else CATALOGUED.
- **Labels**: per-star side labels with rectangle collision culling; at pitch
  < 50° they hand off to riser plates (`drawRiserMarkers`, stalk + plate).
  `shouldShowWorldLabel` gates by tier/zoom; `TIER_ZERO_IDS` are always shown.

## 8. UI behaviors

- View switch buttons (`data-era="galaxy" | "local"`), keyboard `e` toggles.
- Toggles (legacy state names): `showRoutes` = distance RINGS,
  `showRift` = height STEMS, `showLabels` = labels. Overlay button hidden
  (no HD art baked).
- Catalog: search + constellation + class filters; rows sorted by distance.
- Permalinks: `#galaxy`, `#local`, `#local/<id>`; kept in sync by
  `syncLocationHash` / `applyLocationHash`. Direct `#local/<id>` loads queue
  that star while preserving the galaxy establishing shot, then switch to the
  neighborhood and fly to it when the opening camera move is ready.
- Backtick ` toggles a debug HUD (also reveals dev-only Bake/opacity
  controls — intended as a developer easter egg).
- Mobile (≤ 620 px): CSS reflows to a bottom-sheet catalog; phones skip
  auto-selection at load (browse-first).
- `prefers-reduced-motion`: skips all choreography, lands directly on Sol.

## 9. How to make common changes

**Add a star (the right way).** Add an `add(...)` line in
`tools/gen_stars.py` (RA/Dec J2000, distance ly, spectral, vmag, etc.), run
`python tools/gen_stars.py` from the package root (or invoke it from any other
working directory) → it prints a sanity table and writes
`tools/stars_generated.js` beside the script. Replace the `const STARS = [...]`
block in the HTML with the new array. Add a matching `LORE` entry. The tool
guarantees correct zone math; never hand-place `pos`.

**Edit dossier text**: edit that id's entry in `const LORE`. Paragraphs are
plain strings; star names listed in `LORE_LINKS` auto-become cross-links.

**Tune feel**: intro duration (`primeCameraIntro`, 3200 ms), hold
(`camera.diveAt = now + 1300`), dive (`duration: fromGalaxy ? 1400 : 700`),
tilt-out (`then: { duration: 1500 ... }`), spin (`0.038` in `updateCamera`),
crossfade (`dt * 2.0`, backstop 3500 ms), galaxy arm shapes (`GALAXY_ARMS`:
`rSun` = radius at the Sun's azimuth, `span` = winding range in radians —
spans currently run bar-edge→rim so the disk has no bald sectors).

**Verify changes** (recommended): serve the file and screenshot headlessly —

    npx playwright ... // or any static server + browser
    node --check <extracted script>   // fast syntax gate

Note: under software WebGL (headless CI), rAF runs slow and the site's
sim-time lags wall-time ~6×; transitions look slow there but are correct on
real GPUs. The viewMix backstop exists for this reason.

## 10. Data accuracy state (be honest when editing)

- Positions: computed from real J2000 RA/Dec + published distances. The
  obscure/modern entries (GJ 1002, Stein 2051, TOI-700, K2-18, LHS 1140,
  Kepler-186, Tabby's Star, GJ 445, nearest-list ≤15 ly) were verified
  against Wikipedia/Gaia-era values during the build.
- Known-uncertain distances (stated in their dossiers): Deneb (~2,615 ly,
  wide error bars), Polaris (323–450 ly debated), Alnilam (1,300–2,000+),
  Mira (~300), Betelgeuse (~550 +90/−49), Albireo (~430; the pair is likely
  unbound per Gaia).
- Planet counts use confirmed or strongest-current counts, with the dossier
  text explicitly identifying disputed/candidate cases (especially Tau Ceti,
  GJ 667 C, Aldebaran and Kapteyn's Star). Refuted claims are stated as
  refuted (GJ 832 c, Kapteyn b/c, GJ 581 d/g, 40 Eri b and 70 Oph's
  historical claims).
- Colors: legibility-exaggerated (see §7). A "true chromaticity" toggle was
  discussed and would be a small table swap.
- A full 102-dossier catalog, history and superlative audit was completed on
  2026-07-18. See `DOSSIER_AUDIT.md` for the correction ledger, sources and
  values intentionally retained as uncertain.

## 11. Legacy names & gotchas (do not "clean up" blindly)

- `state.era` = view ("galaxy"/"local"); `showRift` = stems; `showRoutes` =
  rings; CSS classes like `stamp-amber`, `purity-seal`, `kofi-link`,
  `era-option` are 40k-era names still in use.
- `WORLDS` alias adds `seg`/`type`; filters and archive depend on them.
- `NIHILUS_IDS` and `ROUTES` exist as inert empties; some dead-but-harmless
  helpers remain (`renderCurrentStatusBlock`, `isNihilus` always false).
- The pitch clamp is suspended while a fly owns pitch (top-down arrivals
  exceed `maxPitch`) — keep that guard if you touch `updateCamera`.
- `document.body.classList` "booting" is removed immediately at init; the
  `setEra` fly-kick is guarded by `!applyingHash` for load-time hashes.
- Everything must stay in ONE file (inline CSS/JS; no fetches). localStorage
  is not used anywhere — keep it that way (offline/file:// friendly).
- The topbar hides the support/contact pills at 621–1740 px widths to avoid
  collisding with controls; the phone layout (≤620) re-flows them.

## 12. Discussed-but-not-built (roadmap candidates)

1. **Deep dossiers**: expand each star to multi-section entries (physical
   characteristics / planetary system / observation history).
2. **Real imagery**: tier-1 real telescope images (~12 stars: Betelgeuse ALMA,
   Fomalhaut HST/JWST, Sirius HST, Sun SDO...), survey cutouts (DSS/Pan-STARRS)
   for the rest, artist impressions clearly labeled. For a HOSTED site use a
   sidecar `img/` folder + lazy-load with the procedural portraits as the
   instant fallback (decided pattern; keep the single file working standalone).
3. True-chromaticity color toggle.

## 13. Provenance

Engine: original fan project "Cartographia Imperialis" (40k galaxy map) by
the site owner; rebuilt into this astronomy atlas July 2026. The original
40k files live untouched next to this one in the owner's project folder.
Footer credits: Gaia DR3 / Hipparcos / RECONS. The support (Ko-fi) and
contact links in the topbar belong to the owner — keep them.
