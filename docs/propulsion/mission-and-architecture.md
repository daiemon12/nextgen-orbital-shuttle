# Mission and architecture: what the propulsion must deliver

Source ids in brackets refer to `sources/mission-and-architecture.tsv`.
Status words: `measured` (flight, test or accounting record), `calculated (study)` (result of the cited study), `calculated (here)` (our arithmetic, shown), `assumed`. "Summary only" means the document itself was not opened. t = 1000 kg.

## 1. The answer first

1. **Two stages, not one.** No single-stage vehicle has ever reached orbit. X-30 and X-33 stopped before flight on mass and structure [gao93, gaox33, x33tank].
2. **The all-rocket two-stage vehicle with vertical take-off beats the starting idea on dry mass.** Three theses, each with one method for all vehicles, find 1.5 to 2.6 times more empty mass per kilogram of payload for a runway vehicle with an air-breathing booster [dissel05, caldwell05, brock04].
3. **An air-breathing booster with a ramjet wins on take-off mass** (18 to 36 % less) and first-stage propellant (up to 81 % less) [knip72, caldwell05, dissel05]. Propellant is cheap and hardware is not: NASA put the cost break-even at 1000 launches or more [knip72].
4. **The winged, uncrewed orbiter landing on a runway is well supported.** In DLR's 2025 comparison it carries 14 to 49 % more than the same upper stage landing on its engines [euc25]. Only the runway take-off lacks support.
5. If the runway take-off is kept, the form to keep is a turbojet plus ramjet booster separating at Mach 4 to 5.5 and a hydrogen and oxygen rocket orbiter. A rocket in the same vehicle, taken to orbit, is not.

<img src="../images/flight-profile.svg" width="830" alt="Diagram of the flight: take-off from a runway on an air-breathing carrier, separation at Mach 4 to 5.5, rocket climb to orbit, satellites released, re-entry and landing on a runway while the carrier flies back">

*The runway option of point 5. Concept, not a chosen design: point 2 explains why a vertical take-off stays in the comparison. Our own diagram, [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt).*

## 2. What flew, what stayed on paper

| Vehicle | Type | Status | Lesson |
|---|---|---|---|
| Falcon 9 | Rocket, reusable first stage only | 37 flights on one booster, fastest reflight 9 days (`measured`) [bgr26] | Partial reuse is enough to lead the market |
| Space Shuttle | Partly reusable, runway landing | 135 launches (`measured`) [ssme11] | Reusable is not quickly reusable |
| X-37B | Uncrewed, 4990 kg, runway landing [x37b12] | Seven missions landed, up to 908 days (`measured`) [x37blist] | Uncrewed re-entry and landing solved at small scale |
| Starship | Two-stage rocket, meant to be fully reusable | First orbit on 28 September 2026, 26 satellites released, both stages ended in the sea (`measured`) [ship14] | The main competitor, no upper-stage reuse yet |
| X-30 | Air-breathing single stage | Never built. Needed 249 t at take-off, limit 193 t (`calculated (study)`) [gao93] | Mass growth |
| X-33 | Rocket single-stage demonstrator | Never flew. Composite hydrogen tank failed on test (`measured`) [x33tank]. Speed goal cut from Mach 15 to 13.8 because of weight [gaox33] | No mass left to repair a problem |
| Skylon, SABRE | Pre-cooled combined engine | Paper vehicle, parts tested. Company in administration since 31 October 2024 [pwc24, summary only]. ESA's study converged on two stages, SABRE to Mach 5 only [esasabre] | Even SABRE needed a second stage |

## 3. Mass comparison of published studies

All `calculated (study)`, converted to tonnes. Dry mass covers both stages, without payload. Compare inside one study only: margins and orbits differ.

