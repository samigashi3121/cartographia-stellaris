#!/usr/bin/env python3
# Generate the STARS dataset for Cartographia Stellaris.
# Positions: RA/Dec (J2000) + distance -> galactic l,b -> galactic cartesian XYZ (ly)
#   X toward galactic center, Y toward l=90 (rotation), Z toward north galactic pole.
# Map space (0-1000, Sun at [500,500] in NEIGHBORHOOD view):
#   mapX = 500 + s*X ; mapY = 500 - s*Y ; stem height h = s*Z (world units)
#   inner zone (d <= 15 ly): s = 20 units/ly (TRUE LINEAR SCALE)
#   outer shell (d > 15 ly): radial log compression r = 300 + 170*ln(d/15)/ln(2615/15),
#   direction (l,b) preserved; per-star factor f = r/(20*d) applied to X,Y,Z alike.
import json, math
from pathlib import Path

def hms(h, m, s): return (h + m/60 + s/3600) * 15.0
def dms(sign, d, m, s): return sign * (d + m/60 + s/3600)

# name, id, ra_deg, dec_deg, dist_ly, spectral, vmag, constellation, cls, tier, planets, multi, cat, tags, zone_note
S = []
def add(id_, name, ra, dec, dist, sp, vmag, con, cls, tier, planets, multi, cat, tags):
    S.append(dict(id=id_, name=name, ra=ra, dec=dec, dist=dist, sp=sp, vmag=vmag,
                  con=con, cls=cls, tier=tier, planets=planets, multi=multi, cat=cat, tags=tags))

# ---- Sun ----
add("sol", "Sun (Sol)", 0, 0, 0.0, "G2V", -26.74, "—", "G-type main sequence", 1, 8, 1, "Sol",
    ["You are here", "8 planets"])

# ---- Nearest systems (one marker per system; distances: Wikipedia/RECONS Gaia-era values) ----
add("alphacen", "Alpha Centauri", hms(14,39,36.5), dms(-1,60,50,2), 4.344, "G2V + K1V + M5.5Ve", 0.01, "Centaurus",
    "Triple system", 1, 2, 3, "GJ 559 / HIP 71683", ["Closest system", "Proxima b", "Rigil Kentaurus"])
add("barnard", "Barnard's Star", hms(17,57,48.5), dms(1,4,41,36), 5.963, "M4.0Ve", 9.53, "Ophiuchus",
    "Red dwarf", 1, 4, 1, "GJ 699 / HIP 87937", ["Fastest proper motion", "4 sub-Earth planets"])
add("luhman16", "Luhman 16", hms(10,49,18.9), dms(-1,53,19,10), 6.503, "L7.5 + T0.5", 10.7, "Vela",
    "Brown dwarf binary", 2, 0, 2, "WISE J1049-5319", ["Closest brown dwarfs"])
add("wise0855", "WISE 0855-0714", hms(8,55,10.8), dms(-1,7,14,43), 7.430, "Y4", 25.0, "Hydra",
    "Sub-brown dwarf", 2, 0, 1, "WISE J0855-0714", ["Coldest known object", "Below freezing"])
add("wolf359", "Wolf 359", hms(10,56,29.2), dms(1,7,0,53), 7.856, "M6.0V", 13.44, "Leo",
    "Red dwarf", 1, 0, 1, "GJ 406 / CN Leonis", ["Flare star", "Unconfirmed planet candidate"])
add("lalande", "Lalande 21185", hms(11,3,20.2), dms(1,35,58,12), 8.304, "M2.0V", 7.47, "Ursa Major",
    "Red dwarf", 2, 2, 1, "GJ 411 / HIP 54035", ["2 planets"])
add("sirius", "Sirius", hms(6,45,8.9), dms(-1,16,42,58), 8.709, "A1V + DA2", -1.46, "Canis Major",
    "A-type + white dwarf", 1, 0, 2, "GJ 244 / HIP 32349", ["Brightest night-sky star", "The Pup"])
add("gliese65", "Gliese 65 (UV Ceti)", hms(1,39,1.3), dms(-1,17,57,1), 8.724, "M5.5Ve + M6.0Ve", 12.54, "Cetus",
    "Red dwarf binary", 2, 0, 2, "GJ 65 / L 726-8", ["Archetype flare star"])
