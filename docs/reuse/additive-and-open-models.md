# Additive manufacturing and open 3D models

Sources: `sources/reuse-additive-and-open-models.tsv`.

Each figure is marked: **(m)** measured in a published test, **(a)** announced by the maker or agency, **(c)** calculated here, **(s)** assumed.

**Angles.** Build angles for powder bed fusion (L-PBF) are counted from the build plate. The published limit for powder deposition (LP-DED) is counted from the vertical. 30° from the vertical is 60° from the plate.

## 1. In short

- Print the parts with internal channels or many welds: chamber, injector, pump casing, valve body, small heat exchangers. Printed chambers, nozzles and pumps have been fired; a booster valve body has flown.
- Do not print tank barrels, bearing seats, sealing faces, threads, fasteners or large smooth panels.
- No open model found is a flight-grade chamber, turbopump or cryogenic valve with a licence we can use. Those parts must be **created**. Open models help to check a machine, supply standard parts and test our calculations.
- The strength on a data sheet comes from thick, machined bars. Thin walls and raw surfaces give less.

## 2. Limits to draw by

### L-PBF, for parts up to about 400 mm

| Feature | Value to draw | Basis |
|---|---|---|
| Build volume | 250 × 250 × 325 mm on one common machine; 400 mm frequent, up to 600 mm | (a) A27, A03 |
| Pressure wall | 0.8 mm or more: NASA counts a wall under 8 melt-pool widths as a risk, and one width is at least the 0.1 mm spot (c). Only a hot copper wall may go thinner | A01, A27 |
| Process limit for walls | 0.3 to 0.4 mm (a); single-track record in Inconel 718 0.107 ± 0.010 mm (m) | A11, A15, A23 |
| Round channel | 1.0 mm or more. At 0.5 mm, horizontal channels are unreliable and partly blocked (m) | A04 |
| Channel shape | round above 45° from the plate; droplet, point up, below | A04 |
| Correction | a 1.00 mm channel comes out 0.99 at 90°, 0.95 at 45°, 0.82 at 22.5°, 0.81 flat (m). Draw 1.01 at 90° and 1.05 at 45° (c) | A04 |
| Overhang | 45° without support; raw surface poor under 40° | A25 |
| Flat overhang, bridge | 0.5 mm, 2 mm | (a) A25 |
| Horizontal round hole | 8 mm at most, otherwise teardrop | (a) A25, A26 |
| Powder exits | 2 per cavity at least; straight channel length up to 200 diameters, so 200 mm for 1 mm (c) | A26, A06 |
| Fillet | a quarter of the wall at least | (a) A26 |
| Accuracy | ±0.04 to 0.06 mm on small parts, ±0.2 % on large ones, so ±0.6 mm on 300 mm (c) | (a) A12 |
| Raw roughness in a channel | Ra about 35 µm at 45°, 50 µm at 22.5° (m) | A04 |
| Machining stock | 0.5 to 1 mm on every functional face (s) | to confirm with the shop |
| Build speed, one laser | 4.2 mm³/s in Inconel 718, so 0.12 kg/h; a 10 kg part takes about 81 h of exposure (c) | (a) A11 |

Makers claim flatter overhangs (20°, even 0°) with special settings (A25). Do not draw to them before a trial on the chosen machine.

### LP-DED, for nozzles and large channel walls

| Feature | Value to draw | Basis |
|---|---|---|
| Wall | 1.0 mm drawn gives 1.05 to 1.17 mm (m) | A03 |
| Square channel | 2.54 mm or more (m) | A03 |
| Wall lean | 30° from the vertical; 45° possible, with a risk of crash | A03 |
| Channel area | 1 to 2.7 % smaller than drawn (m): scale the model | A03 |
| Polishing stock in channels | 0.07 mm per side at least; 0.21 mm gave 36 % more area (m) | A05 |
| Size reached | 1.52 m diameter × 1.78 m high, in 90 days (m) | A03 |

### Other processes

| Process | Limits | Use here |
|---|---|---|
| Arc wire | smallest feature about 2 mm, strong waviness, largest stock (A02). One-piece tank 1 m × 1.1 m, 5 mm wall, burst at up to 1.7 MPa (a, A29), about 170 MPa of hoop stress if taken as a cylinder (c) | large blanks, always machined |
| Binder jetting | shrinks up to 20 %; wall 0.75 mm, hole 0.75 mm, slot 0.5 mm; wall at most 25 mm; ideal part 150 × 100 × 50 mm (a, A28) | small parts in series, not class A |
| Electron beam powder bed | C-103 in one piece (A19) | radiative nozzle, thruster |

## 3. Alloys

Room temperature unless noted. YS: yield. UTS: ultimate. El.: elongation.

