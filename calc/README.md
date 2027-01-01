# Calculations

Small Python programs, standard library only, no installation. They answer one question: **which way of leaving an airport runway puts satellites in orbit with the least vehicle?** The results are explained in [docs/vehicle/architecture-comparison.md](../docs/vehicle/architecture-comparison.md).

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
| `python calc/compare.py rate` | flights needed before hardware stops dominating the cost | 3 s |

Times on a 12-core machine; `compare.py` uses all cores. `costs.py` is the cost study: see [docs/economics.md](../docs/economics.md). It reads `costs_inputs.tsv`, which `compare.py` writes.

## Method

1. **Flight** (`trajectory.py`). One point with a mass, over a round Earth that turns. Gravity, drag, thrust that depends on altitude and Mach number, limits on acceleration and on dynamic pressure. Runge-Kutta of order 4. Rockets steer with a linear-tangent law, found by Newton's method, to an ellipse of 100 by 500 km. The manoeuvring engines then give 300 m/s: circular orbit, return, 55 m/s of margin.
2. **Winged release.** The vehicle falls from its carrier, pulls up at 2 g at most, then climbs at the constant angle that leaves the most mass in orbit.
3. **Jet climb.** Fixed path of dynamic pressure against Mach number, 71.8 kPa at most, with the lift/drag ratio published for NASA's Beta II. Turbojets to Mach 3, ramjets after. The thrust falls to 30 % for 15 s at the hand-over.
4. **Masses** (`masses.py`). Each part has its published statistical relation. Growth margin: 15 % on first stages, 10 % on orbiters.
5. **Loop.** The size is searched until the payload closes. When no size works, the program says "does not close".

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

Criterion written in the code before the first run: 5 % on Saturn V, 15 % on Falcon 9. **The first three runs failed, the fourth passed** (see below). **No check on a real vehicle covers a winged stage.** The flight model is a little generous, and the mass relations miss real stages by up to 31 % and paper studies by up to 56 %: this is the main uncertainty.

What was corrected along the way, none of it a coefficient adjusted to match:

- Saturn V dropped its interstage ring and escape tower at the wrong moment in the first version.
- The search for the steering law stopped too early. Falcon 9 payloads came out 3 to 36 % low, and the check failed three times. The search was repaired; the same criterion then passed.
- The ramjet used a constant heat capacity. Its impulse was 5 to 20 % above the separate table of the combined-cycle note; it is now within -1 to +10 %.
- The wings of stages released in the air were first sized for landing only. They now carry the pull-up with full tanks. The carrier option with 5 t went from 493 to 544 t, and its best payload at 575 t from 6.0 to 5.3 t.

## Weak points

- The drag curve of Saturn V, the lift/drag ratio of Beta II and two turbojet curves were read by eye on published figures, about ±5 %.
- No heating calculation. Heat shields are a fixed mass per square metre.
- No stability, no trim, no separation dynamics, no engine failure.
- The carrier aircraft is the mean of two real ones, scaled in proportion to its load.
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
| CODEF | [ICAO working paper on large aircraft](https://www.icao.int:443/WACAF/Documents/APIRG/2005/NLA_TF2/NLA_TF2wp01-1_en.pdf), **seen in a search extract, not opened** | 80 m span of code F |

Marks in the code: S sourced, C calculated, A assumed. Each assumption is either varied in `compare.py` or listed above.