add("ross154", "Ross 154", hms(18,49,49.4), dms(-1,23,50,10), 9.706, "M3.5Ve", 10.43, "Sagittarius",
    "Red dwarf", 2, 0, 1, "GJ 729 / V1216 Sgr", ["Flare star"])
add("ross248", "Ross 248", hms(23,41,54.7), dms(1,44,10,30), 10.306, "M5.5Ve", 12.29, "Andromeda",
    "Red dwarf", 2, 0, 1, "GJ 905 / HH And", ["Voyager 2 flyby in ~40,000 yr"])
add("epseri", "Epsilon Eridani", hms(3,32,55.8), dms(-1,9,27,30), 10.475, "K2V", 3.73, "Eridanus",
    "K-type dwarf", 1, 1, 1, "GJ 144 / HIP 16537", ["Ran", "Young debris disk", "AEgir b"])
add("lacaille9352", "Lacaille 9352", hms(23,5,52.0), dms(-1,35,51,11), 10.724, "M0.5V", 7.34, "Piscis Austrinus",
    "Red dwarf", 2, 4, 1, "GJ 887 / HIP 114046", ["4 confirmed planets"])
add("ross128", "Ross 128", hms(11,47,44.4), dms(1,0,48,16), 11.007, "M4.0Vn", 11.13, "Virgo",
    "Red dwarf", 2, 1, 1, "GJ 447 / FI Vir", ["Quiet dwarf", "Temperate planet b"])
add("ezaqr", "EZ Aquarii", hms(22,38,33.4), dms(-1,15,17,57), 11.109, "M5.0Ve x3", 13.33, "Aquarius",
    "Red dwarf triple", 2, 0, 3, "GJ 866", ["Compact triple"])
add("cygni61", "61 Cygni", hms(21,6,53.9), dms(1,38,44,58), 11.404, "K5.0V + K7.0V", 5.21, "Cygnus",
    "K-type binary", 1, 0, 2, "GJ 820 / HIP 104214", ["First measured parallax (1838)"])
add("procyon", "Procyon", hms(7,39,18.1), dms(1,5,13,30), 11.463, "F5IV-V + DQZ", 0.38, "Canis Minor",
    "F-type + white dwarf", 1, 0, 2, "GJ 280 / HIP 37279", ["8th brightest star"])
add("struve2398", "Struve 2398", hms(18,42,46.7), dms(1,59,37,49), 11.491, "M3.0V + M3.5V", 8.90, "Draco",
    "Red dwarf binary", 2, 2, 2, "GJ 725 / HD 173739-40", ["Planets around both stars"])
add("groombridge34", "Groombridge 34", hms(0,18,22.9), dms(1,44,1,23), 11.619, "M1.5V + M3.5V", 8.08, "Andromeda",
    "Red dwarf binary", 2, 2, 2, "GJ 15 / GX+GQ And", ["Planet-hosting binary"])
add("dxcnc", "DX Cancri", hms(8,29,49.5), dms(1,26,46,37), 11.680, "M6.5Ve", 14.78, "Cancer",
    "Red dwarf", 2, 0, 1, "GJ 1111 / G 51-15", ["Very low mass"])
add("epsindi", "Epsilon Indi", hms(22,3,21.7), dms(-1,56,47,10), 11.867, "K5Ve + T1 + T6", 4.69, "Indus",
    "K dwarf + brown dwarfs", 1, 1, 3, "GJ 845 / HIP 108870", ["JWST-imaged giant planet"])
add("tauceti", "Tau Ceti", hms(1,44,4.1), dms(-1,15,56,15), 11.912, "G8.5V", 3.49, "Cetus",
    "G-type dwarf", 1, 4, 1, "GJ 71 / HIP 8102", ["Most sunlike neighbor", "4 candidate planets"])
add("gj1061", "GJ 1061", hms(3,35,59.7), dms(-1,44,30,45), 11.984, "M5.5V", 13.09, "Horologium",
    "Red dwarf", 2, 3, 1, "LHS 1565", ["3 planets", "HZ candidate d"])
add("yzceti", "YZ Ceti", hms(1,12,30.6), dms(-1,16,59,56), 12.122, "M4.5V", 12.02, "Cetus",
    "Red dwarf", 2, 3, 1, "GJ 54.1 / LHS 138", ["3 compact planets"])
add("luyten", "Luyten's Star", hms(7,27,24.5), dms(1,5,13,33), 12.349, "M3.5Vn", 9.86, "Canis Minor",
    "Red dwarf", 2, 2, 1, "GJ 273 / BD+05 1668", ["2 confirmed planets", "2 additional candidates"])
