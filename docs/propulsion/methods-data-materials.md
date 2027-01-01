# Methods, data and materials: how to calculate and check the engine ourselves

Source ids refer to `sources/methods-data-materials.tsv`. Key figures are marked **measured**, **calculated** (by the source, or *here* when we did the sum) or **assumed**. Nothing in the chain has been run yet.

## 1. Short answer

Free tools and free property data (D01, D03, T11) cover the whole path from the trajectory to the stress in a cooled wall. Every link has at least one published case to check our model. Three things are missing: a turbojet component map in numbers with test data of the same engine, measured thrust through the change from turbojet to ramjet, and a European safety factor written for reusable launchers.

## 2. The calculation chain

Do not start a link before the previous one has passed. The acceptance limits are **assumed**, a little wider than the test uncertainty when it is known.

| # | Link | Tool | Validation case | Reference | Accept if |
|---|---|---|---|---|---|
| 1 | Atmosphere, trajectory | US Standard Atmosphere (D01) in Dymos (T04) | Climb example T05; two-stage-to-orbit case of V02; Saturn V flight (V01) | calculated; calculated; **measured** | 325.3 s found again within 1 %; insertion speed within 1 % |
| 2 | Gas and combustion | CEA (T01); Cantera (T10) for reaction time | NASA examples 3 and 8 (T01, E01) | calculated | within 0.05 % |
| 3 | Turbojet cycle | pyCycle (T02) in OpenMDAO (T06) | J57 in an altitude chamber (V22); J85-21 at sea level (V27) | **measured** | thrust and airflow within 2 %, consumption within 3 % |
| 4 | Compressor, turbine | SU2 (T07) or OpenFOAM (T09) | Rotor 37 and its stage (V07, V08) | **measured** | pressure ratio within 2 %, efficiency within 2 points |
| 5 | Ramjet | One-dimensional model with CEA | Mach 1.6-2.1 in flight (V12); Mach 2.0, 2.9 and 3.0 on the ground (V10, V13, V26); Mach 5-7 (V14) | **measured** | thrust coefficient within 10 % |
| 6 | Rocket cycle | CEA and CoolProp (T11) in OpenMDAO | RL10A-3-3A (V15, V16) | **measured** and calculated | within 4 %, as the published model |
| 7 | Nozzle flow | SU2 or OpenFOAM | Two-dimensional nozzle (V18) | **measured** | thrust ratio within 1 % above pressure ratio 2 |
| 8 | Heat flux to the wall | Bartz equation (E03), then CFD | Single-element chamber (V19); conical nozzle (V17); turbine vane (V09) | **measured** | 20 % with Bartz, 10 % with CFD |
| 9 | Temperature, stress and life of the 3D part | CalculiX (T15) or code_aster (T16) | 22 cooled cylinders cycled to failure (V20) | **measured** | life within a factor of 2 |

Link 1 gives Mach, altitude and thrust needed; links 3, 5 and 6 send back thrust and fuel tables, and the loop runs again. Links 7 to 9 give CATIA the shape, wall thickness and number of flights.

For link 3, start with the J85-21: dry, one shaft, compressor efficiency printed. Then the J57, which adds thrust and altitude. pyCycle brings generic maps as number tables, to be scaled (T02). The maps of a real engine, the J85-13, are free but only as plots (V28); so are its nozzle tests (V04). Ready CFD cases for inlets and supersonic hydrogen flames are in V21.

## 3. The tools: what they can and cannot do

| Tool | Licence | Turbojet | Ramjet | Rocket | Cannot do |
|---|---|---|---|---|---|
| CEA (T01) | Apache-2.0 | burners | combustor | c*, Isp, gas properties | reaction speed, losses, sizes |
| RocketCEA (T12) | GPL-3.0 | no | no | as the older CEA | be built into a closed product |
| Cantera (T10) | BSD | ignition | ignition, flame holding | preburner chemistry | geometry, turbulence |
| pyCycle (T02) | Apache-2.0 | yes, dry and afterburning | possible, no example | no | mass, blade shapes; its maps are generic |
| Dymos (T04) | Apache-2.0 | thrust tables or coupled model | same | same | promise the best optimum |
| CoolProp (T11) | MIT | fuel | fuel | pumps, channels | reacting mixtures |
| SU2 (T07) | LGPL-2.1 | blades | inlet, nozzle | nozzle | supersonic flamelet combustion (low-Mach solver only) |
| OpenFOAM (T09) | GPL v3 | blades, burner | reacting flow | nozzle | run safely without mesh studies |
| OpenVSP (T13) | NOSA 1.3 | outer shape, wetted area, wave drag | same | same | internal flow, stress |
| CalculiX (T15) | GPL-2+ | discs, blades | hot walls | liners | supply material data |
| code_aster (T16) | open source, licence not read | same | same | same | same |

