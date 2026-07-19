# Cartographia Stellaris dossier accuracy audit

**Audit date:** 2026-07-18  
**Scope:** all 102 `STARS` records and all 102 matching `LORE` dossiers in
`cartographia-stellaris.html`

## Result

The complete atlas was checked for catalog consistency, distance and
multiplicity, planet status, discovery chronology, physical descriptions,
historical claims and comparative superlatives. Thirty-one dossiers contained
an outdated, inaccurate, internally contradictory or over-certain statement.
Those statements have been corrected in the live HTML. Structured catalog
changes were also applied to `tools/gen_stars.py` and regenerated into
`tools/stars_generated.js`.

This is a dated accuracy pass, not a claim that astronomy has stopped changing.
Planet confirmations and distance estimates should be rechecked when the atlas
is updated.

## Method

- Compared every dossier id against its structured star record.
- Checked object identities, positions, distances and multiplicity against
  SIMBAD/Gaia-era catalog information and the nearby-star census.
- Checked planet counts/status against the NASA Exoplanet Archive and recent
  discovery or reassessment papers, including results published in 2025–2026.
- Checked historical claims against observatory, NASA, AAS and primary-paper
  sources.
- Searched the entire prose set for high-risk language such as “first,”
  “nearest,” “brightest,” “most,” “only,” “record” and “confirmed,” then
  compared those claims across the atlas itself.

Core catalogs used throughout:

