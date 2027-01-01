# Airframe and thermal protection: what can be reused

Product tree codes 100 and 200. Source ids (AT..) point to `sources/reuse-airframe-and-thermal.tsv`. 57 of the 60 documents were opened, most of them read in part; three are known by their abstract only. The NASA report server did not answer, so the NASA texts were read on their archive.org copies.

Status of each figure: **[M]** measured, **[C]** calculated, **[A]** announced by the maker or owner, **[S]** assumed here. Conversions to SI are ours.

## 1. Short answer

- **Nothing flies twice without work.** The best flown materials exist, but every one needs inspection, and most need waterproofing. The gain to look for is man-hours first, mass second.
- **Keep:** tough-surface ceramic tiles, flexible blankets, aluminium-lithium tanks, carbon brakes, ribbon drag chute, ceramic composite control surfaces.
- **Improve:** panel size and fastening, waterproofing, gap seals, electric actuation, tyre life.
- **Create:** the outer shape with its aerodynamic data, the joint between a cold tank and a hot skin, and an inspection system that reads the whole surface in hours.

## 2. Airframe (100)

| Function | Existing design, maker | State | Key figures | Size | Source | Verdict |
|---|---|---|---|---|---|---|
| Integral tank, metal | Shuttle external tank in aluminium-lithium 2195, NASA and its tank contractor | flown, single use | target of 3 400 kg removed from 29 700 kg [A], or 11 % [C] | not read | AT32 | adapt |
| Integral tank wall with its protection | Aluminium 2219 isogrid, foam and blanket, NASA Langley | studied | 19.4 kg/m2 windward, 14.5 kg/m2 leeward, of which bare wall 11.6 [C] | 9.1 m diameter | AT04 | adapt |
| Composite hydrogen tank | Boeing and NASA | ground tested | 33 % lighter than aluminium-lithium [C]; 5 136 microstrain reached at 400 kPa [M] | 2.4 and 5.5 m diameter | AT06 | adapt |
| Non-circular tank | NASA Langley trade study | studied | 2.24 to 4.15 kg per m3 of volume, against 2.18 for a cylinder [C] | cylinder radius 3.8 m | AT33 | create only if the shape demands it |
| Stainless steel tank | LandSpace, 301 steel, laser welded | maker's abstract | 90 to 95 % of sheet strength kept in the welds [A]; no mass given | not given | AT27 | no verdict yet |
| Wing and tail | Shuttle Orbiter, Rockwell | flown | 45 degree sweep, aspect ratio 2.27; structure limit 177 °C | wing 250 m2, 23.8 m span; fin 38.4 m2 | AT10, AT34 | adapt |
| Hot control surfaces | X-37 flaperon and body flap, Boeing | ground tested | C/SiC flap: 1 149 °C and 100 % of limit load; C/C flaperon: 200 % at room temperature without failure [M] | 610 x 508 x 102 mm; 483 x 940 mm | AT21, AT22 | adapt |
| Actuation, hydraulic | Shuttle body flap drive, Sundstrand | flown | drive unit 27 kg, four times the 100-mission life shown [M] | not read | AT47 | do not reuse: needs hydraulics |
| Actuation, electric | F/A-18 aileron unit, MPC Products | flown, 25 h | 58.7 kN, 3.7 kW, 30 A at 270 V, 11.8 kg against 7.7 kg for the hydraulic one [M] | stroke 105 mm | AT48 | adapt |
| Payload bay doors | Shuttle, Rockwell | flown | six rotary actuators of 904 N·m per door, 100 missions [A]; -73 to +121 °C working | 18.3 m long, 4.6 m bay, four segments per door | AT28 | adapt |
| Main tyre | BFGoodrich 44.5x16.0-21 | flown | 2 172 kPa, 89 kg, about 59 t peak load, 6 landings at most in design [A] | 1.13 x 0.41 m | AT23 | adapt |
| Brakes | Shuttle carbon brake, five rotors | flown | 111 MJ certified, 136 MJ shown; inspected every 8 flights [M] | not read | AT02, AT25 | adapt (scale) |
| Drag chute | Shuttle ribbon chute | flown 86 times | 446 kN limit load, 118 m/s maximum [A] | 12.2 m diameter | AT26 | adapt (scale) |

Aluminium was not the lightest choice for the Shuttle. Titanium with its protection came out about 15 % lighter, for a structure cost about 300 % higher [C] (AT34). A hotter structure needs less insulation, so the metal and the protection must be sized together.

For stainless steel, the only comparison found is from 1984: plain aluminium with foam, kept below 204 °C, was the lightest [C] (AT59, abstract).