The uses of the CFD and structure tools are our judgement; the pages read say little about limits. The limits of CEA are those of its 1994 theory: ideal gases, one-dimensional flow, adiabatic chamber, isentropic nozzle (E01).

pyCycle agrees with NASA's older NPSS code within 0.03 % (T02). Both sides are **calculated**: this proves the programming, not the physics.

## 4. Reference figures to reproduce

### First run of each tool, calculated

- **CEA, rocket (T01, example 8):** liquid hydrogen and oxygen, mixture ratio 5.55157, 5.33172 MPa: chamber 3 383.8 K, c* 2 332.3 m/s, specific impulse at area ratio 75 of 4 399.1 m/s. The 1990s manual gives 4 399.7 m/s (E01, Part II).
- **CEA, burner (T01, example 3):** hydrocarbon fuel in air at 700 K, air-fuel ratio 17, 1 MPa: 2 390.6 K.
- **pyCycle, simple turbojet (T02):** static, sea level, pressure ratio 13.5, turbine inlet 1 317 K: thrust 52.5 kN, airflow 66.8 kg/s, fuel 1.187 kg/s, compressor exit 660 K.

### Turbojet: J57-19W, inlet 82.7 kPa and 288 K, ram pressure ratio 1.3 (V22), measured

| Quantity | Engine 607594 | Engine 615037 | Uncertainty |
|---|---|---|---|
| Airflow, kg/s | 54.2 | 55.0 | 0.7 % |
| Fuel flow, g/s | 630 | 643 | |
| Gross thrust, kN | 32.3 | 33.2 | |
| Net thrust, kN | 21.3 | 21.9 | 0.9 % |
| Specific fuel consumption, g/(kN·s) | 29.6 | 29.3 | 1.5 % |

The text copy is damaged, so we tested it: gross thrust minus airflow times flight speed (204 m/s) gives 21.2 and 22.0 kN (*calculated here*). At 20.7 kPa the thrust uncertainty grows to 3 %.

### Turbojet: J85-21, dry, 100 % corrected speed, about 101 kPa and 290 K (V27), measured

Pressure ratio 8.30 ± 0.02; compressor efficiency 81.6 ± 0.6 %; corrected airflow 24.05 ± 0.15 kg/s; turbine exit 1 000 ± 4 K; fuel 448 ± 2 g/s. Our heat balance needs 20.0-20.6 MW and the fuel brings 19.3 MW (*calculated here*, with an assumed 43 MJ/kg, no cooling or bleed air): a gap of 4-7 %.

### Compressor: stage 37 (V07)

Design, calculated: 17 188.7 rpm, tip speed 454.1 m/s, 20.19 kg/s, rotor pressure ratio 2.106, stage 2.050. Measured at peak efficiency and 100.4 % speed: 20.74 kg/s, rotor 2.056, stage 2.000, rotor efficiency 0.876. The report gives two rotor blade counts (34 and 36); take the geometry file of V08.

### Ramjet and high-speed turbojet, measured

| Case | Conditions | Result | Source |
|---|---|---|---|
| 0.406 m engine in flight, gasoline | Mach 1.57 → 2.10 | thrust coefficient 0.56 → 0.82; diffuser recovery 0.92 → 0.88; combustion efficiency at most 61 % | V12 |
| 0.711 m combustor, heptane | Mach 2.0, 15.2 km, inlet 394 K | combustion efficiency 0.7-1.0 with uniform fuel, 0.4-0.9 with ring injection | V10 |
| 0.406 m combustor, JP-4 | Mach 2.9, 20.4 km, 590 K, 6.5 kg/s | combustion efficiency peak 92-95 % | V13 |
| 0.508 m engine, JP-3 kerosene | Mach 3.0, 19.4 km, inlet 611 K, fuel-air ratio 0.07 | internal thrust coefficient 0.73; diffuser recovery 0.55; combustion efficiency 0.90 at best, about 0.76 when rich | V26 |
| Pre-cooled turbojet, hydrogen, 1 kg/s class | Mach 4 inlet, 900 K, 0.37 MPa, 20 s | air cooled to 430 K; afterburner 2 000 K; thrust not measured | V24 |
| 0.457 m axisymmetric engine, hydrogen, stoichiometric | Mach 5.1 / 6.0 / 7.25 | internal specific impulse 2 740 / 2 360 / 2 170 s; thrust coefficient 0.910 / 0.735 / 0.570 | V14 |

