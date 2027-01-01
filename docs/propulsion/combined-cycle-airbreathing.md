# Combined-cycle air-breathing propulsion: turbojet plus ramjet in one nacelle

Sources are listed in `sources/combined-cycle-airbreathing.tsv` and cited here as [CCnn]. Each key figure is marked **M** (measured), **C** (calculated by the source), **A** (assumed or design target) or **H** (calculated here, method given). NTRS did not answer while this was written: some NASA reports were read through a public archive copy, others only as abstracts, as the source list says.

## 1. Short answer

- A turbojet plus ramjet nacelle makes sense on the **first stage only**, with the hand-over between Mach 2.5 and 3.5 and stage separation at about **Mach 4**. Mach 5 is an upper bound to be earned by tests.
- Flight proof stops at Mach 3.2 (J58). Above that there are ground tests and paper studies.
- The hand-over is mainly a thrust problem: thrust can fall to about a fifth of its value for some tens of seconds. The architecture must fill that hole.
- The sources do **not** show that such a stage beats a reusable rocket stage. Three of four university comparisons go against it, and so does the German study of Sänger II, the closest project to ours. Test the choice against a rocket first stage before any detailed design.

## 2. What ran, what flew, what stayed on paper

| Engine | Layout | Status | Mach reached or aimed at | Source |
|---|---|---|---|---|
| Nord Griffon II (Atar 101E + ramjet) | turbojet inside the ramjet duct, common intake and nozzle | flew 1957-1961 | 2.19 in October 1959 (M) | [CC16][CC47] |
| P&W J58 (SR-71) | single-spool turbojet, six bypass tubes to the afterburner | in service, over 11 000 h above Mach 3 | 3.2 (M) | [CC17][CC18] |
| Russian turboramjets (CIAM) | several, full-scale demonstrators | ground runs lasting hours | 3 to 4 simulated (M) | [CC15] |
| HYPR (Japan, 1989-1999) | variable-cycle turbofan + methane ramjet | combined engine built and run; ramjet model at Mach 5.5 | turbo to 3, ramjet 2.5 to 5 (A) | [CC36][CC37][CC38] |
| ATREX (Japan) | precooled fan driven by heated hydrogen | 63 sea-level firings, 3 300 s | 0 to 6 (A) | [CC16][CC22] |
| JAXA precooled turbojet | cooler + small turbojet + afterburner | run with 900 K air | 4 simulated (M) | [CC20] |
| RTA-1 (NASA / GE) | YF120 core, bypass to a "hyperburner" | parts tested, cancelled in 2004 | 4.1 (A) | [CC03][CC33][CC34] |
| CCE-LIMX (NASA) | over-under, two ducts | inlet tested in a wind tunnel, no engine inside | hand-over at 3 and 4 (M) | [CC01] |
| Hermeus Chimera | small turbojet + cooler + bypass to a ramjet | ground hand-over in November 2022; not flown by September 2026 | about 3; facility up to 4 | [CC30][CC31][CC32] |
| Sänger II first stage | concentric turbo-ramjet | paper, stopped in 1994 | hand-over 3 to 4, separation 6.6 to 6.8 (A) | [CC06][CC29] |
| SABRE | precooled core + rocket | cooler tested at Mach 5 conditions; core never test-ready | 5 (A) | [CC26][CC27] |

No proof was found that RTA-1 ever ran complete.

<img src="../images/sr71-front.jpg" width="560" alt="Head-on view of an SR-71B on the ground, with the pointed spikes of its two engine inlets">

