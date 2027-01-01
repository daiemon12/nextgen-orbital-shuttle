# Calculations

Small Python programs, standard library only, no installation. They answer one question: **which way of leaving an airport runway puts satellites in orbit with the least vehicle?** The results are explained in [docs/vehicle/architecture-comparison.md](../docs/vehicle/architecture-comparison.md) and, for the vehicle wanted by the project (family D, the line of the SR-71), in [docs/vehicle/reference-concept.md](../docs/vehicle/reference-concept.md).

Everything these programs print is *calculated*. Nothing was simulated in detail or tested.

## Run them

Python 3.10 or later, from any folder:

| Command | What it gives | Time |
|---|---|---|
| `python calc/atmosphere.py` | standard atmosphere, checked against its table | 1 s |
| `python calc/engines.py` | thrust and specific impulse of turbojets, ramjets and rockets | 1 s |
| `python calc/trajectory.py` | the check on Saturn V and Falcon 9 | 14 s |
| `python calc/masses.py` | mass relations against stages that flew and against paper studies | 1 s |
| `python calc/airport.py` | airport limits and the heaviest aircraft | 1 s |
| `python calc/compare.py` | two more checks, sizes of every option, file for the cost study | 12 s |
| `python calc/compare.py edge` | the carrier option alone: every payload, heavier empty masses | 16 s |
| `python calc/compare.py payload` | payload that fits an airport, by fuel and by structure mass | 26 s |
| `python calc/compare.py vary` | one input changed at a time, and the order of the options | 36 s |
| `python calc/compare.py concept` | family D: payload by level of technology, mass still to gain, doubts, satellites brought back, equator, MAKS release | 3 to 10 min on 2 cores |
| `python calc/compare.py rate` | flights needed before hardware stops dominating the cost | 3 s |
| `python calc/nacelle.py` | one propulsion module from standstill to Mach 5.5, and the check of its parameter table | 2 s |
| `python calc/family.py` | ways to 35 786 km, heating on return, ground robots, four checks on published cases | 2 s |

Times on a 12-core machine unless noted; `compare.py` uses all cores but one, or the number given in the environment variable `CALC_WORKERS`. `costs.py` is the cost study: see [docs/economics.md](../docs/economics.md). It reads `costs_inputs.tsv`, which `compare.py` writes.

## Method

1. **Flight** (`trajectory.py`). One point with a mass, over a round Earth that turns. Gravity, drag, thrust that depends on altitude and Mach number, limits on acceleration and on dynamic pressure. Runge-Kutta of order 4. Rockets steer with a linear-tangent law, found by Newton's method, to an ellipse of 100 by 500 km. The manoeuvring engines then give 300 m/s: circular orbit, return, 55 m/s of margin.
2. **Winged release.** The vehicle falls from its carrier, pulls up at 2 g at most, then climbs at the constant angle that leaves the most mass in orbit.
3. **Jet climb.** Fixed path of dynamic pressure against Mach number, 71.8 kPa at most, with the lift/drag ratio published for NASA's Beta II. Turbojets to Mach 3, ramjets after. The thrust falls to 30 % for 15 s at the hand-over.
4. **Masses** (`masses.py`). Each part has its published statistical relation. Growth margin: 15 % on first stages, 10 % on orbiters.
5. **Loop.** The size is searched until the payload closes. When no size works, the program says "does not close".
6. **Family D** (`concept.py`). Same flight, masses and margins, but the take-off mass is given and the payload is the result. A negative payload is the mass that is missing. The aircraft has the span and area of the SR-71 in proportion. Above Mach 5 it may light a hydrogen scramjet in its own duct. Three levels are kept apart:
   - **N0**, published relations, as in the rest of the study;
   - **N1**, for each part the best figure that flew or passed a test before 2027. No source, no gain: heat shield, turbojets, landing gear and on-board systems stay at N0;
   - **N2**, what is still missing after N1, part by part. It is a distance, not a forecast.

The **structure factor** multiplies every structural part except the carrier aircraft: 1.00 is the published relation as it is, 0.85 is 15 % lighter. "Largest factor that fits" is the main yardstick: the higher, the safer the option.