The V14 values are reduced from measurements with a one-dimensional program, and its Mach 7 runs were colder than real flight. The thrust coefficients of V12, V14 and V26 do not share one definition (V26 already deducts the additive drag): read each before comparing.

### Rocket: RL10A-3-3A, hydrogen-oxygen expander cycle (V15), calculated

Thrust 73.2 kN, chamber pressure 3.28 MPa (nominal), mixture ratio 5.26, specific impulse 440.3 s, flow 16.95 kg/s, area ratio 61, jacket heat 8.43 MW, hydrogen heated by 191 K for 1.67 MPa of pressure loss. Against a test, the related model of V16 reads 3.2 % low on turbine inlet temperature and 0.8 % low on chamber pressure.

**Trap.** A table of V15 calls 2.47 in the throat *diameter*. The report also gives the throat area, 19.19 in² (123.8 cm²), so the diameter is 125.6 mm and 2.47 in is the radius. Read as a diameter, it would give a c* near 600 m/s, which is impossible. With the right area, c* comes out at 2 390-2 430 m/s (*calculated here*), still 3-4 % above the ideal value of CEA at a nearby mixture ratio. Nominal pressure or throat flow coefficient may explain it: settle this before using the case.

<img src="../images/rl10-test-chamber.jpg" width="360" alt="RL10 rocket engine standing in a vacuum test chamber, with its ribbed metal nozzle and many pipes">