add("teegarden", "Teegarden's Star", hms(2,53,0.9), dms(1,16,52,53), 12.497, "M6.5V", 15.14, "Aries",
    "Red dwarf", 1, 3, 1, "SO J025300.5+165258", ["Discovered 2003", "2 HZ planets"])
add("kapteyn", "Kapteyn's Star", hms(5,11,40.6), dms(-1,45,1,6), 12.831, "M1.5VI", 8.84, "Pictor",
    "Red subdwarf", 2, 0, 1, "GJ 191 / HIP 24186", ["Halo star", "Retrograde orbit"])
add("lacaille8760", "Lacaille 8760", hms(21,17,15.3), dms(-1,38,52,3), 12.947, "M0.0V", 6.67, "Microscopium",
    "Red dwarf", 2, 0, 1, "GJ 825 / AX Mic", ["Brightest M dwarf in sky"])
add("kruger60", "Kruger 60", hms(22,27,59.5), dms(1,57,41,45), 13.072, "M3.0V + M4.0V", 9.79, "Cepheus",
    "Red dwarf binary", 2, 0, 2, "GJ 860 / DO Cep", ["Close binary, 44.6-yr orbit"])
add("ross614", "Ross 614", hms(6,29,23.4), dms(-1,2,48,50), 13.363, "M4.5V + M5.5V", 11.15, "Monoceros",
    "Red dwarf binary", 2, 0, 2, "GJ 234 / V577 Mon", ["Low-mass binary"])
add("wolf1061", "Wolf 1061", hms(16,30,18.1), dms(-1,12,39,45), 14.050, "M3.0V", 10.07, "Ophiuchus",
    "Red dwarf", 2, 3, 1, "GJ 628 / HIP 80824", ["HZ candidate c"])
add("vanmaanen", "Van Maanen's Star", hms(0,49,9.9), dms(1,5,23,19), 14.072, "DZ7", 12.38, "Pisces",
    "White dwarf", 1, 0, 1, "GJ 35 / HIP 3829", ["Nearest lone white dwarf", "Polluted atmosphere"])

# ---- Famous beacons (compressed shell) ----
add("altair", "Altair", hms(19,50,47.0), dms(1,8,52,6), 16.73, "A7V", 0.76, "Aquila",
    "A-type main sequence", 1, 0, 1, "GJ 768 / HIP 97649", ["Rapid rotator", "Summer Triangle"])
add("vega", "Vega", hms(18,36,56.3), dms(1,38,47,1), 25.04, "A0V", 0.03, "Lyra",
    "A-type main sequence", 1, 0, 1, "GJ 721 / HIP 91262", ["Former pole star", "Debris disk", "Photometric standard"])
add("fomalhaut", "Fomalhaut", hms(22,57,39.0), dms(-1,29,37,20), 25.13, "A3V + K4V + M4V", 1.16, "Piscis Austrinus",
    "Wide triple system", 1, 0, 3, "GJ 881 / HIP 113368", ["Great debris ring", "Fomalhaut b dust cloud"])
add("pollux", "Pollux", hms(7,45,18.9), dms(1,28,1,34), 33.78, "K0III", 1.14, "Gemini",
    "Orange giant", 1, 1, 1, "HIP 37826", ["Closest giant star", "Planet Thestias"])
add("arcturus", "Arcturus", hms(14,15,39.7), dms(1,19,10,56), 36.66, "K1.5III", -0.05, "Bootes",
    "Orange giant", 1, 0, 1, "HIP 69673", ["Brightest northern star", "High velocity"])
add("trappist1", "TRAPPIST-1", hms(23,6,29.4), dms(-1,5,2,29), 40.66, "M8V", 18.80, "Aquarius",
    "Ultracool dwarf", 1, 7, 1, "2MASS J23062928-0502285", ["7 Earth-size planets", "3 in HZ"])
add("capella", "Capella", hms(5,16,41.4), dms(1,45,59,53), 42.92, "G3III + G8III", 0.08, "Auriga",
    "Giant binary", 1, 0, 4, "HIP 24608", ["Two giants + two red dwarfs"])
add("peg51", "51 Pegasi", hms(22,57,28.0), dms(1,20,46,8), 50.6, "G2IV", 5.49, "Pegasus",
    "G-type subgiant", 1, 1, 1, "HIP 113357", ["First exoplanet around a sunlike star", "Nobel 2019"])