## Checks, and how good they are

| Check | Result |
|---|---|
| Atmosphere against its table [D01] | 0.003 % at most |
| Saturn V, Apollo 11: mass in parking orbit | -3.0 % |
| Saturn V: speed at first cut-off, largest dynamic pressure | -3.2 %, -13 % |
| Falcon 9 payload, expended or landing at sea, two published sets of masses | +6 to +13 % |
| Air-launched rocket, NASA Point Design 2 (paper) | +7 % and -8 % against its two published payloads |
| Runway jet and ramjet vehicle, NASA Beta II (paper), its dry masses copied | take-off mass 0 %, orbiter -7 % with its reserves; +48 % with ours |
| Dry mass, stages that flew, no margin | Falcon 9 -4 % and +31 %, S-IC -29 %, S-II +8 %, XB-70 -31 % |
| Dry mass, paper studies, no margin | Beta II +24 % and +12 %, Baikal stage -38 %, Interim HOTOL +56 %, General Dynamics orbiter -32 % |
| Dry mass of an aircraft that flew: SR-71 | -20 % |
| Drag measured on the XB-70, used in N1, with our turbojet curve and the thrust of the XB-70 | thrust 1.18 times drag at worst: it reaches Mach 3, as it did |
| MAKS-M orbiter released at 275 t (paper): mass in orbit | -1 % |
| Same, dry mass; payload | 41 t for about 31; 2.6 t for 5.5 with its dry mass copied |

Criterion written in the code before the first run: 5 % on Saturn V, 15 % on Falcon 9. **The first three runs failed, the fourth passed** (see below). **No check on a real vehicle covers a winged stage.** The flight model is a little generous, and the mass relations miss real stages by up to 31 % and paper studies by up to 56 %: this is the main uncertainty.

What was corrected along the way, none of it a coefficient adjusted to match:

- Saturn V dropped its interstage ring and escape tower at the wrong moment in the first version.
- The search for the steering law stopped too early. Falcon 9 payloads came out 3 to 36 % low, and the check failed three times. The search was repaired; the same criterion then passed.
- The ramjet used a constant heat capacity. Its impulse was 5 to 20 % above the separate table of the combined-cycle note; it is now within -1 to +10 %.
- The release of R1 and R1b was attributed to MAKS by mistake. It is the cruise of an airliner (A). The release published by the designers of MAKS is slower; `compare.py concept` gives both.
- The ramjet law gave impossible values above Mach 6. It is now shut there. No earlier result used it above Mach 5.5.
- The wings of stages released in the air were first sized for landing only. They now carry the pull-up with full tanks. The carrier option with 5 t went from 493 to 544 t, and its best payload at 575 t from 6.0 to 5.3 t.

## Weak points

- The drag curve of Saturn V, the lift/drag ratio of Beta II and two turbojet curves were read by eye on published figures, about ±5 %.
- No heating calculation. Heat shields are a fixed mass per square metre.
- No stability, no trim, no separation dynamics, no engine failure.
- The carrier aircraft is the mean of two real ones, scaled in proportion to its load.
- **The mass of the hot aircraft decides the result of family D**, and the relations are light for the two that flew (-20 and -31 %). Both are varied in `compare.py concept`.
- **The ramjet relation [HASA] is far too light**: 0.6 t for the duct of one module, against 9.9 t when `nacelle.py` draws it (±50 %). Turbojets with their inlet agree: 7.7 t by relation, 6.9 t drawn. This weakens R3, D2 and D3 with ramjets, here and in the first comparison. `compare.py concept` also prints them with drawn engines, and the lightest nacelles for each separation Mach number.
- These lightest nacelles use the duct of `nacelle.py` redrawn from Mach 3.5 to 6, with capture heights down to 2.2 m where its table stops at 2.4. They keep its rule of thrust 1.3 times drag, without the nozzle losses it lists as open.
- N1 uses the weight saving of a cold airliner on an airframe that reaches Mach 4. The gain is also shown without it.
- Scramjet impulse comes from one calculated study [CC24]; no flight has published a value. The textbook cycle printed by `engines.py` is about 25 % higher at Mach 8.
- XB-70 drag: two points at Mach 0.93 and 1.06, and the best lift/drag at Mach 2.5 [XBF]. Between and beyond, linear theory (C). Drag of the load half buried in the back: +30 % of friction drag (A).
- Three European studies close to family D (STRATOFLY, WATES, a NATO lecture series) could not be opened and are not used.
- Thrust is only 19 % above drag at Mach 1 for the ramjet vehicle. A NASA study asked for 40 % (see the architecture note): our ramjet and turbojet vehicles are light on this point.