| Alloy, state | YS / UTS / El. | Other | Source |
|---|---|---|---|
| GRCop-42, HIP 954 °C, 103 MPa, 3 h | 195 MPa / 360 MPa / 33 % (a) | about 329 W/m·K at 27 °C and 297 at 700 °C, from a measured fit | A08, A09 |
| Inconel 718, heat treated, vertical | 1145 / 1375 / 17 % (a) | at 649 °C: 970 / 1170 / 16 % (a). Creep life 463 h at 650 °C, 650 MPa, annealed (m) | A11, A12, A17 |
| Inconel 625, 870 °C 1 h, vertical | 640 / 890 / 49 % (a) | rupture in 231 h or 132 h, by direction, at 816 °C, 131 MPa | A13 |
| Haynes 282, 900 °C | 220 to 300 / 240 to 330 / 22 to 34 % (m) | creep life 30 to 130 h at 120 MPa, wrought about 100 h | A18 |
| Ti-6Al-4V, 800 °C 2 h, vertical | 965 / 1075 / 14 % (a) | 4.41 g/cm³ | A15 |
| A6061-RAM2, modified T6, horizontal | 260 / 295 / 16 % (a) | 162 W/m·K, wall from 0.3 mm | A16 |
| C-103, electron beam, HIP | 281 / 372 / 27 % (m) | L-PBF version about 150 MPa UTS at 1400 °C | A19, A20 |

Three corrections matter more than the table:

1. **Thin copper walls are weaker.** Going from 2.0 to 0.7 mm costs GRCop-42 more than 20 % of yield and ultimate strength (m, A35, abstract only). With raw surfaces, elongation fell to 6 to 8 % instead of 20 to 30 % (m, A10).
2. **Fatigue depends on pores.** At 600 °C and 10⁷ cycles, wrought 718 held 550 MPa. HIPed prints that started at 3.5 % porosity held 530 MPa; prints that started more porous fell to 165 MPa (m, A21). HIP does not rescue a bad build. For thin copper walls in low-cycle fatigue, surface finish changed the life very little (m, A22, abstract only).
3. **No infinite life.** NASA does not grant printed metal an endurance limit (A01). In creep, printed 718 and 282 come close to wrought but break with less stretch (m, A17).

<img src="../images/printed-thrust-chamber.png" width="240" alt="Metal thrust chamber with copper-coloured flanges at both ends and a narrow throat near the bottom">