- [SIMBAD Astronomical Database](https://simbad.cds.unistra.fr/simbad/)
- [Gaia Data Release 3](https://www.cosmos.esa.int/web/gaia/dr3)
- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)
- [RECONS nearby-star census](https://www.recons.org/)

## Corrections applied

| Dossier | Problem found | Correction now in the site |
|---|---|---|
| Luhman 16 | Presented modeled condensates as though the cloud composition had been directly mapped. | Separates the direct brightness/weather mapping from silicate/iron cloud-model interpretation. [ESO](https://www.eso.org/public/news/eso1404/) |
| Wolf 359 | The structured record counted its radial-velocity candidate as a planet. | Planet count is now 0; the candidate remains clearly labeled unconfirmed. [NASA archive](https://exoplanetarchive.ipac.caltech.edu/overview/Wolf%20359) |
| Sirius | Called Sirius B the first white dwarf discovered. | It is now correctly described as the second known white dwarf, after 40 Eridani B. [AAS history](https://aas.org/posts/news/2024/01/month-astronomical-history-january-2024) |
| UV Ceti | Mixed two descriptions of the famous 1952 flare. | Uses the consistent report: roughly 75-fold brightening in about 20 seconds, without merging it with a separate six-magnitude event. |
| Ross 248 | Implied it would be the first star encountered by a human artifact. | Notes Voyager 1’s earlier, closer passage by Gliese 445; Ross 248 remains a much later Voyager 2 encounter. [NASA](https://science.nasa.gov/photojournal/heading-toward-gliese-445/) |
| GJ 887 / Lacaille 9352 | Listed the system as having three planets. | Updated to four confirmed planets after the 2026 analysis, with the newest worlds and habitable-zone relevance described. [2026 paper](https://arxiv.org/abs/2602.08929) |
| Struve 2398 | Treated the planetary signals as generic candidates and gave an overly short stellar-orbit period. | Updated to one confirmed planet around each stellar component and a roughly millennial wide-binary orbit. [A planet](https://arxiv.org/abs/2411.09506), [B planet](https://arxiv.org/abs/2601.22815) |
| Epsilon Indi | Used the wrong Webb/MIRI wavelengths and asserted an unsupported Indigenous proper-motion tradition. | Corrected the MIRI bands to 10.6 and 15.5 μm; removed the unsupported cultural claim; qualified the planet as one of the coldest directly imaged. [NASA/Webb](https://science.nasa.gov/asset/webb/epsilon-indi-ab-exoplanet-miri-image/) |
| GJ 273 / Luyten’s Star | Counted four worlds as confirmed. | Structured count is now 2; two additional signals are explicitly candidates. [System analysis](https://arxiv.org/abs/2006.09403) |
| Fomalhaut | Modeled it as a single star with one planet. | Now a wide triple with 0 confirmed planets; Fomalhaut b is described as a dispersing collision dust cloud. [Triple-system study](https://academic.oup.com/mnras/article/474/4/4412/4693858), [dust-cloud reassessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211925/) |
| Capella | Said both giants were already core-helium-burning. | Distinguishes the primary near the end of core-helium burning from the secondary crossing the Hertzsprung gap. [Evolutionary study](https://arxiv.org/abs/1505.07461) |
| Betelgeuse | Cataloged the star as single; gave an overly settled Great Dimming explanation. | Adds the newly reported companion Siwarha and presents surface cooling plus dust as the evidence-based combined explanation. [NASA companion report](https://www.nasa.gov/science-research/astrophysics/nasa-scientist-finds-predicted-companion-star-to-betelgeuse/), [Great Dimming study](https://www.nature.com/articles/s41586-021-03546-8) |
| TZ Arietis | Described its known giant planet too tentatively. | The long-period giant is identified as confirmed; shorter-period signals remain unconfirmed. [NASA archive](https://exoplanetarchive.ipac.caltech.edu/overview/TZ%20Ari) |
| 40 Eridani | Called 40 Eri B the second white dwarf discovered. | Restores the correct history: it was the first white dwarf discovered, though recognized as such only later. [AAS history](https://aas.org/posts/news/2024/01/month-astronomical-history-january-2024) |
| Eta Cassiopeiae | Called it the nearest Sun-like binary, which conflicts with closer systems. | Now described as a nearby northern Sun-like binary, without the false global superlative. |
| 82 G. Eridani / HD 20794 | Listed three planets. | Updated to four, including the 2025 confirmation/characterization of the habitable-zone-crossing candidate. [2025 paper](https://arxiv.org/abs/2501.17092) |
| 55 Cancri | Gave 55 Cancri e an eight-hour year and overstated the certainty of its atmospheric interpretation. | Corrected the orbit to about 17.7 hours; describes JWST results as evidence suggestive of an atmosphere. [NASA archive](https://exoplanetarchive.ipac.caltech.edu/overview/55%20cancri%20e) |
| Upsilon Andromedae | Called it the first multiplanet system of any kind. | Correctly identifies it as the first multiplanet system found around a main-sequence star. [Historical review](https://academic.oup.com/mnras/article/512/4/4869/6551352) |
| Tau Boötis | Said the entire star is tidally locked to the planet. | Replaced with the measured differential-rotation result: some stellar latitudes rotate near the planet’s orbital period. [Spectropolarimetric study](https://arxiv.org/abs/0802.1584) |
| Beta Pictoris | Listed only planets b and c. | Adds Beta Pictoris d, announced in 2026, and raises the structured count to 3. [ESO](https://www.hq.eso.org/public/news/eso2609/) |
| HD 189733 | Presented sideways “glass rain” as direct observation. | Makes clear that silicate haze/clouds and extreme weather are model-based interpretations of measured spectra, color and winds. [NASA](https://science.nasa.gov/universe/exoplanets/5400mph-winds-discovered-hurtling-around-planet-outside-solar-system/) |
| Gacrux | Called it the nearest giant or red giant without a spectral qualifier. | Corrected to the nearest **M-type** red giant; the closer Pollux and Arcturus are K giants. |
| Mira | Gave the variability chronology incorrectly and treated Mira B’s classification as absolute. | Restores Fabricius’s 1596/1609 observations and Holwarda’s 1638 period; calls Mira B a companion generally interpreted as a white dwarf. [AAS history](https://aas.org/posts/news/2023/08/month-astronomical-history-august-2023) |
| Thuban | Presented Great Pyramid alignment with Thuban as established fact. | Labels it a debated archaeoastronomical hypothesis. [Alignment paper](https://journals.sagepub.com/doi/abs/10.1177/002182860703800204) |
| Alnilam | Used a subjective “farthest familiar star” superlative and treated NGC 1990 as a secure physical nebula. | Removes the superlative and explains that NGC 1990’s existence as a distinct nebula is doubtful. [NGC/IC Project history](https://ngcicproject.observers.org/history.htm) |
| Tabby’s Star | Presented a century-long fading trend as settled. | States that the claimed long-term trend is disputed while retaining the well-observed short dimming events. [original claim](https://arxiv.org/abs/1601.03256), [reanalysis](https://arxiv.org/abs/1601.07314), [independent archival study](https://arxiv.org/abs/1609.09290) |
| Canopus | Called it the most luminous star within 700 light-years, contradicted by the atlas’s own Betelgeuse entry. | Removes the false luminosity superlative while retaining its navigational and brightness significance. |
| Rigel | Called it the most luminous atlas star after Deneb, contradicted by Alnilam’s listed luminosity. | Removes the unsupported ranking and keeps its measured scale and Orion context. |
| EV Lacertae | Called its 2008 event the strongest red-dwarf flare ever recorded. | Describes it as record-setting at the time, avoiding a stale all-time claim. [NASA](https://www.nasa.gov/image-article/pipsqueak-star-unleashes-monster-flare/) |
| Dubhe | Claimed it was the first Dipper star to grow old and generalized across every northern culture. | Replaces both claims with supportable facts: it is an evolved, non-moving-group pointer star with an F-type companion. |
| Pollux | “Brightest planet-host star” ignored the ambiguous Aldebaran case. | Qualifies the claim as the brightest naked-eye star with a **well-established** planet. |

## Deliberately retained uncertainties

These are not mistakes to “normalize” silently:

| Object | Retained treatment |
|---|---|
| Deneb | Uses about 2,615 ly while explicitly acknowledging the unusually broad published distance range. Its astrometry is difficult and catalog solutions disagree. |
| Betelgeuse | Uses about 548 ly with uncertainty language; its angular size, photocenter motion and parallax systematics prevent false precision. |
| Polaris | Keeps the debated 323–450 ly range rather than pretending all methods agree. |
| Alnilam | Keeps an approximate value and broad uncertainty because published estimates span roughly 1,300–2,000+ ly. |
| Albireo | Retains the apparent pairing while stating that Gaia-era evidence suggests the bright pair may be unbound. |
| Tau Ceti | Retains four reported planet signals but calls them candidates/contested in prose. The structured number is not presented as four indisputable confirmations. |
| GJ 667 C | Retains only the two strongest planets in the structured count; the larger proposed compact system is explicitly described as disputed. |
| Aldebaran | Retains the reported planet but calls its reality disputed, which is why Pollux’s brightness comparison now says “well-established planet.” |
| Kapteyn’s Star | Keeps 0 planets and explains that the celebrated b/c signals were reassessed as stellar activity. |

## Files changed

- `cartographia-stellaris.html` — corrected structured records and dossier text.
- `tools/gen_stars.py` — canonical structured-data corrections.
- `tools/stars_generated.js` — regenerated output matching the HTML.
- `HANDOFF.md` and `README.txt` — updated accuracy/deployment documentation.

## Verification completed

- 102 unique structured star ids.
- 102 unique dossier ids.
- No missing or extra dossier ids.
- Exact data parity between the HTML `STARS` block and regenerated
  `tools/stars_generated.js`.
- The single inline JavaScript program passes Node's syntax compiler.
- The file served at `127.0.0.1:8877` matches the corrected workspace HTML
  byte-for-byte.

## Maintenance rule

When changing a structured record, edit `tools/gen_stars.py`, regenerate
`tools/stars_generated.js`, and replace the HTML `STARS` block. When changing
only narrative wording, edit the matching `LORE` entry in the HTML. Re-run the
record-count, generator-parity and JavaScript syntax checks after either kind
of edit.