add("castor", "Castor", hms(7,34,36.0), dms(1,31,53,18), 50.9, "A1V + A2Vm +...", 1.58, "Gemini",
    "Sextuple system", 1, 0, 6, "HIP 36850", ["Six stars"])
add("aldebaran", "Aldebaran", hms(4,35,55.2), dms(1,16,30,33), 65.23, "K5III", 0.86, "Taurus",
    "Orange giant", 1, 1, 1, "HIP 21421", ["Eye of the Bull", "Pioneer 10 target"])
add("regulus", "Regulus", hms(10,8,22.3), dms(1,11,58,2), 79.3, "B8IVn", 1.40, "Leo",
    "B-type subgiant", 1, 0, 4, "HIP 49669", ["Spins near breakup", "Heart of the Lion"])
add("algol", "Algol", hms(3,8,10.1), dms(1,40,57,20), 90.0, "B8V + K0IV + A7m", 2.12, "Perseus",
    "Eclipsing triple", 1, 0, 3, "HIP 14576", ["The Demon Star", "Prototype eclipsing binary"])
add("achernar", "Achernar", hms(1,37,42.8), dms(-1,57,14,12), 139.0, "B6Vep", 0.46, "Eridanus",
    "Be-type star", 1, 0, 2, "HIP 7588", ["Flattest known star"])
add("spica", "Spica", hms(13,25,11.6), dms(-1,11,9,41), 250.0, "B1V + B4V", 0.97, "Virgo",
    "B-type binary", 1, 0, 2, "HIP 65474", ["Ellipsoidal variable"])
add("canopus", "Canopus", hms(6,23,57.1), dms(-1,52,41,44), 310.0, "A9II", -0.74, "Carina",
    "Bright giant", 1, 0, 1, "HIP 30438", ["2nd brightest night-sky star", "Spacecraft navigation beacon"])
add("polaris", "Polaris", hms(2,31,49.1), dms(1,89,15,51), 433.0, "F7Ib + F6V + F3V", 1.98, "Ursa Minor",
    "Cepheid supergiant", 1, 0, 3, "HIP 11767", ["North Star", "Closest Cepheid"])
add("betelgeuse", "Betelgeuse", hms(5,55,10.3), dms(1,7,24,25), 548.0, "M1-2Ia-ab + companion", 0.50, "Orion",
    "Red supergiant binary", 1, 0, 2, "HIP 27989", ["Supernova candidate", "Companion Siwarha", "Great Dimming 2019-20"])
add("antares", "Antares", hms(16,29,24.5), dms(-1,26,25,55), 554.0, "M1.5Iab + B2.5V", 0.96, "Scorpius",
    "Red supergiant", 1, 0, 2, "HIP 80763", ["Rival of Mars", "Heart of the Scorpion"])
add("rigel", "Rigel", hms(5,14,32.3), dms(-1,8,12,6), 863.0, "B8Ia", 0.13, "Orion",
    "Blue supergiant", 1, 0, 4, "HIP 24436", ["Orion's foot", "~120,000 x solar luminosity"])
add("deneb", "Deneb", hms(20,41,25.9), dms(1,45,16,49), 2615.0, "A2Ia", 1.25, "Cygnus",
    "White supergiant", 1, 0, 1, "HIP 102098", ["Most distant 1st-magnitude star", "Distance uncertain"])


# ---- Expansion set (50): completes the near census past 13 ly, adds landmark
# ---- exoplanet systems and iconic bright stars. Values: Gaia/Hipparcos-era.
add("scr1845", "SCR 1845-6357", hms(18,45,5.3), dms(-1,63,57,48), 13.06, "M8.5V + T6", 17.39, "Pavo",
    "Red dwarf + T dwarf", 2, 0, 2, "SCR J1845-6357", ["Ultracool binary", "2004 discovery"])
add("denis1048", "DENIS J1048-3956", hms(10,48,14.7), dms(-1,39,56,6), 13.19, "M8.5V", 17.39, "Antlia",
    "Ultracool red dwarf", 2, 0, 1, "DENIS J1048.0-3956", ["Near the hydrogen-burning limit"])