## 3. Thermal protection and control (200)

| Function | Existing design, maker | State | Key figures | Size | Source | Verdict |
|---|---|---|---|---|---|---|
| Nose, leading edges | Reinforced carbon-carbon, Vought | flown | 1 538 °C; 1 440 to 1 600 kg/m3; oxidation limits life | 57 parts per Orbiter | AT05, AT35, AT44, AT45 | do not reuse: brittle, costly |
| Leading edges | Advanced TUFROC tile, NASA Ames | flown on X-37B | 1 593 °C for 23 exposures of 5 min; about 300 kg/m3; ten times cheaper than carbon-carbon [A] | not read | AT16 | use as is, licence to check |
| Leading edges, cooled | Metal heat-pipe edge, McDonnell Douglas | ground tested | radiant tests to 1 078 kW/m2; module about 10 kg [M] | sub-scale module | AT49, AT50 | adapt if sharp edges are needed |
| Windward skin | AETB-8 tile with TUFI surface, NASA Ames | flown, 766 tiles | 1 371 °C; 128 kg/m3; about ten times less damage than the glass coating [A] | 203 mm square | AT01, AT42 | use as is, then adapt |
| Windward skin | C/SiC shingles, ArianeGroup (IXV) | flown once, 2015 | designed for 650 kW/m2 and 1 650 °C; 200 to 600 K cooler than predicted in flight [M]; similar shingle 18 kg/m2 [A] | 30 panels, nose 1.3 m wide | AT17, AT03 | adapt |
| Windward skin | Inconel 617 honeycomb panel, NASA and Goodrich (X-33) | ground tested | 982 to 1 093 °C; 10.7 kg/m2 for the panel tested at 1 038 °C [M] | about 305 to 460 mm a side; 0.8 x 1.4 m array tested | AT18, AT20 | adapt |
| Windward skin | ARMOR panel, NASA Langley | panels built, tests planned in 2002 | creep checked for 100 missions, 816 to 899 °C at the design point [C] | 76 mm insulation cavity | AT19 | adapt |
| Leeward skin | AFRSI blanket | flown | 649 °C; 2 300 blankets per Orbiter; one replaces up to 25 tiles [A] | varies | AT01, AT35 | use as is |
| Leeward skin, cooler | FRSI felt | flown | about 316 °C; 173 m2 per Orbiter; naturally water resistant [A] | 4 to 8 mm thick | AT35 | use as is |
| Moving seals | Elevon seal panels, Rockwell | flown | gap target ±1.5 mm, hard to hold in production [M]; newer seal rigs work up to 1 649 °C | not read | AT46, AT24 | adapt |
| Radiators | Shuttle door radiators, Vought | flown | 30 kW with eight panels; outlet held to ±1 °C [A] | 23 and 13 mm thick | AT29 | adapt |
| Transpiration cooling | Porous C/C-SiC with nitrogen, DLR | flown on a sounding rocket | 87 K lower, 58 % efficiency [M] | small sample | AT51, AT52 | not first choice: needs coolant on board |

<img src="../images/shuttle-nose-tiles.jpg" width="600" alt="Nose of the orbiter Atlantis seen from the front in orbit, with a grey nose cap and rows of black tiles">