| Study and vehicle | Take-off | Staging | Payload | Gross | Dry |
|---|---|---|---|---|---|
| **NASA 1994** [access94], 407 km, 51.6° | | | | | |
| Rocket, one stage | vertical | none | 11.3 | 890 | 72 |
| Air-breathing and rocket, one stage | runway | none | 11.3 | 416 | 108 |
| Turbofan-ramjet booster, rocket orbiter | runway | Mach 5 | 11.3 | 364 | 138 |
| **Maryland 2005** [dissel05], 185 km | | | | | |
| Rocket, kerosene then hydrogen | vertical | 2134 m/s | 9.1 | 531 | 79 |
| Rocket, all hydrogen | vertical | 2134 m/s | 9.1 | 463 | 97 |
| Turbine-ramjet-scramjet booster | runway | Mach 10 | 9.1 | 379 | 145 |
| Rocket booster, scramjet orbiter | vertical | Mach 4 | 9.1 | 238 | 50 |
| **AFIT 2005** [caldwell05], 93 × 185 km | | | | | |
| Kerosene rocket booster, hydrogen orbiter | vertical | 2134 m/s | 9.1 | 548 | 73 |
| Turbine-ramjet-scramjet booster | runway | 2438 m/s | 9.1 | 390 | 130 |
| Turbojet-only booster | runway | 1219 m/s | 9.1 | 519 | 169 |
| **NASA 1972** [knip72], 500 km | | | | | |
| Rocket, hydrogen | vertical | not noted | 22.7 | 2040 | 340 |
| Turboramjet booster | runway | 2229 m/s | 22.7 | 1300 | 660 |
| **Beta II, final** [beta2evo], station orbit | runway | Mach 5.5 | 8.2 | 454 | 226 |
| **Shuttle II** [shut2], 485 km, 28.5° | vertical | Mach 3 | 16.8 | 1114 | 121 |

- **Same take-off mass, 454 t** [brock04]: rocket pair 16.6 t of payload, turbojet and rocket pair 11.5 t. The turbojet vehicle no longer reaches orbit if the orbiter's inert fraction exceeds 0.12; the rocket pair still does at 0.19.
- **Why the mass grows.** Wings and gear carry the full take-off mass, about four times the landing mass [dissel05]. Turbines are dead weight above Mach 3 to 4. Engines breathing air weigh about ten times more than rockets of the same class [saengerTA].
- **Money.** NASA 1994: 28 billion dollars of technology and development for the air-breathing two-stage vehicle, 17.6 to 18.5 for the rocket single stage. For Sänger, the German parliament's assessment put the break-even with Ariane 5 near 20 flights a year and expected 8 to 15 [saengerTA].
- **Where sources disagree.** NASA 1994 preferred a rocket single stage; X-33 then showed how thin its margin was. ESA's winged launcher study judged a Sänger type feasible [wlc96, summary only]; FESTIP found it not competitive [festip99, summary only]. The German assessment denies any take-off mass gain at equal payload, against the figures above, and sees the benefit in a more generous empty mass [saengerTA].

## 4. Velocity budgets

**Vertical take-off, all rocket** (`calculated (study)`, 454 t, 200 km, 28.5°) [tartabini15]: both stages supply 9159 m/s; orbital velocity is 7791 m/s; the difference, 1369 m/s, is gravity and drag less Earth rotation.

**Runway take-off, air-breathing booster.** No open source splits gravity and drag for a complete runway ascent. Two indirect measures (`calculated (here)`):

*Effective specific impulse of the booster leg*, `I_eff = V / (g0 ln(m0 / (m0 - mp)))`:

| Study | V reached | m0, mp | I_eff | Engine Isp | Share that becomes speed |
|---|---|---|---|---|---|
| Turboramjet, hydrogen [knip72] | 2229 m/s | 1300 t, 260 t | 1020 s | 4540 to 2700 s | about 28 % |
| Turbojet, kerosene [caldwell05] | 1219 m/s | 664 t, 107 t | 707 s | 2120 to 1500 s | about 40 % |

Fly-back fuel or reserves are included, so the shares are lower bounds. A vertical rocket turns about 85 % of its impulse into orbital speed (7791 / 9159). **Never size the booster with the engine's own Isp and the rocket equation.**

*Velocity left for the orbiter*, `dV = g0 Isp ln(m0 / m1)`:

| Study | Staging m/s | Orbiter dV m/s | Sum m/s |
|---|---|---|---|
| Sänger Horus [koelle93, abort93, summary only] | 2056 | 5920 | 7980 |
| NASA 1972 [knip72] | 2229 | 6270 | 8500 |
| AFIT turbojet [caldwell05], Isp 450 s `assumed` | 1219 | 7460 | 8680 |
| Beta II, first version, polar [beta2] | 1960 | 6990 | 8960 |
| NASA 1994 [access94], Isp 455 s `assumed` | 1500 | 7540 | 9040 |
| Beta II, final, polar [beta2evo] | 1650 | 7800 | 9450 |