add("gliese1", "Gliese 1", hms(0,5,24.4), dms(-1,37,21,27), 14.17, "M1.5V", 8.55, "Sculptor",
    "Red dwarf", 2, 0, 1, "GJ 1 / CD-37 15492", ["High proper motion", "Quiet dwarf"])
add("tzari", "TZ Arietis", hms(2,0,13.2), dms(1,13,3,8), 14.58, "M4.5V", 12.27, "Aries",
    "Red dwarf", 2, 1, 1, "GJ 83.1 / TZ Ari", ["Flare star", "Giant-planet signal"])
add("wolf424", "Wolf 424", hms(12,33,17.2), dms(1,9,1,15), 14.60, "M5.5V + M7V", 13.18, "Virgo",
    "Red dwarf binary", 2, 0, 2, "GJ 473 / FL Vir", ["Among the lowest-mass binaries"])
add("gj687", "Gliese 687", hms(17,36,25.9), dms(1,68,20,21), 14.84, "M3.0V", 9.15, "Draco",
    "Red dwarf", 2, 2, 1, "GJ 687 / LHS 450", ["Two planets", "Circumpolar from Earth's north"])
add("gj674", "Gliese 674", hms(17,28,39.9), dms(-1,46,53,43), 14.85, "M3.0V", 9.38, "Ara",
    "Red dwarf", 2, 1, 1, "GJ 674 / HIP 85523", ["HARPS planet 2007"])
add("gj440", "Gliese 440", hms(11,45,42.9), dms(-1,64,50,29), 15.12, "DQ6", 11.50, "Musca",
    "White dwarf", 2, 0, 1, "GJ 440 / LP 145-141", ["4th-nearest white dwarf", "Carbon atmosphere"])
add("gj876", "Gliese 876", hms(22,53,16.7), dms(-1,14,15,49), 15.25, "M3.5V", 10.15, "Aquarius",
    "Red dwarf", 1, 4, 1, "GJ 876 / IL Aqr", ["First M-dwarf planet system", "Laplace resonance"])
add("gj1002", "Gliese 1002", hms(0,6,43.8), dms(-1,7,32,22), 15.81, "M5.5V", 13.84, "Cetus",
    "Red dwarf", 2, 2, 1, "GJ 1002", ["Two Earth-mass HZ planets", "Very quiet dwarf"])
add("gj832", "Gliese 832", hms(21,33,34.0), dms(-1,49,0,32), 16.20, "M2V", 8.66, "Grus",
    "Red dwarf", 2, 1, 1, "GJ 832 / HD 204961", ["Cold Jupiter analog", "Refuted inner planet"])
add("eri40", "40 Eridani (Keid)", hms(4,15,16.3), dms(-1,7,39,10), 16.34, "K0.5V + DA4 + M4.5V", 4.43, "Eridanus",
    "K dwarf triple system", 1, 0, 3, "40 Eri / Keid / HIP 19849", ["First white dwarf discovered", "Fictional Vulcan"])
add("evlac", "EV Lacertae", hms(22,46,49.7), dms(1,44,20,2), 16.48, "M3.5Ve", 10.09, "Lacerta",
    "Red dwarf", 2, 0, 1, "GJ 873 / EV Lac", ["Record megaflare 2008"])
add("oph70", "70 Ophiuchi", hms(18,5,27.3), dms(1,2,30,0), 16.58, "K0V + K4V", 4.03, "Ophiuchus",
    "K-type binary", 2, 0, 2, "70 Oph / HIP 88601", ["Herschel's binary", "First (false) exoplanet claim"])
add("gj445", "Gliese 445", hms(11,47,41.4), dms(1,78,41,28), 17.14, "M4.0Ve", 10.80, "Camelopardalis",
    "Red dwarf", 2, 0, 1, "GJ 445 / AC+79 3888", ["Voyager 1's next stellar pass"])
add("stein2051", "Stein 2051", hms(4,31,11.5), dms(1,58,58,37), 18.00, "M4.0Ve + DC5", 10.98, "Camelopardalis",
    "Red dwarf + white dwarf", 2, 0, 2, "Stein 2051 / GJ 169.1", ["2017 gravitational-deflection mass"])
add("sigmadra", "Sigma Draconis", hms(19,32,21.6), dms(1,69,39,40), 18.77, "K0V", 4.67, "Draco",
    "K-type dwarf", 2, 0, 1, "Alsafi / HIP 96100", ["Naked-eye sunlike neighbor"])