*Carbon nose cap and black tiles of Atlantis, seen from the space station, July 2011. Photo: [NASA](https://images.nasa.gov/details/iss028e015671), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

### Mass per unit area

Formulas from AT01 [C], converted: mass in kg/m2, insulation thickness *t* in cm.

| System | Formula | At 2.5 cm | At 5 cm | At 10 cm | Limit |
|---|---|---|---|---|---|
| AFRSI blanket | 1.29 + 0.97 t | 3.7 | 6.2 | 11.0 | 649 °C |
| TABI blanket | 1.74 + 0.97 t | 4.2 | 6.6 | 11.5 | 1 204 °C |
| LI-900 tile | 2.41 + 1.57 t | 6.3 | 10.3 | 18.1 | 1 260 °C |
| AETB-8 tile, TUFI | 2.96 + 1.36 t | 6.4 | 9.8 | 16.6 | 1 371 °C |
| Inconel panel, 2nd version | 5.37 + 0.60 t | 6.9 | 8.4 | 11.4 | about 1 000 °C |
| Titanium honeycomb panel | 3.55 + 0.62 t | 5.1 | 6.6 | 9.7 | 649 °C |

Equal thickness is not equal protection: size each system for its own heat load before comparing. The authors find blankets lightest over most of their range, tiles and metal panels close to each other, and metal better at high heat loads. Limits depend on the source: AT16 gives 816 °C for AFRSI and 371 °C for felt, above the values used here.

## 4. Shapes that flew or were tested

| Vehicle | Size | Lift to drag | Stability and trim | Source |
|---|---|---|---|---|
| Shuttle Orbiter | wing 250 m2 | subsonic value 5 to 10 % better than predicted [M] | entry at 40 degrees; yaw jets needed down to Mach 3.5; centre of pressure error up to 0.7 % of length | AT10 |
| X-37B | 8.9 x 4.5 x 2.9 m, 4 990 kg [A]; the earlier X-37 had a 2.1 x 1.2 m bay | not published | entry near 42 degrees for the X-37 design [C]; body flap and V-tail trim | AT14, AT15, AT54 |
| HL-20 | 9.0 x 7.2 m, 8 845 kg dry [C] | 3.6 at Mach 0.3, 4.2 with airfoil fins [M, tunnel]; 1.0 to 1.4 quoted for hypersonic speed | no trim above 23.5 degrees at Mach 10 | AT11, AT12, AT55, AT56 |
| X-33 | 19.3 m reference length | 1.25 at Mach 6, 1.2 at Mach 10 [M, tunnel] | unstable in pitch below 10 degrees, stable above 24; unstable in yaw | AT13 |
| X-34 | 16.4 m long, 8.45 m span, 33.2 m2 | curves only | trims over the whole design trajectory; lands at 95 to 106 m/s [C] | AT53 |
| Dream Chaser | not confirmed | not found | the maker's figures could not be opened | none |

The X-37B has the closest mission and flies uncrewed, but its aerodynamic data are not public. HL-20 and X-34 have the best open data. Base drag dominates the subsonic drag of these blunt-ended bodies (AT07): filling or closing the base is a real gain to study.

<img src="../images/x37b-runway.jpg" width="600" alt="The uncrewed X-37B spaceplane standing on a runway at night">

*X-37B on the runway after its sixth mission, November 2022. Photo: [Staff Sgt. Adam Shanks, U.S. Space Force](https://commons.wikimedia.org/wiki/File:X-37B_concludes_sixth_mission_(221111-F-XX000-0002).jpg), public domain, resized.*

## 5. Re-entry heating, first estimate

- Stagnation point: q = K · √(ρ/R) · V³, in W/m2, with ρ in kg/m3, nose radius R in m and V in m/s. The nitrogen coefficient printed in AT09 (0.1112) gives K = 1.75·10⁻⁴ [C], and AT08 gives 1.83·10⁻⁴ before its wall correction.
- Swept edge, AT08: 1.29·10⁻⁴ · √(ρ/R) · V³ · (1 − 0.18 sin²Λ) · cos Λ, before the wall correction. The copy is poorly legible: check it on a clean one before use.
- Skin temperature in balance with radiation: T = (q / εσ)^¼.

Worked example [C], flight point assumed [S]: 70 km, 6 900 m/s, ε = 0.85.

| Radius | Heat flux | Skin temperature |
|---|---|---|
| 1.0 m | 520 kW/m2 | 1 540 °C |
| 0.5 m | 740 kW/m2 | 1 700 °C |
| 0.1 m | 1 650 kW/m2 | 2 140 °C |

These are close to published levels: 650 kW/m2 specified for IXV (AT17), 795 kW/m2 at most on the Shuttle edge (AT03). They are cold-wall, fully catalytic values, so they are high. **A radius of at least 0.5 m keeps the nose near the limit of today's reusable materials. A 0.1 m edge does not hold without sweep or cooling.**

## 6. What to adapt, why, and the gain

| Item | Change | Why | Gain supported |
|---|---|---|---|
| Metal tank | 2195 orthogrid sized for hundreds of cycles, not one | the Shuttle tank flew once | 11 % on the tank [A], before the fatigue penalty |
| Composite tank | thin plies, no closed honeycomb against hydrogen, bonded joints tested cold | see section 8 | 33 % against aluminium-lithium [C] |
| Tiles | 203 mm instead of 152 mm, tough surface everywhere, stiffer pad | labour per tile, pad fatigue | 1.8 times more area per tile [C]; pad life about ten times longer for 136 kg on an Orbiter [C] (AT43) |
| Metal or C/SiC panels | use on the flatter windward areas | no waterproofing, removal by fasteners; also the European choice (AT60) | 72 h of waterproofing per flight avoided, as reported for the Shuttle (AT36) |
| Actuators | electric units with two motors | removes the hydraulic circuit | simpler servicing; the unit alone is 53 % heavier [C] |
| Tyres | lower load per tyre, smoother touchdown zone | nearly one main tyre in three had hidden damage, so each was used once | several landings per tyre, to be proved |
| Bay doors | shorter doors, electric drives, latches that pull | the Orbiter latches had to reach 51 mm because of thermal bending | less stroke, fewer latches |

## 7. What these parts need from the others

- **Propellants (500):** tank pressure, purge gas in every cavity between tank and skin, no frost on the ground. Frost sized the insulation in AT04.
- **Power (700):** 270 V supply; about 30 A per actuator of the size above, with peaks near 70 A.
- **Avionics (800):** control in yaw at high incidence, temperature and strain sensors under the skin.
- **Attitude control (600):** yaw jets until the rudder works, near Mach 3.5 on the Orbiter.
- **Payload (900):** doors open on orbit to let the radiators work; a second way to close them.
- **Ground (1000):** cooling after landing, since heat still reaches the structure; a prepared runway. The Shuttle used 4 572 x 91 m (AT02).

**Inspection and repair.** The Shuttle had about 50 tiles replaced per mission (AT35). Turnaround fell from 187 to 60 working days between its second and seventh flights [M] (AT57). The HL-20 study foresaw 1 486 maintenance man-hours per flight [C] (AT12). Repair limits used for the Shuttle were near 25 to 75 mm wide and 6 mm deep on tiles, 13 mm on carbon-carbon (AT41, preliminary).

## 8. What is forgotten and has caused failures

1. **Impact on the leading edge.** Foam hit the left wing of Columbia at more than 210 m/s. Keep fragile edges out of the path of debris (AT40).
2. **Hydrogen inside a sandwich wall.** The X-33 tank held its loads, then failed 24 minutes after draining. The inner skin (1.7 mm) had microcracks, hydrogen entered the core, and the cracks closed on warming (AT30).
3. **Bond strength assumed, not measured.** An X-33 tank lobe came apart in the autoclave: the bond had about half of its expected strength (AT31).
4. **Tiles are only as good as their pad.** About 24 000 tiles were removed and strengthened before the first Shuttle flight (AT57). On STS-27 more than 600 were damaged (AT39).
5. **A filler sticking out of a gap** brings early turbulent flow and more heating (AT38). Measure steps and gaps after every flight.
6. **Water.** The waterproofing burns out at 566 °C and must be injected again after each flight (AT35).
7. **Corrosion where nobody looks:** the wing spar behind the carbon edges and the rudder, mostly mixed metals and damaged paint (AT37).
8. **Trim at high incidence.** HL-20 and X-33 show that centre of gravity and flap size decide the shape, not the reverse.
9. **Drag chute attached high:** opened fully at once, it lifts the nose. The Shuttle chute opened in two steps (AT26).

## 9. First parts to model in CATIA

| Part | Dimensions given by the sources |
|---|---|
| Tile on its pad | 152.4 or 203 mm square; pad 4.06 mm; adhesive 0.20 mm; gaps 0.7 to 5.1 mm (AT01, AT35) |
| Metal panel | 305 mm square in AT01, about 460 mm a side on the X-33; skins 0.15 mm; core cells 4.7 mm in 0.04 mm foil; rear pan 0.08 mm (AT01, AT20) |
| Tank barrel section | 5.5 or 9.1 m diameter; stiffener sizes are in AT04 |
| Hot flap | 610 x 508 x 102 mm with a metal shaft (AT21) |
| Main wheel and tyre | tyre 1.13 x 0.41 m, rim 0.53 m; nose tyre 0.80 x 0.24 m, rim 0.41 m (AT23) |
| Door segment and drive | 4.6 m segment, six hinge drives per door, latches about 0.91 m apart (AT28) |
| Reference shapes | X-34 and HL-20 envelopes, to check our method against their tunnel data (AT11, AT53) |

No 3D model was searched for or reused here. The parts above would be drawn from published dimensions.

## 10. Still missing

- The mass and landing speed of our own vehicle: without them, no wing, tyre or brake can be sized. For scale, 20 t at 95 m/s is 90 MJ [C, S], below what one Shuttle carbon brake was certified for.
- Mass relations for wings, tail, gear and doors: the database found gives only tank structures.
- Measured mass of stainless steel tanks.
- Dream Chaser dimensions, tile data and landing gear from a source that can be opened.
- X-33 reference area and the maximum lift to drag table of AT07, both illegible in the copies read.
- Fatigue data of 2195 and of composite tanks over hundreds of hydrogen cycles: one composite test stopped at 26 of 200 (AT58).
- Supply of AETB tiles: NASA reports that its old raw materials are running out (AT16).
- Heat exchangers other than radiators, access panels and door seals: nothing useful read.
- Time and cost per square metre of a full automatic inspection.