*An RL10 in a vacuum test chamber, August 2016. This is a later flight engine for the Centaur stage, not the RL10A-3-3A of the figures above. Photo: [NASA/Dimitri Gerondidakis](https://images.nasa.gov/details/KSC-20160812-PH_DNG01_0078), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

### Ascent: Saturn V, July 1969 (V01), measured

Mach 1 at 66.3 s; maximum dynamic pressure 35.2 kPa at 83.0 s and 13.6 km; first separation at 162.3 s, 66.7 km and 2 774 m/s; stage cutoffs at 161.63, 548.22 and 699.33 s; orbit entry at 709.33 s, 191.1 km and 7 793.1 m/s (space-fixed).

## 5. Equations for a first sizing

| Need | Relation | Valid for |
|---|---|---|
| Ram temperature | T₀ = T (1 + 0.2 M²) | perfect gas; use CEA enthalpies above about Mach 3 (our judgement) |
| Air-breathing thrust | F = (ṁa + ṁf) Ve − ṁa V₀ + (pe − p₀) Ae | steady flow, spilled-air drag not included |
| Rocket thrust | F = C_F p_c A_t ; c* = p_c A_t / ṁ ; Isp = C_F c* / g₀ | ideal values from CEA, then efficiencies |
| Gas-side heat transfer (Bartz, E03 Eq. 4-13) | h = 0.026 D_t^−0.2 (μ^0.2 c_p / Pr^0.6) (p_c / c*)^0.8 (D_t / R)^0.1 (A_t / A)^0.9 σ | turbulent, no film cooling, no radiation; σ corrects for wall temperature and Mach |
| Wall in series (E03 Eq. 4-22) | 1/H = 1/h_gas + t/k + 1/h_coolant | thin wall |
| Drop through the wall | ΔT = q t / k | thin wall |
| Coolant heating (E03 Eq. 4-26) | Q = ṁ c_p ΔT | c_p varies strongly: integrate with CoolProp |
| Margin | MS = allowable / (factor × applied) − 1 ≥ 0 | every failure mode |

Some exponents of the Bartz equation are damaged in our copy of E03; the form above is the usual one, to compare with the scan. It can read low when the gas radiates or oscillates, high when combustion is incomplete or soot covers the wall (E03).

Ram temperature at 216.65 K, between 11 and 20 km (*calculated here*): 607 K at Mach 3, 910 K at Mach 4, 1 300 K at Mach 5, 1 777 K at Mach 6. The test rigs used 900 K for Mach 4 (V24) and 1 667 K for Mach 6 (V14).

Cooled walls (E04): simple milled channels below about 20 MW/m², tubes from 16 to 41, advanced channels above; liquid coolant below 61 m/s, gas below Mach 0.3; kerosene-wetted wall below 728 K; channels narrower than twice their height where the flux is high.

Nozzle (E05): downstream throat radius 0.4 times the throat radius for a bell; separation is likely once exit pressure falls to 0.4 of ambient.

## 6. Factors of safety

| Item | Yield | Ultimate | Source |
|---|---|---|---|
| Rocket engine, metal, mechanical loads | 1.10 | 1.40 | S01 |
| Rocket engine, metal, pressure or rotation | | 1.50 | S01 |
| Rocket engine, composite, plain area / stress raiser or bond | | 1.40 / 2.00 | S01 |
| European launcher, metal | 1.1 | 1.25, or 2.0 without a test | S03 |
| Turbojet, internal pressure | 1.5 (limit) | 2.0 | S02 |
| Turbojet, external and thermal loads | 1.0 (limit) | 1.5 | S02 |

- **Rocket life (S01):** show 4 lives in low-cycle fatigue, 10 in high-cycle fatigue and creep.
- **Turbojet life (S02):** design for twice the low-cycle life with minimum properties; creep strain below 0.2 % and at most half the rupture life; rotors held 5 minutes at 115 % speed; disc burst above 115-122 % speed; early design keeps resonances 10 % away from running speeds.

ECSS excludes reusable launch vehicles (S03). We propose S01 for the rocket, S02 for the turbojet and ramjet, S08 for cracks, S09 for printed parts and S10 to grade each model. This choice is **assumed** until a review confirms it. Still to be read: S05 and the EASA rules for turbine engines (CS-E).

## 7. Materials and their temperature limits

| Material | Use | Limit | Conditions | Source |
|---|---|---|---|---|
| GRCop-84 (Cu-8Cr-4Nb) | rocket liner | about 700 °C | yield 226, ultimate 403 MPa at room temperature, rolled plate, measured | M01 |
| GRCop-42, printed | rocket liner | about 800 °C, less under load | ultimate 195 MPa at 400 °C, 112 at 600 °C, 60 at 800 °C; conductivity 329 W/(m·K) at 25 °C, 297 at 700 °C, ± 4 %, after hot pressing; measured | M02, M14 |
| Ti-6Al-4V, printed | cold structure, first compressor stages | about 300 °C | yield 855-930 MPa at 20 °C, 505-585 MPa at 350 °C, measured | M13 |
| Inconel 718 | cases, discs, pumps | about 650 °C* | rupture in 1 000 h: 896 MPa at 593 °C, 586 at 649 °C, 172 at 760 °C | M05 |
| Haynes 282 | hot cases, ducts | about 870 °C* | rupture in 1 000 h: 552 MPa at 649 °C, 262 at 760 °C, 83 at 871 °C | M04 |
| Yttria-zirconia barrier | vanes, burner, flaps | 1 200 °C at the ceramic | phase change and sintering above; sprayed coating 1.0 → 1.4 W/(m·K) after 20 h at 1 316 °C, measured | M11 |
| SiC/SiC with environmental barrier | flaps, shrouds | about 1 300 °C at the coating | glass forms above; coupons still lasted 1 000 h at 1 316 °C in steam | M11 |
| C/C-SiC | nose, flaps, ramjet walls | no reuse limit found | planned Mach 8-10 flight: panel 1 284 °C, nose above 2 200 °C, calculated | M03, M08 |
| Rigid tiles (HRSI) | windward skin | 1 260 °C for 100 missions | 1 427-1 482 °C once | M07 |
| Blankets (AFRSI) | leeward skin | 816 °C for 100 missions | 982 °C once | M07 |
| Reinforced carbon-carbon | nose, leading edges | 1 482 °C for 100 missions | 1 816 °C once | M07 |

\* Our reading of where rupture stress collapses, not a maker's limit.

**Sources that disagree.** For printed GRCop-42, the extract of M02 gives 258-280 W/(m·K), M14 gives 297-329, and wrought metal reaches 336-351 (M02). Prefer M14: eight vendors, hot-pressed samples, a stated spread. Its fit is k = 329.14 + 0.97 T + 4.17 T² − 39.86 T³, with T in thousands of kelvin, from 25 to 700 °C. The low values may come from parts that were not hot-pressed (to be checked). For the cylinder of V20 (54 MW/m², wall 0.89 mm), k = 340, 318 or 276 means a drop of 141, 151 or 174 K through the wall (*calculated here*).

## 8. What has really run, and what stayed on paper

- **Flown many times:** Shuttle tiles, blankets and carbon-carbon. After 55 flights no thermal ageing was seen; 2-3 % of the tiles hit by debris were replaced (M07).
- **Run on the ground:** printed GRCop chambers (M02), ramjets from Mach 2 to 7 (V10, V13, V14, V26), a small turbojet at Mach 4 conditions for 20 s (V24).
- **Flown a few times:** C/C-SiC heat shields on sounding rockets, about 90 s near Mach 8 (M03).
- **Shown without figures:** a NASA over-under inlet changed from turbojet to ramjet mode smoothly near Mach 4, but the report says its data are withheld (V25).

## 9. Hard points and how others dealt with them

1. **Liner life.** The cylinders of V20 did not burst. The channel wall thinned at each start until it tore. Life ran from 58 to 817 cycles for plain copper, 106 to 944 for half-hard Amzirc, 556 to 688 for NARloy-Z. One copper cylinder kept at 514 K passed 2 044 cycles unbroken. The plotted trend, read from a damaged label and to be checked on the scan, is T (K) ≈ 2 511 N^−0.205. With the factor of 4 on life, 100 flights need 400 cycles and a wall below about 735 K; 250 flights need about 610 K (*calculated here*). Cool the wall first, change the alloy second.
2. **Coupon tests mislead.** They ranked the alloys in another order than the hot cylinders (V20). Check life on a cooled shape.
3. **Ramjet at Mach 2.** Combustion suffers from low pressure and cold air. Uniform injection and flame holders blocking 40-62 % of the area reached peaks of 0.88-1.00 (V10).
4. **Over-expanded nozzle.** Two-dimensional CFD was poor below pressure ratio 2 (V18). Low-speed thrust needs three-dimensional runs or tests.

## 10. Still missing

- A turbojet map in numbers, with tests of the same engine. Scale the generic maps of pyCycle for the first loop, then digitise the J85-13 plots (V28).
- Measured thrust between Mach 3 and 5, and through the mode change.
- Fatigue curves of printed GRCop-42. Papers exist, but we could open only a summary (see M14): hot pressing lengthens life, and inner pores matter more than surface finish. Reuse data for C/C-SiC.
- Statistical allowables: the free handbook stops in 2003 (M10, handbook not read) and its successor is sold.
- Clean tables. The NASA server did not answer, so most NASA texts were read as archive.org text copies. Check every figure on the scan before use. V17 was seen only as an extract.
- The tools: none is installed, so no link is validated yet.

## 11. Parts to model first in CATIA

Each part is a test piece with a known answer.

| Order | Part | Dimensions | Source | Link |
|---|---|---|---|---|
| 1 | Cooled cylinder, copper alloy | bore 66.0 mm; 72 channels 1.69 mm wide, 1.27 mm high; inner wall 0.89 mm; ribs 1.27 mm; length 101.6 or 152.4 mm | V20 | 9 |
| 2 | Two-dimensional nozzle | throat 27.5 × 101.3 mm, exit height 49.4 mm, area ratio 1.797 | V18 | 7 |
| 3 | Conical cooled nozzle, then small chamber | nozzle: throat 45.8 mm, inlet 127.5 mm, exit 75.0 mm, half-angles 30° and 15°; chamber: bore 38.1 mm, length 285.75 mm, throat 8.2 or 8.7 mm | V17, V19 | 8 |
| 4 | Vane C3X, ten radial holes | chord 144.9 mm, axial chord 78.2 mm, height 76.2 mm, pitch 117.7 mm, throat 32.9 mm; hole diameters not found in the text copy | V09 | 8, 9 |
| 5 | Rotor 37 blade | tip diameter 504.6 mm, geometry file | V07, V08 | 4 |
| 6 | Mach 3 ramjet with V-gutter flame holder | engine 508 mm in diameter, 3.66 m long, cowl lip 391 mm, combustor 1.22 m, cones 20.5° then 35.5°, nozzle throat 55 % of the combustor area; gutters of 60°, 25 to 64 mm wide | V26, V10 | 5 |
| 7 | Axisymmetric ramjet envelope | cowl 457 mm, length 2.21 m, coordinates in the report | V14 | 5 |

Derived dimensions in rows 2, 3 and 5 are *calculated here* from the areas, ratios and tip speed of the sources. Part 1 comes first: small, fully dimensioned apart from the outer closeout, and its channels close the circle exactly (72 × 2.96 mm at 67.8 mm diameter). The rocket chamber and the hot ramjet wall both need this feature. Part 2 is the simplest ancestor of the variable nozzle.