Rule: **orbiter dV = 9000 m/s minus staging speed, plus or minus 400**, for 300 km, medium inclination, staging between Mach 4 and 7 (`assumed`, safe side of the 8930 m/s mean of the opened studies).

## 5. Staging Mach number

Orbiter gross mass for 10 t, Isp 452 s, `calculated (here)` with the model of section 13. "2005" is the inert mass of the two 2005 theses; "Beta II" is 23 % lighter.

| Staging | Speed m/s | Orbiter dV | Beta II level | 2005 level |
|---|---|---|---|---|
| Mach 4, 24 km | 1191 | 7809 | 242 t | 369 t |
| Mach 5.5, 28 km | 1650 | 7350 | 200 t | 288 t |
| Mach 6.5, 30 km | 1962 | 7038 | 177 t | 247 t |

- **NASA came down from Mach 8 to 6.5, then 5.5**, because ramjet and inlet might not be coolable at Mach 6 to 6.5. The last step cost about 5 % of take-off mass [beta2siz, beta2evo].
- **Going down to Mach 4.5** raised the booster-with-orbiter mass by 45 % against Mach 6.5 [beta2siz].
- **Gap with the companion document.** `combined-cycle-airbreathing.md` recommends Mach 4 from engine maturity. Vehicle mass favours 5 to 6.5: at Mach 4 the orbiter is 21 to 28 % heavier than at 5.5. Plan the first engine for Mach 4 and keep 5.5 as the growth target.
- **Return.** After Mach 6 the booster is about 500 km down range [bussler17]. At Mach 3 a winged booster glides back with no engine [shut2].

<img src="../images/launch-options.svg" width="830" alt="Bar chart of the speed at separation: subsonic carrier 0.24 km/s, turbojet 0.8 to 1.2 km/s, turbojet plus ramjet 1.2 to 1.65 km/s, winged rocket stage 1.4 km/s, out of 7.8 km/s in orbit">

*Concepts to compare, not a chosen design. Our own diagram, [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt).*

Where the speeds come from. Ids starting with CC refer to `sources/combined-cycle-airbreathing.tsv`.