## Sources

Ids used in the code. Ids not listed here are in [sources/](../sources/): RE in `rocket-engines.tsv`, CC in `combined-cycle-airbreathing.tsv`, LV in `reuse-launch-vehicles.tsv`, V01 in `methods-data-materials.tsv`. "CC H5" is section 5 of [combined-cycle-airbreathing.md](../docs/propulsion/combined-cycle-airbreathing.md).

| Id | Source | Used for |
|---|---|---|
| D01 | [US Standard Atmosphere 1976](https://ntrs.nasa.gov/citations/19770009539) | atmosphere |
| AP1 | [Apollo by the Numbers, ground ignition weights](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_18-19_Ground_Ignition_Weights.htm) | Saturn V masses |
| AP2 | Same book, [propellant use](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_18-23b_Launch_Vehicle_Propellant_Use.htm) | propellant left in tanks |
| AP4 | Same book, [ascent data](https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_18-20_Ascent_Data.htm) | flown values |
| AP5 | [Boeing D5-15481-1, AS-504 reference trajectory](https://ibiblio.org/apollo/Documents/BOEING-D5-15481-1%20-%20Saturn%20V%20AS-504%20-%20Launch%20Vehicle%20Reference%20Trajectory%20-%20Volume%201%20of%202.pdf) | drag curve, read by eye |
| AP6 | [Saturn V AS-506 flight evaluation report](https://archive.org/stream/saturn-v-launch-vehicle-flight-evaluation-report-as-506/saturn-v-launch-vehicle-flight-evaluation-report-as-506_djvu.txt) | mass in orbit |
| MER | [University of Maryland, mass estimating relations, 2024](https://spacecraft.ssl.umd.edu/academics/483F24/483F24L08.MERs/483F24L08.MERsx.pdf) | tanks, engines, avionics |
| HASA | [NASA CR-182226, hypersonic aerospace sizing analysis](https://www.pdas.com/refs/cr182226.pdf) | wings, bodies, gear, heat shield |
| BT1 | [Beta two-stage vehicle, design and evolution, NTRS 19930017829](https://archive.org/stream/NASA_NTRS_Archive_19930017829/NASA_NTRS_Archive_19930017829_djvu.txt) | lift/drag (figure, by eye), check |
| BT2 | [NASA TM-105559](https://ntrs.nasa.gov/citations/19920012304) | climb path |
| BT3 | [NASA TM-106448](https://ntrs.nasa.gov/citations/19940017090) | turbojet curves (figures, by eye) |
| BT4 | [NTRS 19920012293](https://ntrs.nasa.gov/citations/19920012293) | 349 kN turbojet |
| PD2 | [NASA Point Design 2, NTRS 20140003206](https://archive.org/stream/NASA_NTRS_Archive_20140003206/NASA_NTRS_Archive_20140003206_djvu.txt) | check of air launch |
| MAKS | [MAKS](https://www.fplib.org/partners/mwade/lvs/maks.htm) and [MAKS-M](https://www.fplib.org/partners/mwade/lvs/maksm.htm), encyclopaedia pages | release conditions, lives |
| IH | [Interim HOTOL](https://www.fplib.org/partners/mwade/lvs/inthotol.htm), encyclopaedia page | dry mass |
| BAI | [Baikal booster](https://russianspaceweb.com/baikal.html) | dry mass |
| AN225 | [Antonov An-225](https://en.wikipedia.org/wiki/Antonov_An-225_Mriya) | carrier, airport |
| ROC | [Stratolaunch Roc](https://en.wikipedia.org/wiki/Scaled_Composites_Stratolaunch) | carrier, airport |
| A380 | [Airbus A380](https://en.wikipedia.org/wiki/Airbus_A380) | airport |
| XB | [XB-70 Valkyrie](https://en.wikipedia.org/wiki/North_American_XB-70_Valkyrie) | dry mass |
| CONC | [Concorde](https://en.wikipedia.org/wiki/Concorde) | tyres, take-off speed |
| TYRE | [Goodyear aviation tyre data book, June 2018](https://www.goodyearaviation.com/resources/pdf/databook-6-2018.pdf) | tyre speed and load |
| ACN | [ACN-PCN method](https://en.wikipedia.org/wiki/ACN-PCN_method) | pavement load of the 777-300ER |
| SR71 | [SR-71](https://en.wikipedia.org/wiki/Lockheed_SR-71_Blackbird) | shape, dry mass |
| XBF | [NASA TM X-3532, XB-70 lift and drag in flight, 1977](https://archive.org/stream/NASA_NTRS_Archive_19770017156/NASA_NTRS_Archive_19770017156_djvu.txt) | measured drag, N1 |
| CC52 | [NASA TN D-6762, 1972](https://archive.org/stream/NASA_NTRS_Archive_19720016189/NASA_NTRS_Archive_19720016189_djvu.txt) | scramjet mass, 139 kg per m² of intake |
| CC24 | EUCASS2022-4914, in `combined-cycle-airbreathing.tsv` | scramjet impulse |
| RD701 | [RD-701](http://www.astronautix.com/r/rd-701.html), encyclopaedia page; engine never flown; two masses given, the heavier is used | three-propellant engine |
| OD040 to OD049, OD105 to OD110 | `sources/official-dimensions.tsv` | MAKS release, check on MAKS-M |
| OD240 to OD244 | same file | sideways load accepted by satellites |
| N1A | [Composite cryogenic tank, NASA and Boeing](https://archive.org/stream/NASA_NTRS_Archive_20150021410/NASA_NTRS_Archive_20150021410_djvu.txt): 5.5 m tank, 5 136 microstrain at 400 kPa with liquid hydrogen (tested); 33 % lighter than aluminium-lithium (calculated). [Boeing, 2022](https://www.boeing.com/features/2022/02/performing-under-pressure): 4.3 m tank tested, about 30 % (announced) | N1, tanks: 25 %, the low end |
| N1B | [NASA on the 787](https://www.nasa.gov/aeronautics/advanced-composites-coming-of-age-in-aviation-with-help-from-nasa): 18 t lighter, half composite; [20 %, quoted from Boeing](https://migflug.com/afterburner/de/why-airliners-carbon-fiber-composite-vs-aluminium/) (announced, second hand). Carrier: Roc alone [ROC] | N1, airframe |
| N1C | [RS-25](https://en.wikipedia.org/wiki/RS-25): 3 177 kg, 2 279 kN (the same page also says 3.5 t) | N1, hydrogen engine, flown |
| N1D | [Raptor 3, company figures, 12 May 2026](https://spaceflightnow.com/?p=73391): 1 525 kg, 2 452 kN at sea level | N1, methane engine, mass announced |
| N1E | [Merlin 1D](https://en.wikipedia.org/wiki/SpaceX_Merlin): 470 kg, 845 kN at sea level (the mass has a weak source) | N1, kerosene engine, flown |
| N1F | [Canadarm](https://www.asc-csa.gc.ca/eng/iss/canadarm2/c1-c2.asp), 410 kg | return of satellites |
| D21 | [D-21 and its carrier](https://en.wikipedia.org/wiki/Lockheed_D-21) | accident of 1966 |
| CODEF | [ICAO working paper on large aircraft](https://www.icao.int:443/WACAF/Documents/APIRG/2005/NLA_TF2/NLA_TF2wp01-1_en.pdf), **seen in a search extract, not opened** | 80 m span of code F |

Marks in the code: S sourced, C calculated, A assumed. Each assumption is either varied in `compare.py` or listed above.
