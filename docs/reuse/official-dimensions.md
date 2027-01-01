# Official dimensions: what published documents give for our vehicle

Flight manuals, press books, government reports and patents hold real figures for vehicles close to ours. This page keeps the ones that help option R1b: a subsonic carrier aircraft, a small winged rocket stage and an orbiter ([comparison of the options](../vehicle/architecture-comparison.md)).

All 277 lines are in [`sources/official-dimensions.tsv`](../../sources/official-dimensions.tsv), numbered OD001 to OD277: value, original unit, SI value, page, link, second source. Everything was read on 1 January 2027.

**How to read the tables**

- **M** measured, **A** announced by the maker or the agency, **C** calculated by the designer and never flown, **E** estimated, **=** our own arithmetic.
- **2**: a second organisation gives the same figure. **1**: single source, or only repeated by the same organisation. **≠**: two sources disagree.
- Of the 277 lines, 26 have a second organisation behind them, 17 have sources that disagree, 229 are single source, and 5 record figures that are not public. 78 of the single ones are repeated by the same organisation, mostly NASA: that checks copying errors, not facts. Even two organisations may quote the same maker.

## 1. What changes for our vehicle

1. **Our release is faster than the project it refers to.** We release at Mach 0.82 and 9.5 km and call it close to the Soviet MAKS project. That figure comes from [an encyclopaedia page](https://www.fplib.org/partners/mwade/lvs/maksm.htm). [The designers' own table](https://www.buran-energia.com/documentation/documentation-akc-flight-performance.php) (p. 334) says 195 to 217 m/s at 7.8 to 8.6 km, so about Mach 0.64 to 0.71. Our speed is 247 m/s (=).
2. **The price is small.** We ran `calc/compare.py` again with only the release point changed: the payload at 575 t falls from 5.3 t to between 4.9 and 5.2 t (=, section 3). The choice of R1b holds, but 5 t no longer has a margin.
3. **The only published figure for our own rule, nothing thrown away, is MAKS-M:** 5.5 t to 200 km for a 630 t take-off, C. At 500 km about 2.5 t would be left (=). Our extra rocket stage has to do better than that.
4. **Satellites may not accept our turn.** We pull up at 2 g, and a satellite lying in the bay feels it sideways. Large satellites are designed for 1.8 g sideways on Ariane 6, 1.35 g on Vega C and 2.0 g on Falcon 9.
5. **Landing is the best documented part.** Buran landed alone, 3 m from the centre line, and rolled 1 620 m. Enterprise rolled 1 524 m. Both are well inside our 3 000 m.
6. **The parts that were used once are known:** Shuttle main tyres, and its first brakes. They are the first ones to design for many flights.

## 2. Carrier aircraft

| Figure | An-225 | Boeing 747 of the Shuttle | Ours, calculated | Ids |
|---|---|---|---|---|
| Take-off mass | 640 t A, 1 | 322 t with an orbiter A, 1 | 544 t | OD001, OD016 |
| Empty mass | 285 t A, ≠ (216 t elsewhere) | 144 t A, 1 | 229 t | OD002, OD015 |
| Load on the back | 200 t A, ≠ (225 and 250 to 275 t elsewhere) | 103 t M, 1 | 236 t | OD003, OD020 |
| Span | 88.4 m A, 2 | 59.6 m A, 1 | 78 m | OD005, OD012 |
| Limit with a load | not found | Mach 0.6 and 129 m/s A, 1 | Mach 0.82 | OD021, OD022 |
| Runway | 3 500 m A, 1 | not read | 2 700 m | OD011 |

- The 747 needed only 1.3 t of added parts and 0.8 t of fixed ballast to carry an orbiter (OD017, OD018, A, 1).
- The load cost the 747 four fifths of its range: 1 850 km against 10 200 km (OD023, A, 1).
- The three values for the back of the An-225 come from three authors, and none explains the difference. We found no flight with any of them.

## 3. Release in flight

| Case | Altitude | Speed | Path angle | State | Ids |
|---|---|---|---|---|---|
| Enterprise from the 747, first flight, 1977 | 6.74 km | not in this source | nose down, after a dive from 8.2 km | M, 1 | OD033, OD034 |
| Same, without tail cone | 5.2 km | not in this source | same | M, 1 | OD035 |
| MAKS-OS, expendable tank | 8.2 km | 217 m/s | 37.9° up | C, ≠ | OD040, OD042, OD044 |
| MAKS-M, fully reusable | 8.6 km | 195 m/s | 31.7° up | C, ≠ | OD041, OD043, OD045 |
| Encyclopaedia page on MAKS-M | 9.5 km | 250 m/s | not given | secondary | OD041, OD043 |
| Boeing patent of 1989 | 9.1 km | Mach 0.85 | not given | E, 1 | OD053 |
| **Our calculation** | **9.5 km** | **Mach 0.82** | **level** | | |

**What the slower release costs** (=, `calc/compare.py` on a private copy, only the release point changed, 5 t to 500 km):

| Release | Take-off mass for 5 t | Payload at 575 t |
|---|---|---|
| ours, Mach 0.82 at 9.5 km, level | 544 t | 5.3 t |
| best engines of the MAKS study, start of the pull-up, Mach 0.73 at 9.5 km, level | 556 t | 5.2 t |
| MAKS-M, 195 m/s at 8.6 km, 31.7° up | 564 t | 5.1 t |
| MAKS-OS, 217 m/s at 8.2 km, 37.9° up | 579 t | 4.9 t |
| limits of the 747 tests, Mach 0.6 at 6.7 km, level | 603 t | 4.7 t |

Sources also disagree on what the carrier saves the rockets, compared with a launch from the ground: 560 to 650 m/s for the designers, 270 m/s for the encyclopaedia (OD050, ≠). We use neither: our program flies the climb.

These runs keep our mass relations for the carrier. They do not add what the pull-up itself asks from the carrier: 1.8 to 1.9 g with everything on board, then a push-over to -0.5 or -0.8 g so that the two vehicles part (OD046, OD047, C, 1). Under negative load the propellant leaves the bottom of the tanks. MAKS-OS answered by lighting its rocket engines 6 s before the separation, on the back of the carrier; MAKS-M did not (OD277, C, 1). We have not chosen.

MAKS also planned to dump 196 t of oxygen after a cancelled launch (OD049, C, 1). We need the same function: our carrier would otherwise land with 236 t outside.

## 4. Airport and landing

| Figure | Shuttle | Buran | Ours | Ids |
|---|---|---|---|---|
| Runway built for it | 4 570 × 91 m M, 1 | 4 500 × 84 m M, 2 | 3 000 to 4 000 m, ordinary | OD057, OD058, OD060, OD061 |
| Touchdown speed | 95 to 101 m/s A, 1 | 87 m/s at 82 t A, 2; 73 m/s on its flight M, 2 | 90 m/s | OD065, OD074, OD075 |
| Ground roll | 1 524 m, Enterprise M, 1 | 1 620 m M, 1 | about 1 600 m | OD067, OD076 |
| Distance from the centre line | not read | 3 m M, 1 | | OD077 |
| Flatness under a 3 m rule | not read | 3 mm; ordinary airport 10 mm, M, 2 | 10 mm | OD062 |
| Cross wind limit | 7.7 m/s by day A, 1 | not read | to choose | OD071 |
| Glide slope, first part | 20° A, 1 | 20° C, 1 | to choose | OD072, OD276 |

- **Our lift at touchdown is credible.** Buran at 82 t and 87 m/s needs a lift coefficient of 0.70 (=). We assumed 0.7, with nearly the same wing loading: 341 kg/m² against 328.
- **An orbiter does not need its giant runway.** In 1977 the goal was a roll of 2 740 m at most, so that it could use any large airport (OD068). The long and wide runways are margin for errors, wind and brakes.
- **A drag chute is cheap margin:** up to 610 m less roll (OD070, A, 1). Its design case is worth copying: 112 t stopped in 2 440 m, at 39 °C with a tail wind (OD069).
- **The approach is not that of an airliner:** 20° of slope against 3°. Other traffic must be kept away.

## 5. Orbiter and rocket stage

| Vehicle | Length × span | Empty | Payload | State | Ids |
|---|---|---|---|---|---|
| Shuttle orbiter | 37.2 × 23.8 m | 68.6 to 71.8 t without engines M | 29.5 t | flew, 1 | OD084, OD085, OD088, OD089, OD222 |
| Buran | 36.4 × 23.9 m | 62 t of structure A | 30 t | flew once, 2, structure 1 | OD092, OD096, OD225, OD274 |
| MAKS orbital plane, tank outside | 19.3 × 12.5 m | 18.4 t | 8.3 t | C, 1 | OD100, OD101, OD103, OD109 |
| MAKS-M, tanks inside | 38.0 × 24.0 m | about 31 t | 5.5 t | C, 1 | OD105 to OD107, OD110 |
| One 250 t hydrogen orbiter from an aircraft | not read | 37.6 t | 1.3 t | C, 1 | OD112, OD113 |
| Spiral, orbiter | 8 m of fuselage, span not read | 10.3 t ready to fly | not read | C, ≠ on the mass | OD115, OD275 |
| Haolong, China | about 10 × 8 m | not available publicly | not available publicly | A, ≠ on the width | OD125 to OD127 |
| **Our orbiter** | **20 m, 44 m² of wing** | **10.4 t** | **5 t** | = | |
| **Our rocket stage** | **26 m, 142 m² of wing** | **23 t** | 49 t, the loaded orbiter | = | |

- **Our orbiter is light.** It has the length of the MAKS plane, keeps its tanks inside, and still weighs 8 t less. This is the first mass to check.
- **One orbiter alone after the aircraft: the Soviet study is less negative than ours.** With hydrogen engines it found 1.3 t of payload, close to our result that option R1 does not close. But MAKS-M, also alone, was given 5.5 t, thanks to RD-701 engines that burn kerosene first and hydrogen next (OD110, OD114). These engines never flew. Our program has no such engine: **this case should be calculated.**
- **Balance is tight.** Buran allowed its centre of gravity to move by 0.62 m in 36 m (OD098, C, 1). Satellites that are released one after the other must respect such a range.
- **Spiral needed steps.** A jet-powered test aircraft of 6.8 t and a half-scale model of 1.5 t came first (OD118, OD119, M, 1). It is a good order for us.

## 6. Structure, tanks and heat shield

| Part | Figure | State | What it gives us | Ids |
|---|---|---|---|---|
| Shuttle middle fuselage | 18.3 × 5.2 × 4.0 m, 6.1 t | A, 1 | 335 kg per metre of bay | OD130, OD131 |
| Shuttle bay doors | 149 m², 1.48 t | A, 1 | 10 kg/m², composite | OD132, OD133 |
| Shuttle hydrogen tank, last model | 29.5 × 8.4 m, 13.2 t | A, 1 | 12.6 % of the hydrogen it holds | OD151 to OD153 |
| Shuttle oxygen tank, last model | 16.6 m, 5.4 t | A, 1 | 0.9 % of the oxygen it holds | OD157, OD158 |
| Shuttle intertank | 5.5 t | A, 1 | as heavy as the oxygen tank | OD160 |
| Saturn S-II common bulkhead | 12 cm of honeycomb at most | A, 1 | one way to remove an intertank | OD170 |
| Saturn S-IVB stage | 11.7 t for 105 t of propellant | A, 1 | 10 % empty, without wings | OD165 to OD167 |
| MAKS tank, aluminium-lithium | 8.3 kg/m² | C, 1 | first value for a light tank | OD171 |
| Shuttle heat shield, all | 1 102 m², 7.24 t | A, 1 | 6.6 kg/m² on average | OD174, OD175 |
| Black tiles / white tiles / felt / carbon | 8.0 / 3.4 / 1.6 / 36 kg/m² | A, 1 | mass of each zone | OD176 to OD179 |
| MAKS tiles | 250 to 300 mm a side, Buran 150 mm | C, 1 | fewer parts to inspect | OD188 |

- **Do not scale the hydrogen tank directly.** Ours holds 4.5 t, the Shuttle's 103 t. A small tank weighs more per kilogram of hydrogen, and ours must last 200 flights. The dome of the last Shuttle tank was 1.7 mm thick and flew once (OD156).
- **The heat shield is a large part of an orbiter:** nearly 10 % of the Shuttle without its load (=).
- **Aluminium stays below 450 K** under the tiles on the Shuttle, and 433 K on Buran at landing (OD180, OD187, A).

## 7. Landing gear, brakes and on-board systems

| Part | Figure | State | What it gives us | Ids |
|---|---|---|---|---|
| Shuttle main tyre | 1.17 × 0.43 m, 2 170 kPa, 116 m/s, one landing | A, 1 | fast enough for us; the life is the problem | OD196 to OD200 |
| Shuttle nose tyre | 0.81 × 0.22 m, 2 070 kPa | A, 1 | | OD193, OD194 |
| Carbon brakes | 20 landings | A, 1 | first target to beat | OD201 |
| Orbital engine | 26.7 kN, 118 kg | A, 1 | far too large for 15 t | OD206, OD207 |
| Main thruster | 3.9 kN, 38 of them | A, 1 | same | OD208 |
| Auxiliary power unit | 103 kW and 151 kg of hydrazine; Buran 105 kW | A, 1 | electric actuators would remove a toxic product | OD212 to OD214 |
| Fuel cell | 10 kW, 92 kg | A, ≠ on the power | 109 W/kg = | OD216, OD217 |

The Shuttle used hydrazine compounds for its thrusters and its power units. They are toxic, a poor fit for an airport. This is a reason to **create** these systems with other propellants instead of adapting them.

## 8. Payload bay and satellites

| Vehicle | Useful volume, length × diameter | Payload | State | Ids |
|---|---|---|---|---|
| Shuttle | 18.3 × 4.6 m | 29.5 t | A, 1 | OD221, OD222 |
| MAKS-OS | 6.8 × 2.8 m | 8.3 t | C, 1 | OD227 |
| **MAKS-M** | **7.0 × 4.6 m** | **5.5 t** | C, 1 | OD228 |
| Falcon 9 fairing, outside | 13.2 × 5.2 m | | A, 1 | OD230 |
| Space Rider | 1.2 m³ | 0.6 t | A, 1 | OD238, OD239 |

- **MAKS-M is the best first model for our bay:** nearly the same payload, 116 m³, so 47 kg per cubic metre (=).
- **Keep the usual rings:** 937, 1 194 and 1 666 mm (OD246, A, 1). Customers already have them.
- **Loads in flight** (A, 1): 6.0 g along the axis at most on Falcon 9 and Ariane 6; sideways 2.0 g on Falcon 9, 1.8 g on Ariane 6, 1.35 g on Vega C, for large satellites (OD240 to OD244). Small satellites under 1 000 kg accept 7.5 g on Falcon 9. Either our turn stays under about 1.3 g, or the satellites stand so that the turn pushes along their strong axis, or we serve small ones first.

## 9. Safety and noise

| Figure | Value | State | Ids |
|---|---|---|---|
| Explosive yield of leftover methane and oxygen, Starship at landing | 9 % in the main tanks, 11.9 % in the small ones | C, 1 | OD268, OD269 |
| Sonic boom, Super Heavy landing | 1 010 Pa at most | C, ≠ (120 to 720 Pa in 2022) | OD270 |
| Sonic boom, Starship landing | 190 Pa at most | C, ≠ (57 to 105 Pa in 2022) | OD271 |
| Boom under which damage to buildings is unlikely | 96 Pa | E, 1 | OD272 |

- Our safety distance of 540 m counts methane like kerosene. The 9 % was computed for a nearly empty vehicle. It must not be used for a full one without the authority.
- 96 Pa is a useful limit for the return of our stage and orbiter over a coast. We have not calculated our boom.

## 10. What each country's documents are good for

| Origin | Best documents | Use for us |
|---|---|---|
| United States | Shuttle press book of 1981; NASA engineering record of Discovery, its tank and its 747; Saturn V and Apollo press books; Falcon guide; federal wildlife opinions on Starship | landing, heat shield, tanks, systems, satellite loads, noise |
| Soviet Union and Russia | book of papers by the designers of Buran and MAKS (1997, pages on buran-energia.com); Chertok, volume 4; Soyuz and Proton manuals | **release, orbiter size, bay: the closest to our vehicle** |
| Europe | Ariane 6 and Vega C manuals, Space Rider guide, two patents on aircraft-launched vehicles | satellite loads and fairings |
| China | paper on the new Long March family, interview on Haolong, [2026 paper on horizontal take-off](https://castjournals.cast.org.cn/joweb/ddyht/EN/PDF/10.7654/j.issn.2097-1974.20260101) from the launcher academy CALT | comparison only; the last one plans two stages first and one stage later, without dimensions |

The patents describe ideas more than dimensions. US 4802639 (Boeing, expired) gives release and separation conditions but no mass and no length. US 6926226 and US 9145215 are small suborbital or 250 kg vehicles.

**Verdict.** Use as is: satellite rings, load limits, landing design cases. Adapt: MAKS-M bay, Shuttle mass per area of each heat shield zone, drag chute. Create: the release system, long-life tyres, thrusters without toxic products, small hydrogen tank.

**To model first in CATIA:** the bay of 7.0 × 4.6 m with its two doors, then the main gear around a tyre of 1.17 × 0.43 m, then the orbiter envelope of 20 m with 44 m² of wing.

## 11. What we could not get

- **Not opened, access refused:** FAA pages on Starship, FCC files, Smithsonian 3D page of Discovery, CGWIC pages. The Starship figures come from the wildlife agencies, which quote the operator's request.
- **Not opened, file too large for our tool:** environmental statement for pad 39A, full book *The Space Shuttle Decision*, Soyuz manual of 2018.
- **Not opened, no answer:** the NASA technical report server. The speed at which Enterprise left the 747 was only seen in a search excerpt and is not in the tables.
- **ESA Concurrent Design Facility:** the public reports we found deal with science missions. None covers a winged or reusable launcher. None was opened.
- **Espacenet** was not used: the patents were read on Google Patents. No Chinese patent with dimensions was found.
- **Not available publicly, as far as we found:** masses, size and payload of Tengyun; any dimension of the Chinese reusable spacecraft; mass and payload of Haolong; empty masses of Starship and Falcon 9 from their maker.
- **Left aside on purpose:** one NASA file whose name carries an export control mark, and one Chinese review article that was retracted.
- **Copies:** the Starship guide of 2020, the Soyuz manual and the Long March 3A manual were read on other sites than their maker's.

**Still missing for the design:** loads in the attachment points at release, flow between the two vehicles, mass of a landing gear for 15 t, and any measured figure for the release of more than 73 US tons (66 t).