add("etacas", "Eta Cassiopeiae", hms(0,49,6.3), dms(1,57,48,55), 19.33, "G0V + K7V", 3.44, "Cassiopeia",
    "Sunlike binary", 2, 0, 2, "Achird / HIP 3821", ["Nearby northern sunlike binary"])
add("eri82", "82 G. Eridani", hms(3,19,55.7), dms(-1,43,4,11), 19.70, "G8V", 4.25, "Eridanus",
    "G-type dwarf", 2, 4, 1, "HD 20794 / e Eri", ["Four planets", "Ancient thin-disk star"])
add("deltapav", "Delta Pavonis", hms(20,8,43.6), dms(-1,66,10,55), 19.89, "G8IV", 3.56, "Pavo",
    "G-type subgiant", 2, 0, 1, "HIP 99240", ["Top-ranked SETI target"])
add("gj581", "Gliese 581", hms(15,19,26.8), dms(-1,7,43,20), 20.55, "M3V", 10.56, "Libra",
    "Red dwarf", 1, 3, 1, "GJ 581 / HO Lib", ["Habitable-zone saga", "Planets d and g refuted"])
add("gj667", "Gliese 667", hms(17,18,57.2), dms(-1,34,59,23), 23.62, "K3V + K5V + M1.5V", 5.89, "Scorpius",
    "Triple system", 2, 2, 3, "GJ 667 / HIP 84709", ["HZ super-Earth 667Cc"])
add("denebola", "Denebola", hms(11,49,3.6), dms(1,14,34,19), 35.90, "A3Va", 2.11, "Leo",
    "A-type main sequence", 2, 0, 1, "Beta Leo / HIP 57632", ["Lion's tail", "Debris disk"])
add("cnc55", "55 Cancri", hms(8,52,35.8), dms(1,28,19,51), 41.06, "G8V + M4.5V", 5.95, "Cancer",
    "G-type dwarf", 1, 5, 2, "Copernicus / HIP 43587", ["Five planets", "Lava world 55 Cnc e"])
add("upsand", "Upsilon Andromedae", hms(1,36,47.8), dms(1,41,24,20), 44.00, "F8V", 4.10, "Andromeda",
    "F-type dwarf", 2, 3, 2, "Titawin / HIP 7513", ["First multi-planet system (1999)"])
add("gj1214", "Gliese 1214", hms(17,15,18.9), dms(1,4,57,50), 47.80, "M4.5V", 14.70, "Ophiuchus",
    "Red dwarf", 2, 1, 1, "GJ 1214", ["Archetypal mini-Neptune", "Water-world candidate"])
add("lhs1140", "LHS 1140", hms(0,44,59.3), dms(-1,15,16,18), 48.80, "M4.5V", 14.18, "Cetus",
    "Red dwarf", 2, 2, 1, "LHS 1140", ["Possible ocean super-Earth"])
add("tauboo", "Tau Bootis", hms(13,47,15.7), dms(1,17,27,25), 51.00, "F7V + M2V", 4.50, "Bootes",
    "F-type dwarf", 2, 1, 2, "Tau Boo / HIP 67275", ["Hot-Jupiter atmosphere pioneer"])
add("betapic", "Beta Pictoris", hms(5,47,17.1), dms(-1,51,3,59), 63.40, "A6V", 3.86, "Pictor",
    "A-type with debris disk", 1, 3, 1, "Beta Pic / HIP 27321", ["First imaged debris disk", "Three imaged planets"])
add("hd189733", "HD 189733", hms(20,0,43.7), dms(1,22,42,39), 64.50, "K1.5V + M4V", 7.65, "Vulpecula",
    "K-type dwarf", 2, 1, 2, "HD 189733 / V452 Vul", ["Deep-blue hot Jupiter", "Silicate-cloud models"])
add("mizar", "Mizar", hms(13,23,55.5), dms(1,54,55,31), 82.90, "A2Vp x2 + A1m x2", 2.04, "Ursa Major",
    "Sextuple system", 1, 0, 6, "Zeta UMa / HIP 65378", ["First telescopic double", "First spectroscopic binary", "Alcor eye test"])
add("gacrux", "Gacrux", hms(12,31,10.0), dms(-1,57,6,48), 88.60, "M3.5III", 1.64, "Crux",
    "Red giant", 1, 0, 1, "Gamma Cru / HIP 61084", ["Nearest M-type red giant", "Southern Cross"])
