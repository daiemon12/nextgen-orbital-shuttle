# Variable inlet and variable nozzle, take-off to Mach 5

Scope: the inlet and the nozzle of a nacelle that holds a turbojet and a ramjet. The engines themselves are in `combined-cycle-airbreathing.md`. Source ids refer to `sources/inlets-and-nozzles.tsv`.

Reading note. The NASA report server could not be reached from the work machine, so the reports were read as scanned text on archive.org; the links in the source list go to those copies, and the number at the end of each link is the NTRS number. Scanned text can hide reading errors, so the coordinates were checked by recalculation (section 6).

Every key figure is marked **measured**, **calculated** or **assumed**. Recovery means mean total pressure at the engine face (unless another station is named) divided by free-stream total pressure.

## 1. What works

**Has flown**

- The YF-12 flew above Mach 3 with an axisymmetric inlet that compresses partly outside and partly inside the cowl, a translating spike, bypass doors, and bleed on both spike and cowl. The cowl bleed runs around the engine and feeds the ejector nozzle [albers1976].
- Ejector nozzles with auxiliary air inlets were used on the F-111 and the SR-71 [stitt1990].

**Has run on the ground**

- Axisymmetric mixed-compression inlets for Mach 2.65, 3, 3.5 and 5.3, each with a moving spike or cowl [smeltzer1972, sorensen1968a, syberg1975, latham1972].
- A wrap-around ramjet duct fed by the same inlet as a shut-off turbojet, at Mach 3.5 [syberg1975].
- Inlet mode transition at Mach 4: one large over-under inlet moved its flow from the turbine duct to the high speed duct without unstart. The programme logged 651 dynamic runs, but the recovery figures were withheld [foster2012].
- A 75 mm high variable rectangular intake at Mach 5.1 [kojima2004, kojima2005].
- Plug, ejector and expansion-ramp nozzles, static and transonic, some up to Mach 2.7 [stitt1990, capone1992, deere1999].
- A full-scale movable two-dimensional nozzle behind a J85 turbojet, in an altitude chamber, without afterburning [straight1983].

**Stayed on paper, as far as these sources show**

- A complete nacelle going from take-off to Mach 5 with one variable inlet and one variable nozzle. The Lewis Mach 5 over-under system was designed for it, but the sources cover only the ramjet inlet at one-third scale [coltrin1987, weir1989]. The Mach 5 over-under nozzle and the separate turbojet and ramjet nacelle were only calculated [lam1995, weidner1979].
- Test phases three and four of the large inlet, with closed-loop control and a running turbine engine, were still future work in the reports read [saunders2012].

<img src="../images/a12-inlet-spike.jpg" width="560" alt="Side view of the pointed movable spike at the front of an engine nacelle">