- **Subsonic carrier:** Mach 0.8 at about 12 km, `announced by the maker` in a [NASA interview on Pegasus](https://www.nasa.gov/podcasts/welcome-to-rocket-ranch/episode-16-an-iconic-launch/). 0.24 km/s is Mach 0.8 times 295 m/s, `calculated (here)`.
- **Turbojet:** Mach 2.7 from [CC43], about 0.8 km/s `calculated (here)`; Mach 4, 1219 m/s from [caldwell05].
- **Turbojet plus ramjet:** first two rows of the table above.
- **Winged rocket stage:** 1.4 km/s from [CC13], and 2.3 to 3.3 km/s with a vertical take-off from [CC14], both `calculated (study)`.
- **Orbit:** 7791 m/s at 200 km [tartabini15].

## 6. Demand: payload, orbits, flights per year

| Item | Value | Status and source |
|---|---|---|
| Payloads catalogued | 4530 in 2025, of which 3171 Starlink | `measured`, private catalogue [keeptrack26] |
| Starlink V2 Mini Optimized | 29 per Falcon 9, about 575 kg each | press [sfn25]; mass `calculated (here)`, 800 - 225 kg |
| Starlink drop-off orbit | below 400 km, then own propulsion | operator [starlink23] |
| Amazon Leo | 3232 satellites due by 30 July 2029; 32 per Ariane 64 | regulator [fcc26], agency [cnes26] |
| Ariane 62 / 64 | 10 / 20 t to 250 km, 51.6° | manual [a6man] |
| Vega C, Electron | 2.2 t to 700 km; 0.3 t to low orbit | [vegac], [electron22] |

**The shuttle needs no high orbit, only a clean circular drop-off near 300 km.** With 9 t of satellites, 1000 a year need 64 flights and 3171 need 203 (`calculated (here)`). The 1000-launch break-even then takes 16 or 5 years.

**Prices to beat.** Falcon 9: 74 million dollars, 22 000 kg at most [spacex26], so 3360 dollars/kg at best (`calculated (here)`). DLR's cost model gives about 700 euros/kg for a fully reusable 100 t rocket and finds full and partial reuse close to each other for heavy launchers [acta26]. Shared flights: about 7000 dollars/kg [rideshare26, summary only].

## 7. Flight rate and refurbishment

| System | Fact | Source |
|---|---|---|
| Shuttle orbiter | Planned two weeks. Eight 1997 flows: 81 to 178 working days, about 30 % of hours on unplanned repair | `measured` [mccleskey05] |
| Shuttle main engine | Rated 55 flights or 27 000 s. Removed after every flight from STS-26R on | `measured` [ssme11] |
| Falcon fleet, August 2026 | 26 boosters, four at 30 flights or more, 614 reflights; about 40 days between flights on average | `measured`, press [zq3, techtimes26] |
| Engine life in cost studies | 25 uses with runway landing, 20 with vertical landing; upper stages 50 | `assumed` by DLR [acta26] |
| Refurbishment limit | Above 40 % of a new first stage, reuse costs more than it saves; little gain past 20 reuses | `calculated (study)` [dlr19] |

For the engines: inspect in place, no removal between flights, count life in cycles too, few fluids. Taking off like an aircraft does not bring aircraft-like upkeep [dissel05].

## 8. Design rules for a first sizing

| Rule | Value | Valid for | Source |
|---|---|---|---|
| Take-off thrust / weight, runway | 0.55 to 0.7 | 0.55 is the Beta II optimum | [beta2siz, dissel05, caldwell05] |
| Take-off thrust / weight, vertical | 1.3 to 1.45 | Winged or landing boosters | [shut2, dissel05, euc25] |
| Orbiter thrust / weight | 1.0 to 1.17 | Staging above 1200 m/s | [knip72, beta2siz] |
| Transonic margin | thrust 40 % above drag | Turboramjet booster | [knip72] |
| Dynamic pressure | 72 to 96 kPa maximum | Ramjet climb | [beta2siz, knip72] |
| Take-off speed | 116 m/s | Runway launcher | [dissel05] |
| Runway limit | 680 t or 1000 t | Two assumptions | [dissel05, saengerTA] |

## 9. Hard points and how others handled them

- **Transonic pinch.** It sizes the engines. NASA's minimum margin means drag takes 71 % of thrust there [knip72].
- **Turbines above Mach 3.** Final Beta II stacks turbines above and ramjet below, closes the turbines at Mach 3, and uses no booster rocket [beta2siz, beta2evo].
- **Separation at Mach 4 to 7.** Studies pull up first (1.5 g in [knip72]). Never flown.
- **Hydrogen volume.** Tanks are about 2.4 times larger than for methane [euc25]. Still, hydrogen instead of kerosene in the orbiter cuts take-off mass by 14 to 22 % with no more dry mass [caldwell05].

<img src="../images/enterprise-747-separation.jpg" width="640" alt="The orbiter Enterprise rising from the back of its Boeing 747 carrier aircraft in flight">

*A winged orbiter leaving the back of a carrier aircraft: Enterprise, 12 October 1977, at subsonic speed and without engine thrust. No orbiter has done it at Mach 4. Photo: [NASA](https://images.nasa.gov/details/S77-28931), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 10. What is still missing

- A sourced split of gravity and drag losses for a runway ascent.
- Full FESTIP and Sänger mass tables (paid or dead links).
- Refurbishment hours of Falcon 9 and X-37B: not public.
- Mass of the newest Starlink satellite; official shared-flight prices (page not readable).
- An uncrewed-only study.

## 11. Parts to model first in CATIA

1. **Turbojet envelope:** 3.12 m long, 1.68 m diameter, 3107 kg, 349 kN at sea level [beta2]. AFIT gives 6.8 by 1.9 m for 348 kN [caldwell05]; the difference is probably nozzle and afterburner.
2. **Over-under nacelle bay** for that engine and a ramjet duct.
3. **Payload bay:** 79 m³ for 9.07 t [caldwell05].
4. **Orbiter thrust frame for 2.3 MN.**
5. **Booster to orbiter release fittings** for a 200 t orbiter.

## 12. Requirements for the propulsion

Reference: runway two-stage vehicle, the harder case for propulsion. The vertical rocket (option 1 below) is carried in parallel.

| Requirement | Value | Status | Basis |
|---|---|---|---|
| Payload range | 5 to 11 t, reference 10 t | range sourced, reference `assumed` | [beta2evo, access94] |
| Target orbit | 300 km circular, 53° | altitude sourced, rest `assumed` | [starlink23] |
| Separation | Mach 5.5, 28 km, 1650 m/s. First step Mach 4, 1191 m/s | Mach sourced, altitude `assumed` | [beta2evo], companion document |
| Orbiter velocity | 7350 m/s | `calculated (here)` | 9000 - 1650 |
| Orbiter gross mass | 200 t: propellant 162, inert 28, payload 10 | `calculated (here)` | 200 / exp(7350 / (9.807 × 452)) = 38.1 t at burnout |
| Orbiter thrust, vacuum | 2.0 to 2.3 MN | `calculated (here)` | 200 t × 9.807 × 1.0 to 1.17 |
| Orbiter Isp, vacuum | 452 s | `assumed` | Shuttle engine class |
| Orbiter burn time | 366 to 313 s | `calculated (here)` | 162 t / 442 to 518 kg/s |
| Orbiter throttling | to 57 or 49 % | `calculated (here)` | 3 g (`assumed`) × 38.1 t |
| Take-off mass | 300 to 705 t, reference 445 t | `calculated (here)` | section 13; 200 t / 0.45 |
| Booster static thrust | 2.4 to 3.05 MN | `calculated (here)` | 0.55 to 0.7 × 445 t × 9.807 |
| Turbojets | 7 to 9 of 349 kN, no engine-out margin | `calculated (here)` | 2.4 to 3.05 / 0.349 |
| Booster fuel, hydrogen | 68 t | `calculated (here)` | 445 × (1 - exp(-1650 / (9.807 × 1020))) |
| Ramjet range | Mach 3 to 5.5 | sourced | [beta2evo] |
| Climb time | 600 to 1000 s | `assumed` | 600 s to Mach 5 in [eucass19] |
| Fly-back | 500 km, 2000 s | sourced, time `calculated (here)` | [bussler17], 250 m/s |
| Rocket flights between overhauls | 25, life 100 | `assumed` | DLR 25, Falcon 9 above 37 |
| Air-breathing engine overhaul | 100 flights, 78 h | `assumed` | 100 × (800 + 2000) s |
| Turnaround | 9 days or less | `assumed` | Falcon 9 record [bgr26] |

## 13. Options compared, and what would change the ranking

**Published figures, scaled linearly to 10 t of payload** (`calculated (here)` from section 3 and variants in the same studies). Thrust uses section 8 ratios. Orbits differ: ignore gaps under 15 %.

| Option | Take-off, staging | Take-off mass t | Dry t | Propellant t | Dry per t payload | Take-off thrust MN | Lost each flight | Least proven item | Rank |
|---|---|---|---|---|---|---|---|---|---|
| 1. Kerosene or methane rocket, hydrogen winged orbiter | vertical, Mach 3 to 2.1 km/s | 586 to 663 | 72 to 87 | 488 to 581 | 7.2 to 8.7 | 8.0 to 8.5 | nothing | orbiter heat shield upkeep | **1** |
| 2. Same, hydrogen on both stages | vertical, 2.1 km/s | 510 to 899 | 107 to 150 | 393 to 739 | 10.7 to 15.0 | 7.0 to 12.3 | nothing | large hydrogen booster tank | 2 |
| 3. Turboramjet booster, hydrogen orbiter | runway, Mach 5 to 7.5 | 322 to 573 | 122 to 291 | 190 to 272 | 12.2 to 29.1 | 1.7 to 3.9 | nothing | ramjet cooling, separation | **3, first with a runway** |
| 4. Turbojet-only booster | runway, Mach 4 | 572 to 732 | 186 to 213 | 376 to 509 | 18.6 to 21.3 | 3.9 to 5.0 | nothing | orbiter dry mass | 4, first step of 3 |
| 5. Turbine, ramjet, scramjet booster | runway, Mach 8 to 10 | 418 to 499 | 143 to 160 | 248 to 334 | 14.3 to 16.0 | 2.9 to 3.4 | nothing | scramjet | 5 |
| 6. Rocket booster, scramjet orbiter | vertical, Mach 4 | 262 to 359 | 55 to 73 | 197 to 276 | 5.5 to 7.3 | 3.6 to 4.9 | nothing | scramjet to Mach 14 | long term |
| 7. Single-stage rocket | vertical | 788 | 64 | 714 | 6.4 | 10.8 | nothing | tank and structure mass | rejected |
| 8. Single stage, air-breathing and rocket (starting idea) | runway | 368 | 96 | 263 | 9.6 | 2.5 | nothing | everything above Mach 6 | rejected |
| 9. SABRE stage, expendable upper stage [eucass19] | runway | 220 to 245 | 55 to 63 | 155 to 172 | 5.5 to 6.3 | not noted | upper stage | engine, programme ended | rejected |
| 10. Methane rocket, both stages landing on engines, 100 t class [dlr24] | vertical | 570 | 45 | 515 | 4.5 | 8.1 | nothing | upper-stage return | not in the 10 t class |

Options 7 and 8 look light because their margins were never demonstrated.

**Same method for all, 10 t to 300 km, 53°** (`calculated (here)`). Light: inert masses 30 % below 2005. Heavy: 2005 level.

| Option | Orbiter t | Take-off t | Dry t | Propellant t | Of which hydrogen t |
|---|---|---|---|---|---|
| 1 | 116 to 167 | 395 to 620 | 50 to 89 | 335 to 522 | 12 to 18 |
| 2 | 116 to 167 | 339 to 539 | 57 to 110 | 272 to 420 | 39 to 60 |
| 3, Mach 5.5 | 179 to 288 | 300 to 705 | 99 to 355 | 191 to 340 | 66 to 141 |
| 4, Mach 4 | 212 to 363 | 354 to 606 | 112 to 198 | 232 to 398 | 25 to 43 |

Method: orbiter inert = k (17.4 t + 0.118 × propellant), fitted on five orbiters of [dissel05, caldwell05], k = 0.7 or 1; booster `m0 = m_orbiter / (exp(-V / (g0 I_eff)) - f)`, f being booster empty mass over take-off mass. Staging speed plus orbiter dV: 8240 m/s (options 1, 2, `assumed` from both theses), 9000 m/s (3, 4).

| Option | I_eff s | f |
|---|---|---|
| 1 | 213 to 220 | 0.08 to 0.09 |
| 2 | 275 | 0.11 (`assumed`) to 0.14 |
| 3 | 1020 | 0.25 (`assumed`) to 0.44 |
| 4 | 707 | 0.24 |

Fed with five published vehicles, it returns take-off and dry masses within 8 %: a check of the arithmetic, not of the inputs.

**What would change the ranking**

| Change | Threshold | Effect |
|---|---|---|
| Lighter runway booster | f near 0.11; studies give 0.24 to 0.44 | Option 3 equals option 1 on dry mass |
| Ramjet pays for itself | f below 0.28 to 0.30 at Mach 5.5 | Option 3 beats 4. Above, stop at Mach 4 |
| Flight rate | 1000 launches or more [knip72]. Here: 550 to 1460 flights per airframe, if hardware costs 1000 times propellant per kg (`assumed`) | Option 3 can pass 1 on cost |
| Hydrogen price | Below kerosene plus twice oxygen, per kg. Option 3 burns six to eight times more hydrogen than option 1 | Otherwise its propellant saving is in mass, not money |
| Launch site | No vertical pad allowed | Options 3 and 4 win by default. Option 3 lifts at most 9 to 33 t under a 680 t runway limit |
| Scramjet flown on a reusable vehicle | Mach 14 | Option 6 first |
| Proven light hydrogen tank | empty mass about 8 % of take-off mass | Option 7 returns |
| Payload per launch | 50 to 100 t, DLR's lowest cost per kg [acta26] | Option 10, with a winged upper stage |

**Decision to take.** Keep option 1 as baseline and option 3, entered through option 4, as challenger. Both need the same winged uncrewed orbiter and the same hydrogen engine of 2 MN class: start there.