add("toi700", "TOI-700", hms(6,28,23.0), dms(-1,65,34,43), 101.60, "M2V", 13.10, "Dorado",
    "Red dwarf", 2, 4, 1, "TOI-700 / TIC 150428135", ["TESS's first HZ Earth-size planet"])
add("dubhe", "Dubhe", hms(11,3,43.7), dms(1,61,45,3), 123.00, "K0III + F0V", 1.79, "Ursa Major",
    "Orange giant binary", 2, 0, 2, "Alpha UMa / HIP 54061", ["Big Dipper pointer star"])
add("k218", "K2-18", hms(11,30,14.5), dms(1,7,35,18), 124.30, "M2.8V", 13.50, "Leo",
    "Red dwarf", 1, 2, 1, "K2-18 / EPIC 201912552", ["Hycean candidate", "Disputed biosignature claims"])
add("hr8799", "HR 8799", hms(23,7,28.7), dms(1,21,8,3), 133.30, "A5V (Lambda Boo)", 5.96, "Pegasus",
    "A-type main sequence", 1, 4, 1, "HR 8799 / HIP 114189", ["First imaged planetary system"])
add("hd209458", "HD 209458", hms(22,3,10.8), dms(1,18,53,4), 159.00, "G0V", 7.65, "Pegasus",
    "G-type dwarf", 1, 1, 1, "HD 209458 / V376 Peg", ["First transiting exoplanet", "Osiris"])
add("alphard", "Alphard", hms(9,27,35.2), dms(-1,8,39,31), 177.00, "K3II-III", 2.00, "Hydra",
    "Orange giant", 2, 0, 1, "Alpha Hya / HIP 46390", ["The Solitary One"])
add("hd140283", "HD 140283", hms(15,43,3.1), dms(-1,10,56,1), 190.00, "sdF3 (Pop II)", 7.21, "Libra",
    "Population II subgiant", 1, 0, 1, "Methuselah star", ["One of the oldest known stars"])
add("bellatrix", "Bellatrix", hms(5,25,7.9), dms(1,6,20,59), 250.00, "B2III", 1.64, "Orion",
    "B-type giant", 1, 0, 1, "Gamma Ori / HIP 25336", ["Amazon Star", "Orion's shoulder"])
add("mira", "Mira", hms(2,19,20.8), dms(-1,2,58,39), 300.00, "M7IIIe + DA", 3.50, "Cetus",
    "Pulsating red giant", 1, 0, 2, "Omicron Cet / HIP 10826", ["First periodic variable", "13-light-year tail"])
add("thuban", "Thuban", hms(14,4,23.3), dms(1,64,22,33), 303.00, "A0III", 3.67, "Draco",
    "White giant binary", 1, 0, 2, "Alpha Dra / HIP 68756", ["Pole star of the pyramid builders"])
add("acrux", "Acrux", hms(12,26,35.9), dms(-1,63,5,57), 321.00, "B0.5IV + B1V", 0.76, "Crux",
    "B-type multiple", 1, 0, 4, "Alpha Cru / HIP 60718", ["Southernmost first-magnitude star", "On five national flags"])
add("albireo", "Albireo", hms(19,30,43.3), dms(1,27,57,35), 430.00, "K3II + B8V", 3.08, "Cygnus",
    "Contrasting double star", 1, 0, 2, "Beta Cyg / HIP 95947", ["Gold and sapphire pair"])
add("alcyone", "Alcyone", hms(3,47,29.1), dms(1,24,6,18), 444.00, "B7IIIe", 2.87, "Taurus",
    "Blue giant", 1, 0, 2, "Eta Tau / HIP 17702", ["Brightest of the Pleiades"])
add("kepler186", "Kepler-186", hms(19,54,36.7), dms(1,43,57,18), 579.00, "M1V", 15.29, "Cygnus",
    "Red dwarf", 1, 5, 1, "Kepler-186 / KIC 8120608", ["First Earth-size HZ planet (186f)"])
add("mintaka", "Mintaka", hms(5,32,0.4), dms(-1,0,17,57), 1200.00, "O9.5II + B0IV", 2.23, "Orion",
    "O-type eclipsing multiple", 2, 0, 3, "Delta Ori / HIP 25930", ["Orion's Belt (west)", "Birthplace of ISM astronomy"])