*Printed thrust chamber made of two metals, before its firing tests, NASA Marshall, 2021. Photo: [NASA](https://www.nasa.gov/centers-and-facilities/marshall/nasa-additively-manufactured-rocket-engine-hardware-passes-cold-spray-hot-fire-tests/), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 4. What NASA requires of a printed flight part (A01)

- Class A if failure is catastrophic, C if negligible, B in between. Classes A and B: no printed threads, no printed fasteners.
- To count as lightly loaded: margins of 0.3 on ultimate and 0.2 on yield, cyclic stress up to 80 % of the fatigue limit on finished surfaces and 60 % on raw ones, no cyclic plastic strain, 20 lives in crack growth, no creep.
- Inspection of the full surface and volume for A and B, proof test for both, HIP for A, B1 and B2.
- 6 tensile bars per build for A and B, 2 for C.
- An unplanned stop of the machine is a nonconformance.

For CAD: put the build direction, witness bars, proof-test ports, clamping faces and inspection path **in the model** from the start.

## 5. System by system

| System and function | Existing design, maker | State | Key figures | Size | Source | Verdict |
|---|---|---|---|---|---|---|
| Combustion chamber, burns the propellants | GRCop-42 L-PBF chamber, NASA | fired | 51 starts, 1 000 s on one unit (a, extract) | 260 mm tall example, printed in 45 h (a) | A36, A08 | **Adapt** |
| Same, upper stage | RL10E-1 copper chamber, L3Harris | delivered 2024; flight not confirmed | 98 % fewer parts (a) | not given | A38 | look only |
| Cooled nozzle, expands the gas | NASA HR-1 LP-DED channel nozzles, NASA | fired | 8.9 to 156 kN; 290 starts, 9 164 s over six nozzles (m) | up to 1.52 × 1.78 m built | A03 | **Adapt** |
| Light nozzle | RAMFIRE, aluminium 6061-RAM2, NASA and Elementum 3D | fired | 22 starts, 579 s, above 5.7 MPa (a) | not given | A34 | adapt, second choice |
| Nozzle extension | carbon composite on a printed chamber (LLAMA), NASA | fired | 25 or more firings per series (a) | not given | A33 | **Adapt** |
| Injector head, mixes the propellants | one-piece Inconel 718 head, ArianeGroup | not stated as flown | 248 parts to 1, 122 elements, cost −50 % (a) | not given | A39 | **Create**, same idea |
| Turbopump, raises the pressure | hydrogen, then methane pump, NASA | fired | 45 % fewer parts; over 90 000 rpm, 75.7 L/s and 1.5 MW on hydrogen; 36 000 rpm, 37.9 L/s and 447 kW on methane (a) | not given | A31, A32 | **Create** |
| Fuel nozzle tip of a turbojet | LEAP nozzle tip, GE | in production | 100 000 shipped by 2021, 18 or 19 per engine (a) | not given | A14 | **Create**, same route |
| Oxygen valve body | Merlin 1D main valve, SpaceX | flown January 2014 | 2 days instead of months for a casting (a, secondary source) | not given | A43 | **Create**, same route |
| Pogo accumulator, damps feed-line oscillation | RS-25 part, NASA | fired 2017 | over 100 welds removed, cost −35 %, time −80 % (a) | not given | A30 | **Adapt** |
| Heat exchanger | MOXIE, nickel, one piece, JPL | flown, on Mars | 6 units instead of two-part welded ones, HIP above 1 000 °C (a) | palm size | A44 | **Adapt** |
| Brackets and light shells | PIXL titanium shell, JPL | flown | 3 to 4 times lighter (a); secondary structure | not given | A44 | **Adapt** |
| Tank barrel | flow-formed cylinder with built-in stiffeners, NASA, ESA, MT Aerospace | ten made | cost up to −50 %, mass −10 % (a, projection); 48 stiffeners up to 25 mm tall | 3 m diameter | A47, A45 | **Adapt**, do not print |

Whole engines follow (a): 70 % of the mass of Prometheus (A40), 85 % of Terran 1 (A42), and the pump, preburner, chamber and valve housings of the 733 kN Archimedes, which targets 20 launches per engine (A41).

One NASA component went from 18 months and $310 000 by the usual route to 5 months and $125 000 once the printed route was mature (a, A37, extract). Not every part gains: about 70 % of a printed part's cost can lie before and after the build (A02).

## 6. What to change on the "adapt" parts

**Chamber.** Draw the wall for heat first. With an assumed flux of 50 MW/m², a 1 mm GRCop-42 wall takes a drop of 157 K and about 233 MPa of thermal stress, above its 195 MPa yield. At 0.7 mm the stress is 163 MPa, but the thin-wall loss of section 3 leaves only about 156 MPa of yield, less when hot. So at this flux the wall is past its elastic limit, and no strength data was found under 0.7 mm: lower the flux with a cooling film, or design for a counted number of cycles. Inconel 718, at 24 W/m·K (A24), would need a drop of 1 450 K at 0.7 mm and is excluded there (c; E 115 GPa from A10, expansion 17.3 × 10⁻⁶/K from A09, wall heated on one face and kept flat). Print the chamber upright, channels near vertical.

**Cooling channels that must run flat.** Use the droplet shape. At 22.5° it gives 0.999 mm instead of 0.820 mm for 1 mm drawn (m, A04): 48 % more area and about 63 % less pressure drop at equal flow (c, drop taken as 1/D⁵).

**Large nozzle.** Move from brazed tubes to LP-DED channels. Raw roughness can add 70 % or more to the pressure drop, and 20 to 30 % to the heat load (A03). Plan chemical polishing and draw channels smaller to suit: it raised the discharge coefficient by up to 121 % (m, A05).

**Small internal channels.** Abrasive flow cut Ra by 92 to 95 % in 8 mm channels but damaged 2 mm ones (m, A24). Keep 2 mm channels short and straight.

**Pogo accumulator, heat exchanger, brackets.** Keep the one-piece idea, resize for our flow and loads, add powder exits. Expected gain: fewer welds, less time, and less mass for lightly loaded shells only.

**Nozzle extension.** Change the area ratio and the joint to the metal nozzle. Gain: mass, not quantified by the source.

**Tank barrel.** Start from the 3 m flow-formed design, change diameter and stiffener pitch to our loads. Gain: no lengthwise weld.

## 7. What these parts need from the others

- **Interfaces:** machined flanges, seal grooves, bearing seats and threads, with stock and three datum faces that stay on the part until the last operation.
- **Cooling:** a filter upstream, finer than a third of the smallest channel (s), and a manifold that can be flushed both ways.
- **Access:** a powder exit at the low point of each channel, a borescope port, a proof-test port.
- **Inspection:** tomography is limited by thickness. In a 50 × 50 × 25 mm Inconel block at 44 µm voxel, defects under 0.3 mm were not seen (m, A07). Crack-growth analysis should start above that size. Split large parts into pieces that can be scanned, or rely on proof test.
- **Plant:** argon, vacuum furnace, and a HIP vessel whose bore can limit part size (A01). The parts need no power.

## 8. What is often forgotten, and has caused failures

1. **Trapped powder.** The usual methods removed only 60 to 80 % of it, and neither weighing nor tomography saw less than about 1 mm³, enough to block a 1 mm channel (m, A06). Remove it before any heat treatment.
2. **Machine stops and bad powder.** One NASA copper chamber was lost to degraded material and to witness lines left by interruptions, while its sister ran 51 starts (A36, extract).
3. **Oxygen.** Particle impact can ignite metal. A printed alloy must be tested again even if the wrought one is accepted, and HIP changed flammability in early tests (A46).
4. **Supports inside closed cavities**, which nobody can remove.
5. **Roughness left out of the pressure budget.**
6. **HIP shrinkage and distortion** with no stock left to machine.
7. **Data from another machine.** Properties belong to one machine, one powder and one setting.

## 9. Where machining, forming or composites stay better

| Part | Better route | Why |
|---|---|---|
| Tank barrels, long stiffened skins | flow forming, machining, friction stir welding | 3 m parts exist; printing is slow and rough |
| Impeller and compressor blades | five-axis milling or forging, unless the wheel is closed | smooth surface and fatigue; a raw print is too rough (s, no test found) |
| Shafts, bearings, seals, fasteners | wrought and ground | printed fasteners barred in classes A and B |
| Nozzle extension | carbon composite | fired on LLAMA, light |
| Turbine shrouds | ceramic composite | one third of the mass of metal (a, A14) |

## 10. Open 3D models

Licences are as stated on the page. No model was downloaded, so dimensions were not checked.

| Model | Format | Licence | Real dimensions, built or fired | Verdict |
|---|---|---|---|---|
| NIST test artifact (M01) | STEP, STL, AMF, drawing | public domain | yes, built and measured by NIST | **use as is** to accept a machine |
| FreeCAD-library (M03) | about 2 900 STEP, native | CC BY 3.0, credit each author | standard parts, not certified | **use as is** after checking the standard |
| Mojave Sphinx (M02) | 34 STEP, drawings, guide | GPL v3 or later: published derived work must be free too | yes; 1.11 kN, 39 firings on one vehicle, 19 of them flights | look only, unless we accept GPL |
| Purdue Turbopump (M06) | 75 STEP, native CAD | none stated | project dimensions, tests not stated | look only, ask permission |
| PSAS engine and pintle (M07) | SolidWorks, Parasolid | none stated | printed 2.2 kN engine, no firing reported | look only |
| OSREngines (M08) | STL only | CC BY-SA 4.0 | fired below its 222 N; channels came out badly | look only, a good lesson |
| NASA 3D Resources (M04) | STL, GLB, no STEP | free, no copyright; no NASA logo | none | pictures only |
| Merlin look-alike (M11) | 1 STEP | MIT | none | picture only |
| NASA Common Research Model (M12) | IGES, STEP | none stated | yes, wind tunnel reference | check our flow method |
| pyskyfire (M05), turboRocket (M09) | Python | MIT; GPL-2.0 | no CAD | calculation check |

**No licence means no right to reuse**, even if the files are public. McMaster-Carr forbids passing on its models inside our drawings and making parts from them (M10). GrabCAD models need the author's explicit permission for business use (M13). Safest: our own fastener and fitting library, drawn from the standards.

## 11. First parts to model in CATIA

1. **NIST artifact**, redrawn from its public drawing: 17 mm tall, about 101 000 mm³, 4 mm pins and holes, 1 mm steps, ramp of 1 mm over 25 mm, fine features from 2 down to 0.25 mm. About 6.7 h of exposure in Inconel 718 (c).
2. **Channel coupon**, L-PBF: 1 mm round and droplet channels at 0, 22.5, 45 and 90°, to repeat the DLR test.
3. **LP-DED panel**: 1 mm walls, 2.54 mm square channels, lean of 0, 15 and 30° from the vertical, low-point powder exits.
4. **Chamber section** in GRCop-42: hot wall as a parameter from 0.6 to 1.0 mm, channels of 1 mm or more, 250 mm tall at most, flanges with stock.
5. **Nozzle wall** inside 1.52 × 1.78 m, built from the panel of step 3.
6. **Stiffened barrel**: 3 m diameter, 48 stiffeners, 25 mm tall.

Parts 4 to 6 wait for thrust, pressure and tank loads.

## 12. What is missing

- NASA's report server did not answer: A36 and A37 rest on search extracts. A20, A22 and A35 were seen as abstracts only.
- GRCop-42 strength when hot, and its cycles to failure by strain range. A22 holds them but is not open. They decide the number of flights.
- Any test of a printed chamber or pump over hundreds of flights. The best found is 207 starts on one 8.9 kN nozzle (m, A03).
- Dimensions of every flown part above: makers do not publish them.
- Tensile strength of printed 6061-RAM2 at cryogenic temperature, and of Haynes 282 between 650 and 850 °C.
- Trials on the machine we would use. Until then, section 2 is a starting point, not a guarantee.
