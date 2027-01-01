# Rocket engines: from thin air to orbit

Source ids refer to `sources/rocket-engines.tsv`. Every key figure is marked **M** (measured), **C** (calculated by the source), **R** (requirement or design target), **S** (stated by the maker without saying how), or **H** (calculated here from the source's figures). Imperial units were converted here.

## 1. Short answer

- Only one large hydrogen engine has a long public record of reuse: the Space Shuttle Main Engine (SSME, now RS-25). It works, but high pressure and hot turbines made it expensive to turn around. Falcon 9 boosters, with kerosene gas generator engines, have flown far more often (up to 37 flights, press figure, `bgr26` in `mission-and-architecture.tsv`), but no engine life data are public.
- The gentlest cycle for a machine that flies often is the **expander**: fuel warmed in the chamber wall drives the turbine, with no combustion upstream of it. RL10 and Vinci use it; LE-9 shows that the bleed version reaches 1,471 kN.
- **Oxygen/hydrogen, expander cycle, 6 to 10 MPa, in a cluster** is our choice for a stage that lights its rockets at high altitude: the orbiter, in both vehicle options of `mission-and-architecture.md`.
- **Contrary opinion:** DLR leaves expanders out for reusable *first* stages, judging them too limited in pressure and demanding large tanks (RE44). For an all-rocket booster lifting off from the ground, compare first with a gas generator or staged combustion engine whose turbines stay below 800 K.
- Oxygen/methane is the alternative when tank volume matters more than specific impulse, but public life data are thin.
- The SSME chamber liner, the RL10A-3-3A and a Rocketdyne 66.7 kN study are described well enough to be modelled in 3D today.

## 2. Cycles: what flew, what only ran, what stayed on paper

| Cycle | Example | Status | Turbine gas | Meaning for reuse |
|---|---|---|---|---|
| Closed expander | RL10 (RE02, RE12), Vinci (RE23, RE55, RE62), M10 with methane (RE43) | RL10 and Vinci flown, M10 in development | warm fuel, pressure ratio about 1.4 (RE02) | mild turbine; thrust limited by the heat picked up in the wall |
| Expander bleed | LE-9 (RE15, RE56), LUMEN with natural gas (RE21, RE22) | LE-9 flown, LUMEN on the ground | hydrogen at 443 K (C, RE15) | mild turbine, high thrust; some fuel is dumped |
| Split expander | Advanced Expander Test Bed (RE20) | design report | hydrogen at 493 K (C) | more pressure from the same heat |
| Gas generator | J-2, H-1, F-1 (RE09, RE11), J-2X (RE18), Vulcain 2.1 (RE23), Prometheus (RE42) | flown, except J-2X and Prometheus (ground) | combustion gas, 922 K (H-1) to 1,116 K (F-1) (RE11) | simple, high thrust; hot turbine, soot with kerosene |
| Staged combustion | RS-25 (RE03, RE16) | flown and reused | preburner gas, 739 K oxygen side, 983 K fuel side (RE44) | best performance; highest pressures, hardest life |
| Full-flow staged combustion | Integrated Powerhead Demonstrator (RE39), SLME (RE45) | ground test at 100 % power, 1,112 kN class; SLME on paper | two preburners, 740–780 K (C, RE45) | cool turbines and no critical shaft seal; two preburners to master |
| Electric pump | small launchers (RE40, RE58) | flown at small size | none | no turbine; 1.25 to 2.5 kW/kg for the whole drive (assumed, RE58), so only for small thrust |

## 3. Published performance

Thrust and specific impulse are in vacuum unless noted. T/W is thrust over engine weight.

| Engine | Propellants, cycle | Thrust kN | Pc MPa | Mixture ratio | Isp s | Area ratio | Mass kg | T/W | Kind | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| RS-25 at 109 % | O2/H2 staged combustion | 2,279; 1,859 sea level | 20.6 | 6.03 | 452.3 | 69 | 3,526 | 66 | S | RE16 |
| SLME | O2/H2 full flow | 2,200; 1,943 sea level | 16.0 | 6.0 | 436.9 | 33 | 3,218 | 70 | C, paper | RE45 |
| LE-9 | O2/H2 expander bleed | 1,471 | 10.0 | 5.9 | 425 | – | 2,400 | 62 (H) | C, before first flight | RE15 |
| Vulcain 2.1 | O2/H2 gas generator | 1,371 | – | – | – | – | – | – | S | RE23 |
| J-2X | O2/H2 gas generator | 1,308 | – | 5.5 | 448 minimum | – | 2,511 | 53 (H) | R | RE18 |
| Vinci | O2/H2 expander | 180 | – | – | 464 | – | – | – | S; Isp from an extract | RE23, RE57 |
| RL10A-4 | O2/H2 expander | 92.5 | 3.99 | 5.5 | 449 | 84 | – | 57 | S | RE12 |
| RL10A-3-3A | O2/H2 expander | 73.4 | 3.28 | 5.0 | 444.4 | 61 | 138 | 54 | S | RE12 |
| Rocketdyne study | O2/H2 expander | 66.7 | 10.6 | 6.0 | 480.8 | 625 | 215 | 32 (H) | C, never built | RE04 |
| Prometheus | O2/CH4 gas generator | 1,000 class | 10 | 3.5 | – | – | – | – | R | RE42 |
| M10 | O2/CH4 expander | 98 | – | 3.4 | 362 minimum | – | – | – | S, extract | RE61 |
| LUMEN | O2/natural gas expander bleed | 25 class | 6.0 | 3.4 | – | – | – | – | R; 4 to 6 MPa run | RE21, RE22 |
| F-1 | O2/kerosene gas generator | 7,775; 6,770 sea level | 6.8 | 2.27 | 304.1 | – | 8,444 | 94 | S | RE60 |
| Shuttle OMS engine | N2O4/MMH, pressure-fed | 26.7 | 0.86 | 1.65 | 314 | 55 | 135 | 20 (H) | S | RE13 |

**Where sources disagree**

- RL10A-3-3A: 444.4 s from the maker (RE12), 440.3 s in NASA's model at mixture ratio 5.26 (RE02). The model includes losses; use 440 s.
- RS-25 at sea level: 1,859 kN (RE16) or 1,852 kN (RE32, extract). Mass: 3,526 kg (RE16) or 3,514 kg (RE03), different builds.
- OMS engine: 314 s in the table and 315 s in the text of one paper (RE13).

No official pressure, mass and Isp were found for BE-4 or Raptor. DLR quotes a calculated 351.5 s for Raptor (C, RE44).

## 4. What the SSME teaches about reuse

- Certified life: 55 flights or 27,000 s (R), against 10 starts and 3,600 s for an expendable engine (RE17). Programme total: 3,171 starts and 1,095,677 s (M, RE03).
- At first the fuel turbine was inspected every second flight and its blades replaced after 8 (RE17).
- What wore out: turbine blades, oxygen pump ball bearings, welds and the chamber liner (RE03).
- What cured it: single-crystal blades, silicon nitride balls, castings that removed 293 welds from one pump, and a **larger throat** (about 12 % more area). At 109 % thrust the new chamber works as gently as the old one at 104 % (RE03).
- Work between flights fell by 57 %, yet engines were still removed after every flight for most of the programme (RE03).

**The liner does not simply fatigue, it thins.** At each firing the copper between channel and flame creeps and gets thinner until it splits; this takes only 30 to 50 % of the plain fatigue life. Rocketdyne calculated 290 to 445 cycles at nominal conditions, but no chamber had been tested beyond 80 to 100, and one cracked near the throat after 21 tests and 9,000 s (M). Going from 390 to 540 narrower channels would double the life (C). All from RE41.

**Lesson:** life was bought by *lowering* pressure and temperature. Start there instead of ending there. DLR now designs reusable turbines for about 750 K (RE44).

The RL10 confirms it from the other side. One build ran 223 firings and 4.0 h (M, RE12), although qualified for only 20 firings. Its limits are the rubbing pump seals and chamber fatigue, worst during **start** (RE12). Vinci passed 140 tests and 14 h in qualification (M, RE55). A shuttle that flies often is limited by its number of starts more than by burn time.

<img src="../images/shuttle-main-engine-install.jpg" width="360" alt="A main engine on a yellow lift truck being put into the tail of the orbiter Endeavour">

*A main engine going back into Endeavour, January 2007: work repeated between flights. Photo: [NASA/George Shelton](https://images.nasa.gov/details/KSC-07PD-0133), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 5. Propellants for frequent reuse

| | Hydrogen | Methane | Kerosene (RP-1) |
|---|---|---|---|
| Vacuum Isp, same method, gas generator, 12 MPa, ε = 30 (C, RE44) | 415 s | 328 s | 317 s |
| Same, staged combustion, 16 MPa, ε = 33 (C, RE44) | 436.5 s | 349 s | 334.3 s |
| Mixture ratio | 5 to 6 | 3.0 to 3.8 (RE21) | 2.25 to 2.7 (RE44, RE60) |
| L* | 0.76–1.02 m liquid, 0.56–0.71 m gas (RE01) | no value found | 1.02–1.27 m (RE01) |
| Coolant-side wall limit | none from coking; keep gas below Mach 0.3 (RE05) | 772 K (RE50) or 978 K (RE51) | 561 K (RE51), 577 K (RE50) or 728 K (RE05) |
| Soot in turbine | none | avoided according to ESA (RE24) | yes |
| Tanks | very large, 20 K | compact, near oxygen temperature | compact, ambient |
| Public reuse record | SSME, RL10 | ground tests only | Falcon 9 flights, no engine data |

**The coking limits disagree.** The low values hold without sulfur in the fuel; sulfur also attacks copper (RE50). NASA's copper tubes with a refined kerosene did collect carbon between 728 and 839 K, mostly in the first 30 minutes (M, RE49). Use 560 K for kerosene and 770 K for methane until tested. The methane case on copper was still open in 1984 (RE52). Cooling with oxygen avoids the question: chambers ran at 8.6 MPa even with artificial cracks, though the throat melted for an unexplained reason (M, RE50).

**Methane expanders need care.** A 15 kN regenerative chamber picked up less heat than predicted in an early campaign, and its combustion efficiency fell from about 1.0 to 0.94 with cold methane at high flow (M, RE54). An expander lives on that heat.

ESA prefers methane for Prometheus because it needs less extreme cold, leaks less, and avoids soot (RE24).

## 6. Equations for a first sizing

SI units, one-dimensional steady flow. Valid for first sizing only.

**Throat.** `At = F / (Cf · Pc)`; `ṁ = F / (g0 · Isp) = Pc · At / c*`.
Check on RL10A-3-3A (H): ṁ = 16.95 kg/s, c* = 2,385 m/s, Pc = 3.32 MPa give 121.6 cm²; the real throat is 123.7 cm². The ratio 0.983 is close to the published discharge coefficient, 0.975 (RE02).

**Thrust coefficient.** `Cf = sqrt( 2γ²/(γ−1) · (2/(γ+1))^((γ+1)/(γ−1)) · (1−(pe/Pc)^((γ−1)/γ)) ) + (pe−pa)/Pc · ε`.
For ε = 61 and γ = 1.2 (assumed) the ideal value is 1.92; the RL10 reaches 1.78, that is 93 % (H).

**Chamber volume.** `Vc = L* · At`. Contraction ratio 1.3–2.5 for large pump-fed engines, 2–5 for small pressure-fed ones (RE01); SSME has 2.96 (RE41), RL10 4.3 (H).

**Throat shape.** Convergent half angle about 20°, upstream radius 1.5 Rt, downstream 0.382 Rt (RE01). Upstream never below 0.6 Rt; 1.0 Rt is the best compromise (RE06).

**Nozzle length.** `Ln = K · [ Rt(√ε − 1) + 0.382 Rt (1/cos15° − 1) ] / tan15°`, K = 0.8 for the usual bell. Worked example: ε = 14, start angle 27.4°, exit angle 9.8° (C, RE01).

**Pump power.** `P = ṁ · Δp / (ρ · η)`. Efficiency 0.60–0.85 for large pumps (RE01), 0.56–0.64 for the small RL10 pumps (RE02). Above about 20 MPa, use enthalpy for hydrogen. Check on RS-25 (H): 73.1 kg/s at 43.3 MPa and 71 kg/m³ gives 44.5 MW hydraulic, against 53.0 MW at the shaft (RE16).

**Pressure ladder.** Fuel pump discharge over chamber pressure: 1.6 for the J-2 gas generator, 2.5 for RL10 (RE09), 1.9 for LE-9, 3.0 for the Rocketdyne study, 2.1 for RS-25 (H).

**Turbine.** `P = ṁ · cp · Tin · η · (1 − π^(−(γ−1)/γ))`. In an expander, Tin is fixed by the wall: 443 K (RE15), 486 K (RE04), 493 K (RE20).

**Pump size.** Specific speed `Ns = N√Q / H^0.75` between 450 and 2,100 in US units (rpm, gpm, ft); about 30 km of head per hydrogen stage at most; keep 20 % between running and critical speed (RE08).

**Bearings.** Bore (mm) × speed (rpm): 2.05 million in service, 3.0 million on test, for ball bearings in liquid hydrogen (M, RE10).

**Wall heat flux.** `q = h (Taw − Tw)` with the Bartz equation:
`h = 0.026/Dt^0.2 · (μ^0.2 cp / Pr^0.6) · (Pc/c*)^0.8 · (Dt/Rc)^0.1 · (At/A)^0.9 · σ` (RE01).
Unreliable near the injector (RE05). Check at the SSME throat: 137 MW/m² (H, **assumed** gas properties) against 163 MW/m² (M on smaller chambers, scaled by Pc^0.8, RE41). Add 20 % margin. RL10 gives about 28 MW/m² (H). The peak sits slightly upstream: 31 mm on the SSME.

| Peak heat flux | Wall type advised in 1972 (RE05) |
|---|---|
| below 20 MW/m² | simple milled channels |
| 16 to 41 MW/m² | tubes |
| above 41 MW/m² | advanced milled channels |

**Life of the wall.** Strain range about `α·ΔT` to `2α·ΔT` between hot wall and cold jacket. Allowable strain `2Fty/E + ½·e·N^(−1/2)`, with N = **four times** the firings wanted (RE05). This rule ignores thinning: divide the result by 2 to 3 for copper (H, from RE41). Halving the pressure cuts heat flux by about 43 % (H).

## 7. Printed copper chambers

| NASA result | Kind | Source |
|---|---|---|
| More than 30 printed GRCop chambers: 1,015 starts, 41,033 s by 2022 | M | RE47 |
| One printed chamber: 296 starts, more than 10,600 s | M | RE47 |
| 5.3 kN O2/H2 liner: 23 starts, 2,365 s | M | RE46 |
| Deposited JBK-75 nozzle with integral channels: 114 starts, 4,170 s | M, extract | RE28 |
| Composite jacket over a printed liner: 18 tests up to 8.5 MPa | M, extract | RE27 |
| One GRCop-42 chamber broke in two after 9 starts and 83 s | M | RE48 |

The failure matters as much as the records: the print had been interrupted, pores gathered at the restart line, and hot pressing did not close them. A chamber from the same plate survived 51 tests (RE48).

Drawing rules (RE46): no overhang beyond 45° from vertical, openings to remove powder, channels drawn oversize. DLR adds that rough printed channels pick up more heat and lose more pressure, so its printed chamber is shorter than the machined one (RE22). Do not reuse the same channels for both processes.

<img src="../images/printed-chamber-hot-fire.jpg" width="600" alt="Rocket chamber firing on a test stand with a bright flame">

*Firing test of a chamber with a printed copper liner and a nickel alloy jacket, NASA Marshall, 2018. Photo: [NASA/MSFC/David Olive](https://www.nasa.gov/centers/marshall/news/nasa-advances-additive-manufacturing-for-rocket-propulsion.html), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 8. Restart and orbital manoeuvring

- **Main engine restart.** RL10 starts by itself in about 2 s from the heat stored in its jacket (RE02). Vinci allows four ignitions in one mission (S, RE23), or five on another ESA page (RE55); it lit three times in flight on 6 March 2025, once after a 37 min coast (M, RE62). J-2X had to restart after 2 h to 5 days in orbit (R, RE18).
- **Ignition.** Oxygen/methane has a narrower ignition range and a slower flame than oxygen/hydrogen. LUMEN carries laser and torch igniters, sized for four ignitions (RE21).
- **Orbital manoeuvring.** The Shuttle's two pressure-fed N2O4/MMH engines were simple and storable but toxic, a handicap for quick turnaround. A pump-fed version was predicted at 334 s, 2.4 MPa and ε = 155 (C, RE13). NASA aimed at 355 s with a 24.5 kN oxygen/methane engine; ignition and 98 % combustion efficiency were shown, not the Isp (RE53).
- **Liner material decides life.** At that higher pressure a 304L steel liner would fall from 125 to 25 cycles; nickel 201 would exceed 500 (C, RE13).
- RL10 has been throttled to 2 % (M, RE12): one engine family could do both ascent and orbital work, with a complex control.

## 9. Hard points and known answers

| Hard point | What others did |
|---|---|
| Liner thinning and cracks | larger throat, more and narrower channels, softer start (RE03, RE12, RE41) |
| Pump bearings | silicon nitride balls (RE03); hydrostatic bearings, no contact (RE39) |
| Turbine blade cracks | warm fuel instead of combustion gas (RE02, RE15); gas below 800 K (RE44) |
| Expander thrust limit | longer chamber: 508 mm instead of 254 mm brought about 40 % more heat (C, RE04); bleed (RE15) |
| Hydrogen and oxygen on one shaft | separate shafts; full flow removes the critical seal (RE39) |
| Ice in cooling tubes | careful prechill; it bent tubes on RL10 and J-2 (RE05) |
| Welds that cannot be inspected | castings and printed parts (RE03, RE27) |

## 10. Parts to model first

**A. SSME main chamber liner, 1983 baseline (RE41).** 390 rectangular channels in copper alloy NARloy-Z, nickel outer shell. x is measured from the throat, positive towards the nozzle.

| x mm | Area ratio | Gas Ø mm (H) | Rib mm | Channel width mm | Channel depth mm | Hot wall mm |
|---|---|---|---|---|---|---|
| −355.6 | 2.962 | 451 | 2.068 | 1.575 | 6.350 | 0.889 |
| −304.8 | 2.962 | 451 | 2.068 | 1.575 | 2.489 | 0.889 |
| −152.4 | 2.085 | 378 | 1.844 | 1.217 | 2.619 | 0.889 |
| −76.2 | 1.369 | 307 | 1.463 | 1.016 | 2.139 | 0.711 |
| −30.5 | 1.055 | 269 | 1.161 | 1.016 | 2.558 | 0.711 |
| 0 | 1.000 | 262 | 1.105 | 1.016 | 2.870 | 0.711 |
| 25.4 | 1.103 | 275 | 1.209 | 1.016 | 4.318 | 0.711 |
| 50.8 | 1.426 | 313 | 1.516 | 1.016 | 4.953 | 0.889 |
| 101.6 | 2.182 | 387 | 1.554 | 1.575 | 5.100 | 0.889 |
| 247.1 | 5.000 | 586 | 3.155 | 1.575 | 6.096 | 0.889 |

The throat diameter is ours: 390 × (rib + width) gives a 263 mm circle, and the same sum matches the area ratios at both ends.

**B. RL10A-3-3A (RE02), flown**

| Part | Dimensions |
|---|---|
| Chamber | throat Ø 125.5 mm, chamber Ø 260.6 mm, exit Ø about 980 mm (H) |
| Cooling jacket | 180 short and 180 long steel tubes, pass and a half |
| Injector | Ø 262 mm, 216 coaxial elements (RE07) |
| Fuel pump | two impellers Ø 179.6 mm, exit blade height 5.84 and 5.59 mm, 31,537 rpm |
| Oxygen pump | impeller Ø 106.7 mm, blade height 6.38 mm, 12,615 rpm, gear driven |
| Turbine | mean Ø 150 mm |

**Trap:** RE02 calls 2.47 in and 5.13 in *diameters*. Its own throat area (19.19 in²) shows that they are **radii**. The values above are corrected.

**C. Rocketdyne 66.7 kN expander (RE04), closest to our need, never built**

| Part | Dimensions |
|---|---|
| Chamber | throat Ø 62.1 mm, inlet Ø 121.9 mm, length 508 mm |
| Channels | 90; width 1.02 mm at the throat, 1.52 mm elsewhere; rib at least 1.02 mm |
| Walls | hot wall 0.64 to 0.89 mm copper alloy, outer wall 1.52 mm nickel |
| Nozzle | fixed to ε = 225, sliding extension to ε = 625, exit Ø 1,553 mm |
| Coaxial element | oxygen tube 3.18/2.36 mm, fuel sleeve bore 4.13 mm, recess 2.36 mm |

**D. Shuttle orbital manoeuvring chamber (RE14), tested.** 180 channels 1.19 mm wide; depth 3.30 / 1.78 / 3.81 mm along the chamber; ribs 2.44 / 1.45 / 5.23 mm; hot wall 1.02 mm steel; nickel outer wall 3.18 mm; cooled length 285 mm.

Order proposed: liner A (complete table, known heat flux), chamber and injector C, impeller B, nozzle C.

## 11. Still missing

- Official pressure, mass and Isp of the large methane engines, and flights per engine.
- L* for methane, and its coking limit on copper.
- Mass, chamber pressure and area ratio of Vinci and Vulcain 2.1 from an official document.
- Impeller blade angles and complete turbopump sections.
- Life of a printed chamber at full size and full pressure: NASA's long records are on small chambers.
- NASA's own server never answered; its reports were read through public mirror copies, and five printing papers only as extracts.