add("alnitak", "Alnitak", hms(5,40,45.5), dms(-1,1,56,34), 1260.00, "O9.5Iab + B1IV", 1.77, "Orion",
    "O-type supergiant", 1, 0, 3, "Zeta Ori / HIP 26727", ["Orion's Belt (east)", "Beside the Flame Nebula"])
add("alnilam", "Alnilam", hms(5,36,12.8), dms(-1,1,12,7), 1975.00, "B0Ia", 1.69, "Orion",
    "Blue supergiant", 1, 0, 1, "Epsilon Ori / HIP 26311", ["Orion's Belt (center)", "~500,000 x solar luminosity"])
add("tabby", "Tabby's Star", hms(20,6,15.5), dms(1,44,27,25), 1447.00, "F3V", 11.71, "Cygnus",
    "F-type dwarf", 1, 0, 2, "KIC 8462852 / Boyajian", ["Mystery dimming events", "Megastructure debate"])

# ---- equatorial (J2000) -> galactic ----
M = [(-0.0548755604, -0.8734370902, -0.4838350155),
     ( 0.4941094279, -0.4448296300,  0.7469822445),
     (-0.8676661490, -0.1980763734,  0.4559837762)]

INNER_LY, INNER_R = 15.0, 300.0
SHELL_R, DMAX = 170.0, 2615.0
SCALE = INNER_R / INNER_LY  # 20 units per ly

def to_map(star):
    d = star["dist"]
    if d == 0:
        return [500.0, 500.0], 0.0, [0.0, 0.0, 0.0], "near"
    ra, dec = math.radians(star["ra"]), math.radians(star["dec"])
    v = (math.cos(dec)*math.cos(ra), math.cos(dec)*math.sin(ra), math.sin(dec))
    xg = sum(M[0][i]*v[i] for i in range(3))
    yg = sum(M[1][i]*v[i] for i in range(3))
    zg = sum(M[2][i]*v[i] for i in range(3))
    X, Y, Z = d*xg, d*yg, d*zg   # ly, toward GC / l=90 / NGP
    if d <= INNER_LY:
        # true linear planar scale; stems at half scale (charted, labeled in legend)
        zone = "near"
        mx, my = 500 + SCALE*X, 500 - SCALE*Y
        h = SCALE * 0.5 * Z
    else:
        # compressed shell: radius from TOTAL distance so every shell star sits
        # outside the 15-ly scale-break ring; azimuth = galactic longitude;
        # stem is a galactic-latitude direction cue only.
        zone = "shell"
        r = INNER_R + SHELL_R * math.log(d/INNER_LY) / math.log(DMAX/INNER_LY)
        az = math.atan2(Y, X)
        mx, my = 500 + r*math.cos(az), 500 - r*math.sin(az)
        b = math.asin(Z/d)
        h = 70.0 * math.sin(b)
    return [round(mx,1), round(my,1)], round(h,1), [round(X,2), round(Y,2), round(Z,2)], zone

out = []
for s in S:
    pos, h, xyz, zone = to_map(s)
    out.append(dict(id=s["id"], name=s["name"], pos=pos, h=h, xyz=xyz, zone=zone,
                    dist=s["dist"], sp=s["sp"], vmag=s["vmag"], con=s["con"], cls=s["cls"],
                    tier=s["tier"], planets=s["planets"], multi=s["multi"], cat=s["cat"], tags=s["tags"]))

# sanity checks
print("count:", len(out))
for o in out:
    r = math.hypot(o["pos"][0]-500, o["pos"][1]-500)
    assert r <= 472, (o["id"], r)
    print(f"{o['id']:14s} d={o['dist']:7.2f} ly  r={r:6.1f}u  h={o['h']:6.1f}  zone={o['zone']}  pos={o['pos']}")

# nearest-neighbor sanity (3D, ly)
import itertools
def d3(a,b): return math.dist(a["xyz"], b["xyz"])
for probe in ("alphacen","sirius","ross248"):
    p = next(o for o in out if o["id"]==probe)
    nn = sorted((o for o in out if o is not p and o["dist"]>0), key=lambda o: d3(p,o))[:3]
    print(probe, "nearest:", [(n["id"], round(d3(p,n),2)) for n in nn])

js = "const STARS = " + json.dumps(out, indent=1).replace('"([a-z]+)":', r'\1:') + ";"
output_path = Path(__file__).with_name("stars_generated.js")
output_path.write_text(js, encoding="utf-8")
print("wrote", output_path, len(js), "bytes")