*SR-71B, with its two J58 engines behind movable inlet spikes. Photo: [NASA/Jim Bean](https://images.nasa.gov/details/EC91-0365-7), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 3. Useful figures

### 3.1 Specific impulse

| Engine and condition | Specific impulse | Kind | Source |
|---|---|---|---|
| Kerosene turbojet, sea level, dry / afterburning (pressure ratio 15) | 3 325 s / 2 326 s | C, converted from fuel consumption | [CC02] |
| Variable-cycle engine, sea level, dry / afterburning | 3 629 s / 2 428 s | C, converted | [CC02] |
| Turbojet of a Mach 4 vehicle, transonic with afterburner | about 1 800 s | C | [CC07] |
| Same vehicle, worst point of the hand-over | 675 s | C | [CC07] |
| Hydrogen expander air turborocket, Mach 0 to 4.25 | 4 000 to 5 000 s | C, uninstalled | [CC03] |
| JAXA precooled turbojet, hydrogen, sea level | 2 000 to 2 100 s | A | [CC21] |
| RBCC, hydrogen: ejector mode up to Mach 2 | below 500 s, rising to 604 s | C | [CC24] |
| RBCC ramjet mode, Mach 2 to 5 | 4 234 s falling to 3 048 s | C | [CC24] |
| RBCC scramjet mode, Mach 5 to 10 | 2 984 s falling to 1 207 s | C | [CC24] |
| SABRE class, hydrogen, air-breathing | 2 596 s at take-off, 3 550 s at Mach 2.65, 3 493 s at Mach 5 | C | [CC24] |
| SABRE class at Mach 5 and 25 km | 1 832 s | C | [CC25] |

The two SABRE values differ by a factor of nearly two. The lower one subtracts the drag of taking the air on board and includes the bypass burner: use net values of that kind.

### 3.2 Thrust and mass

| Item | Value | Kind | Source |
|---|---|---|---|
| J58 thrust-to-weight | 4.6 from 133.4 kN and 2 948 kg; 5.2 from the 151 kN class; 5.2 was the design requirement | H from published data; A | [CC17][CC18][CC19] |
| Mach 4.5 turbojet, 589 kN with afterburner, 4 600 kg with nozzle | 13 | C, relies on metal composites that do not exist in service | [CC02] |
| Same, variable-cycle engine, 601 kN, 6 100 kg | 10 | C, same reserve | [CC02] |
| Same turbojet with today's mass rule, about 9 100 kg | 6.6 | H, rule of section 5 | [CC02] |
| Same engines plus their 5 500 kg intake | 6.0 and 5.3 | H | [CC02] |
| RTA minimum goal | 7 | A | [CC03] |
| Sänger II first stage: 156 t empty, 98 t hydrogen, under a 112 t upper stage | 5 × 360 kN, so 0.50 of take-off weight | A; ratio H | [CC06] |

The Smithsonian gives two J58 masses (2 948 and 3 942 kg); the first fits the 5.2 requirement. The intake is as heavy as the engine: **quote thrust-to-weight for the whole nacelle, never for the bare engine**.

### 3.3 Where the thrust comes from

On the SR-71 the nacelle does the work, not the rotating part [CC17]:

| Share of thrust | Mach 2.2 | Mach 3.2 |
|---|---|---|
| Inlet | 13 % | 54 % |
| Engine | 73 % | 17 % |
| Ejector nozzle | 14 % | 29 % |

## 4. How the hand-over is done

**Tandem or wrap-around (one duct, common burner).** The afterburner becomes the ramjet burner. Schedule for a Mach 4.5 variable-cycle engine (C): fan unloaded from Mach 2.5, low-pressure shaft windmilling at Mach 3, core closed and all air through the bypass at Mach 3.5 [CC02]. RTA-1 planned the same idea: single bypass to Mach 2, double bypass to Mach 3, ramjet burning above, core at flight idle at Mach 4 [CC33]. The J58 is a partial version: above Mach 2.2, air taken after the fourth compressor stage goes through six tubes to the afterburner, but the core never stops [CC18]. For Sänger, a coaxial turbojet shut off between Mach 3 and 4 was judged the least risky choice: stacked ducts need a double nozzle with a middle flap and large inlet flaps [CC06].

**Over-under (two ducts).** Both ducts share the forebody and a movable splitter. In the NASA concept the ramjet duct stays open from take-off, to fill the nozzle and cut base drag. At the chosen Mach number the low-speed cowl closes gradually while the turbine spools down. Success means no unstart, no buzz and no compressor stall. It was shown at Mach 4 and 3 (M), with plugs in place of engines and mostly at constant Mach number [CC01].

**Precooled turbojet.** No hand-over: in the Japanese engine the core runs all the way, as the cooler brings 900 K air down to about 430 K on average (M), at the price of 3.6 % pressure loss, very rich burning (afterburner equivalence ratio 2.2) and an uneven outlet between 390 and 470 K [CC20]. Thrust was not measured in that test.

**Depth of the thrust hole.** For a 19 t Mach 4 vehicle, thrust at the bottom of the hand-over is 18 to 23 % of the value before it (the paper gives both). A faster one (15 s) only reaches 30 %. A turbine running to Mach 2.9 instead of 2.5 reaches about 80 % and shrinks the ramjet from 1.5 to 1.26 times the turbine size [CC07] (C). This is the strongest argument for a turbine good to Mach 3.

<img src="../images/combined-cycle-inlet-model.jpg" width="560" alt="Large metal inlet model hanging under the ceiling of a supersonic wind tunnel">

*Combined cycle engine inlet model in the 10 by 10 foot supersonic wind tunnel of NASA Glenn, 2011. Photo: [NASA/GRC/Quentin Schwinn](https://images.nasa.gov/details/GRC-2011-C-01661), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/). Margin cropped.*

## 5. First sizing

**Air temperature.** Tt = T0·(1 + 0.2·M²). Within 2.5 % up to Mach 3.5; above, real air is cooler (883 K instead of 915 K at Mach 4).

**Captured air at constant dynamic pressure q.** ṁ/A0 = 2q/V.

**Turbojet mass, conventional materials.** W[kg] = 9.89·ṁ·π^0.265, with ṁ the corrected airflow in kg/s and π the overall pressure ratio [CC02]. Fitted on existing supersonic turbojets of roughly 3 to 6 t.

**Scaling an engine.** W/Wref = (D/Dref)^k, k between 2 and 3, about 2.5 in one classic code [CC02].

**Nacelle share of take-off mass.** Vehicle thrust-to-weight divided by nacelle thrust-to-weight: 0.6 (A) and 5.3 give 11 %; 0.6 and 4 give 15 % (H).

**Fuel.** A 19 t vehicle burns 24 % of its take-off mass to reach Mach 5 [CC08] (C). Thrust margin saves fuel: a Sänger-like stage going from Mach 3 to 7 needs 36.1 t of hydrogen at 0.75 m/s², 29.7 t at 1 m/s² and 22.3 t at 1.75 m/s² [CC06] (C, ramjet, no cruise).

**Ramjet at q = 50 kPa (H).** Standard inlet recovery law 1 − 0.075·(M − 1)^1.35, burner exit 2 200 K, 10 % burner pressure loss, 95 % combustion efficiency, nozzle velocity coefficient 0.97, full expansion, no external drag. These are ideal values, for comparing Mach numbers only: at Mach 5 with hydrogen another model gives 3 048 s, a third lower [CC24].

| Mach | Altitude km | Tt K | Recovery | Air kg/s per m² | Isp kerosene s | Isp hydrogen s | Thrust per m², kerosene, kN |
|---|---|---|---|---|---|---|---|
| 2.5 | 15.3 | 484 | 0.87 | 136 | 1 740 | 4 580 | 119 |
| 3 | 17.6 | 599 | 0.81 | 113 | 1 830 | 4 800 | 98 |
| 3.5 | 19.6 | 730 | 0.74 | 97 | 1 870 | 4 880 | 79 |
| 4 | 21.3 | 883 | 0.67 | 84 | 1 860 | 4 860 | 62 |
| 4.5 | 22.8 | 1 052 | 0.59 | 75 | 1 830 | 4 760 | 48 |
| 5 | 24.2 | 1 238 | 0.51 | 67 | 1 760 | 4 570 | 35 |

**Specific impulse moves little between Mach 3 and 5, while thrust per square metre falls by almost two thirds.** A larger capture area, more than fuel, is the price of going from Mach 4 to Mach 5.

**What a higher staging speed buys (H).** Taking the 8.35 km/s that the EUCASS spaceplane needs after a runway take-off [CC24], and a single rocket stage from separation to orbit:

| Separation Mach | Speed share | Mass reaching orbit / mass at separation, 450 s | Same, 370 s |
|---|---|---|---|
| 0.8 | 3 % | 0.159 | 0.107 |
| 3 | 11 % | 0.184 | 0.128 |
| 4 | 14 % | 0.197 | 0.139 |
| 5 | 18 % | 0.211 | 0.151 |

Each Mach number gained gives the upper stage between 1.1 and 1.4 points of its mass.

## 6. What limits each family

| Family | Useful range | What stops it |
|---|---|---|
| Afterburning turbojet | 0 to about 3 | Inlet air temperature. A study with a 1 000 K compressor limit finds the last possible point at Mach 4.25, with thrust already short above 2.5 [CC03] |
| Turbojet + ramjet, common duct | 0 to 4 or 5 | Hot fan windmilling near 1 050 K [CC02]; pressure matching; the core is dead mass in ramjet mode |
| Turbojet + ramjet, two ducts | 0 to 4 or 5, open to scramjet later | Size, mass, and coupling between the two inlets [CC01][CC15] |
| Precooled turbojet or air turboramjet | 0 to 5 or 6 | Hydrogen use, cooler mass, frost. Frost was solved in Japan by wider tube spacing [CC21] |
| SABRE class | 0 to 5, then rocket | Never run as an engine. The company went into administration on 31 October 2024 [CC28] |
| RBCC / ejector ramjet | ejector to 2 or 3, ramjet to 6 or 7 | Poor start: about 15 % better than the rocket alone at rest, twice as good at ramjet takeover (M, components) [CC16]. Heavy inert mass kept some designs from orbit [CC10] |
| Scramjet | above 5 | Two NASA flights of about 10 s each at Mach 6.8 and 9.6 (M) [CC46]. Nothing reusable or long-lasting |

Sources disagree on the crossover between turbojet and ramjet. One gives Mach 2.5 [CC03], another Mach 3 to 3.5 [CC15]. The first compares uninstalled thrust of engines redesigned at every speed, the second specific thrust of matched engines. Take 2.5 for when the ramjet starts to help, 3 to 3.5 for take-over.

## 7. Hard points, and how others dealt with them

- **Transonic pinch.** Drag rise stops acceleration with a large load on the back [CC18], and the NASA study says it limits every supersonic carrier [CC04]. Answers: variable-cycle engine, tail rockets, or air cooling by injection.
- **Hand-over hole.** A small rocket helps. On a 19 t vehicle going to Mach 5, a rocket giving 10 % of take-off weight as thrust, fired for 34 s, saves 124 kg of fuel out of 4 568, or 86 kg once its own mass is counted; the best size is about 6 % [CC08] (C). Another study also uses 10 % [CC53]. The fuel gain is small: the point is to keep accelerating.
- **Inlet unstart.** On the SR-71 the risk appears above Mach 2.2 [CC17]. In the HYPR ramjet, combustion oscillations alone were enough to unstart the inlet [CC37].
- **Cocooning the turbojet.** Once closed, it must be isolated, cooled and restarted for the flight home. NASA lists this as low maturity [CC04].
- **Test facilities.** No facility runs such an engine through its whole Mach range in one go [CC29].

## 8. View: up to which Mach number is it worth it?

**Up to Mach 4, on a reusable first stage that flies often. Not on the orbiter.**

1. *Evidence.* A real engine has flown to 3.2. Hand-over was run on the ground at about 3, and at 3 to 4 for an inlet alone. Mach 4 is one step beyond that; Mach 5 is three (turbine, inlet, structure in 1 240 K air).
2. *Physics.* Between Mach 4 and 5, thrust per square metre drops by more than 40 % and recovery from about 0.67 to 0.51, while the upper stage gains 1.2 to 1.4 points.
3. *Mass.* After the hand-over the turbojet is dead mass. A first stage brings it home; an orbiter would carry it to orbit.
4. *Convergence.* RTA separates its second stage at Mach 4 [CC33][CC35], the NASA-DARPA study uses Mach 4 to 4.5 for its medium-term turbo-ramjet carriers [CC04], and DLR took Mach 2.7 to 3.5 for near-term engines [CC43].

**The counter-argument is serious:**

- *Same stage, three engines.* A 41.6 t winged rocket stage releases a 6.7 t upper stage at 1.4 km/s and 80 km. Two F100 turbofans raise dry mass by nearly 40 % and take-off mass above 55 t. Two ramjets save 5.6 %, but only with a 1.28 m² intake the author calls questionably large; with intakes limited to half the fuselage section, nothing works. The turbofans did help the return: nearly 200 km for 701 kg of fuel, against 110 km in a glide [CC13] (C).
- *Other comparisons, read as abstracts only.* At equal take-off mass, an all-rocket two-stage vehicle carried more payload with less inert mass than versions with turbojets or RBCC [CC10]. Another study finds two-stage rockets strong, horizontal take-off air-breathers far behind and vertical take-off ones competitive [CC09]. A third sees a benefit only from an air-breathing orbiter [CC11].
- *Speed at separation.* Winged rocket first stages studied by DLR separate at 2.3 to 3.3 km/s and 60 to 67 km [CC14] (C). Mach 4 at 21 km is 1.2 km/s. The upper stage must then do much more of the work.
- *Cost, turbo-ramjet against reusable rocket.* The German parliament's study put development at 45 billion marks for Sänger II, 35 for EARL II, a fully reusable winged rocket, and 14 for Ariane 5. Sänger II would match Ariane 5 only from about 150 t a year, or 20 flights, a lower bound. EARL II came out cheaper, a gap the authors ask not to over-read [CC05] (C). Its crewed payload fraction was also better: 1.00 % against 0.82 % [CC06].
- *Cost, other views.* NASA and DARPA rank a subsonic carrier with a reusable rocket first for the medium term and the turbo-ramjet carrier third, in a nearly equal group. A new carrier costs about 10 billion dollars (2010) if subsonic, 17 if supersonic; many such systems could become competitive above six flights a year [CC04]. On Sänger II, sources clash: its designers first aimed at 10 to 30 % **of** the cost of Ariane with Hermes [CC54], a later review says 10 to 30 % **below** Ariane 5 [CC29].

In exchange, the air-breathing stage offers a runway take-off, a powered return and less oxidiser. These operating advantages pay only above some 20 flights a year, if the German figures hold: this project's aim, and its least proven assumption.

**Uncertain in this view:**

- Installed thrust-to-weight: 5 to 6 rests on one paper design with future materials.
- Scale: all hand-over data come from small or engine-less models.
- Vehicle drag, which decides both pinches and is absent from section 5.
- The best separation speed. Air-breathing studies give Mach 6 to 6.5 [CC51] or about 6 for near-term technology in a review quoted by [CC03]; a small winged rocket launcher gives 6 for one reuse and 12 to 13 for ten [CC44]. None of these optima is 4: Mach 4 is where the engine stops being credible, not where the launcher is best.
- Fuel. Hydrogen gives 2.6 times kerosene's specific impulse and cools the air, but needs large tanks.

<img src="../images/stratolaunch-roc.jpg" width="640" alt="Roc, a twin-fuselage aircraft with six engines, in flight with a small vehicle under the centre of its wing">

*Another way to leave a runway: Roc, a subsonic carrier aircraft, with a test vehicle under its centre wing, January 2023. Photo: [Eva Folsom](https://commons.wikimedia.org/wiki/File:230113-_Stratolaunch_Talon_Photo_Chase-091.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), resized.*

## 9. What is still missing

- Measured installed thrust through a complete hand-over. NASA states that its quantitative data are restricted.
- HYPR combined-engine results: only abstracts are free.
- A like-for-like comparison with a rocket first stage for our payload, on the model of [CC13] and [CC05]. [CC09], [CC10], [CC11] and [CC12] could not be read in full.
- Life and maintenance hours of a ramjet burner used hundreds of times.

## 10. Parts worth modelling first in CATIA

1. **Engine envelope.** Mach 4.5 class: 2.1 m maximum diameter, about 7 m long with nozzle, inlet face 1.9 m [CC02] (C). J58 for comparison: 1.27 m by 4.57 m [CC19].
2. **Two-dimensional intake.** Capture 7.5 m² and 2.5 m wide (so 3.0 m high, H), three ramps over about 9 m, diffuser about 8.6 m, exit 1.95 m, over 19 m in all [CC02] (C).
3. **Over-under test duct.** Turbine duct 0.305 m and ramjet duct 0.172 m in diameter at the engine face, movable splitter and ramp [CC01] (M, model scale).
4. **Bypass system.** Six external tubes, fourth compressor stage to afterburner; spike of 26° moving 0.66 m [CC17][CC18].
5. **Small demonstrator.** Intake 0.23 m wide by 0.075 m high, throat from 37.5 mm at rest to 6.0 mm at Mach 6; cooler with 1 296 steel tubes, 2 mm outside diameter, 0.15 mm wall, 320 mm long; whole engine about 2.6 m [CC21].
6. **Small over-under turbojet.** 267 mm diameter, matched to a ramjet giving 1 568 N at Mach 3 and 18.1 km [CC23] (C).