*Movable inlet spike of a Lockheed A-12, a museum aircraft of the same family as the YF-12. Photo: [Jorge Láscar](https://commons.wikimedia.org/wiki/File:Movable_nose_cone_of_the_Pratt_%26_Whitney_J58_engine_-_Lockheed_A-12_(7181717374).jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

## 2. Figures: inlets

| Inlet | Mach | Recovery | Bleed, % of capture | Kind and conditions | Source |
|---|---|---|---|---|---|
| Axisymmetric, moving spike, 388 mm | 2.65 | 91 to 94.5 % | 4 to 9 | measured | smeltzer1972 |
| Axisymmetric, moving cowl, 508 mm | 3.0 | 86 %, then about 90 % after changes | 13, then 11 | measured, distortion about 10 % | sorensen1968a |
| Same, short diffuser with vortex generators | 3.0 | about 91 % | 11 | measured, distortion 6 to 7 % | sorensen1968a |
| Axisymmetric, moving spike, 497 mm | 3.5 | 85.8 % peak; 83.7 % with 5 % margin | 13.4 | measured, distortion 2.8 % at peak | syberg1975 |
| Axisymmetric, moving spike, 508 mm | 3.5 | 84.5 to 89.5 % | 14 to 21 | measured | smeltzer1970 |
| Axisymmetric, moving spike, 254 mm | 5.3 | 58 % mean, 77 % best, **at the throat** | 22 | measured | latham1972 |
| Same | 5.3 | 53 % (22 % bleed), 46 % (11 % bleed) | 22 and 11 | **estimated** by the authors with 5 % diffuser loss | latham1972 |
| Rectangular, three ramps, 75 mm high | 5.1 | 18 %, and 9.9 raised to 21.7 % | 12.9 for the 18 % | measured | kojima2004, kojima2005 |
| YF-12 | subsonic to about 3 | 97 % down to about 76 % | about 8 at Mach 2.8 | flight, nominal | albers1976 |

**The sources disagree near Mach 5.** The standard curve gives 51 %, the 254 mm axisymmetric inlet about 46 to 53 % (estimated at the engine face), and the small Japanese rectangular inlet 21.7 % (measured). Likely reasons: the rectangular inlet had its terminal shock at a throat Mach number of 2.61 instead of about 1.25, flow separated between its ramps, and side seals leaked [kojima2004, kojima2005]. Small size probably adds to it (our reading). For a first engine cycle, run both 0.50 and 0.22.

Other measured limits:

- Unstart angle of attack: 0.5° at peak recovery, up to 3.8° when recovery is given up [sorensen1968a]; at Mach 5.3, a margin of 1.5° costs under 0.5 % of recovery and 3° costs 5.3 % [latham1972].
- The YF-12 inlet unstarts for a 10 % airflow change, and 20 % with throat stability valves [albers1976].
- A controlled unstart and restart took 1.46 s in the tunnel, limited by the speed of the spike actuator [beheim1968].
- Closing a single spike bleed compartment cost 6.6 points of recovery at Mach 3.5; real bleed flow came out about 20 % under prediction [syberg1975].

## 3. Figures: nozzles

NPR is nozzle total pressure over ambient pressure. Efficiency is thrust minus external drag over ideal thrust, measured on 216 mm models, accuracy about ±0.5 point [stitt1990].

| Nozzle | Take-off | Mach 0.9 | Mach 1.2 | Mach 2.7 |
|---|---|---|---|---|
| Variable-flap ejector | 0.955 | 0.856 | about 0.945 | 0.975 (NPR 26) |
| Auxiliary-inlet ejector | about 0.98 | about 0.87 (NPR 3.27) | about 0.945 | about 0.97 |
| 10° plug, sliding shroud, iris primary | above 0.965 | 0.918 (NPR 3.25) | above 0.965 | 0.985 (design NPR 26.3) |

The weak point of every type is high subsonic and transonic flight, where the nozzle is too open for the small pressure ratio. Flow then separates or the boattail drags. Later variants reached 0.917 to 0.933 at Mach 0.9 [stitt1990]. For a 340 t Mach 2.7 study aircraft, one point of cruise thrust coefficient was worth about 4 540 kg of take-off mass (calculated) [stitt1990]. The two-dimensional J85 nozzle reached a gross thrust coefficient of 0.985 above NPR 4, but only after removing seal leakage and cooling losses from the measurement [straight1983].

Expansion-ramp nozzles use the rear of the vehicle as one wall:

- 37 models tested at Mach 0.60 to 1.20, NPR 1.5 to 12. Convergent versions are good static but much worse than convergent-divergent ones above Mach 0.6. Steep boattails add drag above Mach 0.8 [capone1992].
- On a hypersonic airbreathing model at Mach 0.7 to 1.2 the ramp is always over-expanded and the pitching moment changes strongly [huebner2004, engblom2003]. The whole vehicle must trim it.
- For an over-under turbojet and ramjet nozzle at Mach 1.2, axial thrust was only 0.72 to 0.84 of ideal, depending on the method (calculated), because the ramp sits below ambient pressure. Turning the ramjet cowl up by 8.4° gained about 0.04 and added a large down force [lam1995].
- Sliding the throat along the ramp changes the expansion ratio; design NPR of 9, 42 and 102 were built, tested static up to NPR 13. [deere1999].

<img src="../images/j58-afterburner.jpg" width="640" alt="Jet engine on a ground stand at night, with a long blue exhaust that shows a row of bright shock cells">

*J58 in full afterburner on the ground, 1997. The regular bright cells come from an exhaust whose pressure does not match the air around it. Photo: [NASA/Tony Landis](https://images.nasa.gov/details/EC97-44007-01), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/). Cropped.*

## 4. First sizing

**Recovery, standard curve** [glenn_inlet], for 1 < M ≤ 5, used as a target and not as a promise:

`pt2/pt0 = ηi · (1 − 0.075 · (M0 − 1)^1.35)`, and `ηi` alone below Mach 1.

**Mass flow** [glenn_massflow]:

`ṁ = A · pt/√Tt · √(γ/R) · M · [1 + (γ−1)/2 · M²]^(−(γ+1)/(2(γ−1)))`

**Capture area.** `Ac = (ṁ_engine + ṁ_bleed + ṁ_bypass + ṁ_cooling) / (ρ0 · V0 · φ)`, where φ is the captured fraction of the full stream tube (1 when the shock sits on the lip). Size it at the top Mach number, then check transonic: one Mach 3 inlet could swallow only 40.5 % of its capture stream tube at Mach 1.0 [sorensen1968a].

**Which inlet type.** External compression alone is usual up to about Mach 2 and possible to 2.5, but at Mach 2.5 its cowl drag was eight times that of a mixed-compression inlet (reported) [beheim1968]. Above that, part of the compression must be internal, and the inlet can unstart.

**Throat area.** With `f(M) = A/A*` from the mass flow equation:

`At/Ac = (1 − b) · f(Mth) / ( f(M0) · σth )`

b is the bleed taken before the throat, σth the recovery from free stream to throat, Mth the throat Mach number. Both tested axisymmetric designs use Mth of about 1.25.

**Starting limit.** A normal shock in front of the cowl is swallowed if the internal contraction stays below the Kantrowitz value; compute it with the local Mach number at the cowl lip, not with the flight Mach number [flock2019]:

`K = f(M) · (pt2/pt1)normal shock`, with the shock relations of [glenn_normal]

Real inlets often start above K. Flock and Gülhan fitted an optimistic limit to published tests: `K / (1.5 − 0.5·K)`, within 2 % of their full method [flock2019]. Do not use it close to Mach 1.

Values calculated here, γ = 1.4:

| Mach | Isentropic maximum contraction | Kantrowitz K | Optimistic start limit | Recovery of one normal shock | Standard curve |
|---|---|---|---|---|---|
| 2 | 1.69 | 1.22 | 1.36 | 0.721 | 0.925 |
| 3 | 4.23 | 1.39 | 1.73 | 0.328 | 0.809 |
| 3.5 | 6.79 | 1.45 | 1.86 | 0.213 | 0.742 |
| 4 | 10.7 | 1.49 | 1.97 | 0.139 | 0.669 |
| 5 | 25.0 | 1.54 | 2.12 | 0.062 | 0.513 |

Reading: no fixed geometry both starts and performs at Mach 5. The throat must open to start and close to cruise. In the Mach 3.5 inlet, overall capture-to-throat ratio goes from 2.36 with the spike forward to 6.27 at design. At Mach 5.3 it was started near 1.4 and run at 13.8 to 18.2 [latham1972].

**Nozzle throat and exit.** `A8 = ṁ8 · √Tt8 / (Cd · pt8 · Γ)` with `Γ = √(γ/R) · ((γ+1)/2)^(−(γ+1)/(2(γ−1)))`. Gross thrust is `Fg = ṁ9·V9 + (p9 − p0)·A9`; net thrust subtracts `ṁ0·V0`. Above NPR of about 2 a divergent part pays [stitt1990].

Ideal full expansion, calculated here with γ = 1.3:

| NPR | 3 | 5 | 10 | 26 | 50 | 100 | 200 |
|---|---|---|---|---|---|---|---|
| Exit Mach | 1.39 | 1.73 | 2.16 | 2.73 | 3.13 | 3.55 | 4.00 |
| A9/A8 | 1.12 | 1.40 | 2.08 | 3.82 | 5.96 | 9.68 | 15.9 |

With the standard recovery and a further 10 % pressure loss (assumed), the ramjet has an NPR of about 27 at Mach 3, 91 at Mach 4 and 244 at Mach 5 (calculated). The Mach 5 vehicle study quotes a range of 2 to 300 [lam1995]. The ideal area ratio therefore grows from about 1.1 at take-off to about 18 at Mach 5. None of the round flap nozzles read here covers that range, hence the interest in ramps and plugs. Full expansion is not needed: the last half of a full-length Mach 5 ramjet nozzle brings only a slight gain (calculated) [vahl1980].

**Airflow guide**, at 50 kPa of dynamic pressure, standard atmosphere (calculated): 113 kg/s per m² of capture at Mach 3, 84 at Mach 4, 67 at Mach 5. Total temperature is about 607, 918 and 1 330 K with constant specific heats; the real value at Mach 5 is somewhat lower.

**Isolator.** Length s over which the pressure rise spreads, from tests in round ducts at Mach 1.5 to 2.7 [smart_isolators]:

`s · (M² − 1) · Reθ^0.25 / √(D · θ) = 50 · (Δp/p) + 170 · (Δp/p)²`

D is the duct diameter, θ the momentum thickness of the incoming boundary layer, Reθ the Reynolds number on θ. Example with assumed values: M = 2, Δp/p = 2.5, θ/D = 0.005, Reθ = 10 000 gives 2.8 diameters. For rectangular ducts the duct height replaces D [hoeger2012]; the Reynolds exponent of that version is unclear in the scan.

## 5. Hard points and how others dealt with them

**Unstart.** Three layers of defence: a throat Mach margin, bleed just behind each shock reflection [cubbison1968], and self-acting relief valves behind the porous throat for fast disturbances [cole1975, mitchell1974]. The TechLand inlet also places a bleed region opposite the cowl lip to soften the unstart [sanders2008].

**Bleed in compartments.** A single plenum lets air leave at high pressure and re-enter at low pressure. The Lewis Mach 5 inlet and the Mach 5.3 inlet both showed it; separate compartments cure it [weir1989, latham1972]. Typical hole fields have about 40 % porosity. Bleed of 11 to 22 % of capture at Mach 5 is a large drag.

**Corners of rectangular inlets.** Shocks from the ramps sweep the sidewall boundary layer into the corners. In the Lewis Mach 5 inlet, bleed was 0.5 % on the ramp and 8.8 % on sidewalls and cowl, and the computation asked for 17 % to hold the normal shock [weir1989].

**Layout of the two engines.** For Mach 5, a nacelle with the ramjet under a separate turbojet came out about 25 % shorter than one with a ramjet wrapped around the turbojet, with 38 % less hot surface at cruise, but with more moving parts (calculated) [weidner1979]. It stops being practical when the turbojet inlet gets close to the ramjet inlet in size. Running the turbojet to Mach 3 instead of 2 needs 60 % more turbojet inlet area in that study, so the transition Mach number drives the whole nacelle.

**Mode transition.** Sequence planned for the Lewis system: turbojet alone up to about Mach 1 with cold flow in the ramjet, ramjet lit near Mach 1, turbojet slowed from Mach 2.5 and closed near Mach 3, ramjet alone to Mach 5 [coltrin1987]. In the over-under inlet, closing the turbine duct is done by rotating its cowl, about 11° [sanders2008].

**Shock on the cowl lip.** When the bow shock hits the lip, a narrow jet can form. Peak heat flux and pressure reached up to about ten times the undisturbed stagnation level on a 76 mm cylinder at Mach 6.3 to 8 (measured) [wieting1987]. Test rigs went to about 91 MW/m² at a leading edge [melis1990]. Hydrogen-cooled copper alloy and tungsten lips stay within limits in calculation, TD nickel does not [gladden1990]. Sweep helps: at Mach 14 the local peak was more than ten times the undisturbed value on an unswept edge, and 2.5 times at 45° of sweep (measured) [hiers1967]. For Mach 5, keep the shock slightly outside the lip and accept some spill, or sweep the lip (our proposal).

**Hot nozzle walls.** A plug nozzle on a J85 with afterburner, gas at 1 866 K, kept its wall at 1 089 K with 3.5 % of the primary air as film (measured). A full size study needed 2.5 % at full afterburner and 0.5 % at cruise (calculated) [stitt1990]. The Japanese engine cools a rectangular nozzle with its hydrogen: 230 kW removed by 60 g/s, wall under 1 150 K (design values for a Mach 2 flight test) [sato2008].

**Moving seals.** Rope seals are good to about 1 089 K, and 1 228 K with a better fibre. Silicon nitride wafers on springs reach 1 478 K and leak about one third as much (measured) [demange2007]. Earlier work designed for 690 kPa, gaps of 0.8 to 3.8 mm and sliding at 25 mm/s [steinetz1992a]. On the J85 nozzle, simple sheet metal leaf seals leaked far more than planned, mostly around the thrust reverser doors [straight1983].

**Plug stability.** A plug held from one end can shake itself when the flow over-expands, at low NPR or with the jet off. Its support stiffness must be checked in a tunnel [beheim1968].

**Actuation.** One large actuator pair moved all ramps of the Lewis inlet through links [coltrin1987, weir1989]. Linking ramps two and three so that their air loads cancel cuts the force [kojima2005, sato2008]. A spike needs one axial actuator and has no corner to seal, which favours it for a first model.

## 6. Parts worth modelling first

### 6.1 First inlet: Boeing Mach 3.5 [syberg1975]

Why: the contours are published from the spike tip to the end of the cowl diffuser, it was tested from Mach 0.6 to 3.5, its spike travel is known, and it was tried with a ramjet duct around the turbojet.

Reference radius RL = 248.615 mm (lip diameter 497.23 mm). Multiply every value by RL. X starts at the spike tip, spike in design position.

Spike, X/RL : R/RL. Straight 10° cone from 0 : 0 to 4.0 : 0.70532, then
4.1 : 0.7228, 4.2 : 0.7387, 4.3 : 0.7512, 4.4 : 0.759, 4.5 : 0.7625, 4.55 : 0.763, 4.6 : 0.7625, 4.65 : 0.7611, 4.7 : 0.7585, 4.8 : 0.7504, 4.9 : 0.7391, 5.1 : 0.7120, 5.3 : 0.6829, 5.5 : 0.6525, 5.6 : 0.6362, 5.7 : 0.618, 5.8 : 0.5973, 5.9 : 0.5744, 6.0 : 0.5467, 6.1 : 0.5093, 6.2 : 0.4564, 6.28 : 0.4. Then a support tube of radius 0.4 RL (constant radius assumed).

Cowl inner wall, X/RL : R/RL.
2.86 : 1.0 (lip, 1° slope), 3.1 : 1.00419, 3.2 : 1.0054, 3.4 : 1.0051, 3.6 : 0.99996, 3.8 : 0.9882, 4.0 : 0.9681, 4.1 : 0.954, 4.2 : 0.9364, 4.25 : 0.9261, 4.3 : 0.9154, 4.4 : 0.8949, 4.5 : 0.8768, 4.55 : 0.8695, 4.6 : 0.864, 4.65 : 0.86, 4.7 : 0.8572, 4.8 : 0.8533, 4.9 : 0.8511, 5.0 : 0.8502, 5.1 to 5.6 : 0.85, 5.8 : 0.8574, 5.9 : 0.8646, 6.0 : 0.8735, 6.1 : 0.8839, 6.2 : 0.8946, 6.3 : 0.9050, 6.4 : 0.9145, 6.5 : 0.9227, 6.6 : 0.9299, 6.7 : 0.9368, 6.8 : 0.9435, 6.9 : 0.95.

Spike travel forward: 0 to 1.50 RL (372.9 mm), the last value for flight below Mach 1.6. Engine face rakes at X/RL = 7.95.

| Check (calculated from the coordinates) | Ours | Published |
|---|---|---|
| Throat over lip area, spike 1.50 RL forward | 0.4235 | 0.4239 |
| Duct area over lip area at X/RL = 6.9 | 0.7425 | 0.744 |
| Cone shock angle at Mach 3.5, against the line from tip to lip | 19.36° | 19.27° (from the coordinates) |

Design position: throat at X/RL = 4.70, gap 24.5 mm, throat 15.95 % of the lip area (calculated).

Ramjet variant: the annular exit around the turbojet was reduced from 0.744 to 0.324 of the lip area with no significant performance change at Mach 3.5; it chokes below about Mach 2.5 [syberg1975].

Cowl bleed holes, as far as the scan can be read:

| X/RL of the rows | Holes per row | Diameter | Angle |
|---|---|---|---|
| 3.835 and 3.845 | 1 160 | 0.66 mm | 20° |
| 4.167 to 4.365 | 680 | 1.02 mm | 20° |
| 4.505 to 4.595 | 720 | 0.91 mm | 20° |
| 4.665 to 4.760 | 880 | 0.76 mm | 90° |

All four zones come out at a pitch of two hole diameters around the wall (calculated), which supports the reading. The spike has twelve bleed compartments whose hole table could not be read safely.

Not given: outer cowl shape, lip thickness, struts. These must be designed and marked as ours.

### 6.2 First nozzle: over-under expansion ramp for Mach 5 [lam1995]

Turbojet above, ramjet below, one common ramp. Values converted from feet to mm, x : y, two-dimensional section, total width 4 572 mm for four engines (1 143 mm each). Flap positions are those of Mach 1.2.

Turbojet upper wall, then ramp: 991 : 1189 (throat), 1322 : 1235, 1651 : 1295 (ramp starts), 1995 : 1457, 2297 : 1589, 2633 : 1726, 2968 : 1848, 3188 : 1925, 3450 : 2016, 3764 : 2119, 4137 : 2230, 4421 : 2310, 4737 : 2395, 5085 : 2484, 5468 : 2575, 5887 : 2669, 6342 : 2764, 6833 : 2859, 7092 : 2906, 7636 : 2999, 8213 : 3089, 8513 : 3133, 8820 : 3175, 9133 : 3217, 9452 : 3256, 10107 : 3331, 10777 : 3399, 11116 : 3431, 11457 : 3460, 11799 : 3488.

Flap between the two streams, upper face: 991 : 927, 1651 : 889, 1804 : 866, with straight lines between.

Flap, lower face (ramjet upper wall): -101 : 493 (throat), 17 : 536, 134 : 576, 247 : 613, 357 : 646, 461 : 674, 558 : 706, 648 : 732, 732 : 752, 807 : 764, 991 : 791, 1156 : 814, 1322 : 831, 1487 : 843, 1651 : 854, 1804 : 863.

Ramjet cowl: flat at y = 0 (deduced: the published throat height equals the y value of the upper wall).

| Check (calculated from the coordinates) | Ours | Published |
|---|---|---|
| Turbojet throat height | 261.5 mm | 10.3 in = 261.6 mm |
| Ramjet throat height | 492.9 mm | 19.4 in = 492.8 mm |
| Turbojet internal area ratio | 1.914 | 1.92 |
| Ramjet internal area ratio | 1.752 | 1.75 |
| End of ramp | 11 799 mm | 465 in = 11 811 mm |

The point 461 : 674 looks about 3 mm low against its neighbours; smooth it. The published overall area ratio of 15 at Mach 5, if taken on the height at the ramp end, means a ramjet throat of about 233 mm (calculated): it must close by half between Mach 1.2 and Mach 5. Walls, hinges, actuators and cooling are not given.

### 6.3 Mach 5 end of the range: NASA Mach 5.3 inlet [latham1972]

Lip radius R = 127 mm. It shows the top of our speed range: in design position the throat gap is only 3.0 mm on a 254 mm inlet (calculated), so tolerance and thermal growth decide everything.

Spike, x/R : r/R. Straight 10° cone to 2.5 : 0.4408, then 2.7 : 0.4774, 2.9 : 0.5166, 3.1 : 0.5588, 3.3 : 0.6040, 3.5 : 0.6512, 3.7 : 0.7014, 3.9 : 0.7542, 4.1 : 0.8098, 4.23 : 0.8480, straight to 4.485 : 0.9230, 4.55 : 0.9406, 4.6 : 0.9524, 4.65 : 0.9596, 4.665 : 0.9604, 4.7 : 0.9602, 4.735 : 0.9588 (throat), 4.75 : 0.9574, 5.0 : 0.9216.

Cowl, distance from lip over R : r/R. 0 : 1.0, straight to 0.17 : 1.0090, 0.24 : 1.0124, 0.32 : 1.0156, 0.4 : 1.0184, 0.5 : 1.0208, 0.6 : 1.0226, 0.72 : 1.0232, 0.77 : 1.0222, 0.82 : 1.0188, 0.87 : 1.0132, 0.935 : 1.0030, straight to 1.01 : 0.9888, 1.04 : 0.9838, 1.055 : 0.9822, straight to 1.32 : 0.9636.

With the lip at x/R = 3.68 these points give a contraction of 22.02; the report states 22 as the theoretical maximum. There is no subsonic diffuser and no afterbody in the report.

### 6.4 Over-under two-dimensional inlet [sanders2008, weidner1979]

Closest to a turbojet and ramjet nacelle. Lengths are divided by the Mach 7 cowl height Hc.

- High speed duct: ramps at 6.5°, 12.5° and 19.5°, starting at x/Hc = 0, 2.365 and 3.390; cowl lip at x/Hc 4.295, y/Hc 1.0.
- Turbine duct: ramps at 6.5° and 12.5°, cowl lip at x/Hc 3.330, y/Hc 0.765; second ramp 9.96° at Mach 3 and flat at take-off.
- Tested large model: 837 mm high, 305 mm wide, about 9.1 m long.

The calculated Mach numbers along the ramps were reproduced here exactly (5.84, 5.06, 4.34). The report holds full coordinate tables, worth a second pass. For a Mach 5 limit the third ramp must be redone. For that, [weidner1979] gives a Mach 5 layout to start from: 14° of external and 32° of internal turning, capture-to-throat ratio of 12 at cruise and 3.9 at Mach 3, ramjet burner face at 0.4 of the ramjet cowl area, turbojet inlet area about half of the ramjet one (all calculated or assumed, no test).

### 6.5 Other nozzles

- **Plug**, for a round nacelle: 10° half-angle cone, sliding cylindrical shroud extended by 0.618 diameter in supersonic flight, iris primary giving 40 % throat change [stitt1990]. Best measured at Mach 2.7. Exact model dimensions are in drawings that the scanned text does not carry.
- **Movable two-dimensional nozzle with real hardware** [straight1983]: constant flow width 536.7 mm, throat area 568 to 1 290 cm² (throat height 106 to 240 mm, calculated), area ratio 1.2 to 2.3, length 2.44 m with afterburner, walls 1.0 to 3.3 mm mostly in Hastelloy X, hydraulic actuators at 6.2 MPa, cooling air about 13 % of nozzle flow. Useful for hinges, panels and seals.
- **Small rectangular pair** [sato2008]: intake front 230 × 75 mm, throat height from 37.5 mm static to 6.0 mm at Mach 6, recovery 82 % at Mach 2 and 21 % at Mach 5, with a single-ramp plug nozzle.

### 6.6 Which set to choose

The parts above do not belong to one nacelle. Two coherent sets are possible: a **round** one (6.1 with a plug nozzle and a ramjet duct wrapped around the turbojet), quicker to model and better tested up to Mach 3.5; and an **over-under** one (6.4 with 6.2), closer to a Mach 5 vehicle but mostly calculated. Our proposal: 6.1 first, then 6.2, then decide.

## 7. Still missing

- Measured engine-face recovery near Mach 5 at useful size. The large tests withheld it or stopped at the throat.
- Nozzle efficiency above Mach 2.7, measured with the same accounting of external drag. The Mach 5 nozzles here are calculated only.
- Recovery and distortion during mode transition (withheld) [foster2012].
- A readable stagnation heating formula for the lip: [nagel1960] holds one, but the scan garbles it. Internal loads on ramps and flaps, needed for actuators, are not given either.
- Original drawings of the plug nozzle and of the Mach 3.5 bleed holes: read the PDF pages when the NASA server is reachable.
- Masses of moving inlets and nozzles. None of the sources read gives one.
