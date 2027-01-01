# Onboard systems: what can be reused

Product tree codes 500 to 900. Ids refer to `sources/reuse-onboard-systems.tsv`. Status of figures: **M** measured, **C** calculated, **A** announced by the maker or operator, **S** assumed. In a table row the letter covers every figure before it.

## 1. In short

- Closest published model: the X-34, small, winged and uncrewed. Its whole fluid system was allocated 443 kg without engine and tanks (C, OB03); the Orbiter's weighed 3683 kg (A, OB02). The X-34 never flew under power.
- Orbiter wiring and connectors weighed 3175 kg of 7764 kg of avionics (A, OB06). Attack the harness before the computers.
- Small parts stopped the fleet more often than large ones: seals, connectors, detents, flow liners, contaminated valves (OB01, OB02).
- Separation rings, batteries, small thrusters, inertial units, transmitters and flight termination units can be bought. Check export rules first: several Moog sheets and the Lightband manual state US control; Exolaunch advertises none.
- To create: leak and fire detection that works in flight, and a satellite dispenser that comes back and is inspected.

<img src="../images/product-tree.svg" width="830" alt="Product tree with ten systems: 100 airframe, 200 thermal protection and control, 300 air-breathing propulsion, 400 rocket propulsion, 500 propellants and fluids, 600 orbital manoeuvring and attitude control, 700 electrical power, 800 avionics and instruments, 900 payload, 1000 ground and production">

*The ten systems of the programme. This page covers 500 to 900. Concept, not a chosen design. Our own diagram, [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt).*

## 2. Propellants and fluids (500)

| Function | Existing design, maker | State | Key figures | Id | Verdict |
|---|---|---|---|---|---|
| Feed line | X-34, NASA and Orbital | ground hardware | oxygen 114 mm, 65.3 kg/s; kerosene 102 mm, 29.9 kg/s (C) | OB03 | adapt |
| Isolation valve | X-34 pneumatic ball valve | ground hardware | 102 mm, one type everywhere (C) | OB03 | adapt |
| Pressurisation | X-34 helium, electronic band control | ground hardware | 4 bottles of 176 L at 345 bar, 34.5 kg; tanks at 3.2 to 4.2 bar (C) | OB03 | adapt |
| Helium vessel | Orbiter composite | flown, reused | 133 L, 660 mm, 33 kg; 490 L, 1024 mm, 123 kg; 310 bar (A) | OB05 | adapt |
| Fill, drain | Orbiter disconnects | flown, reused | 203 mm; 102 mm recirculation (A) | OB05 | adapt |
| Vent, relief | X-34 | ground hardware | 64 mm valve (C) | OB03 | adapt |
| Purge in flight | LASRE nitrogen | flown | 82 kg liquid, 1.13 kg/min for 72 min, oxygen held below 4 % (M) | OB42 | adapt |
| Depletion sensing | Orbiter points | flown, reused | 8 sensors, 2-of-4 vote (A) | OB05 | adapt |
| Slosh control | X-34 compartments, check valves | ground hardware | oxygen 8.6 m³, fuel 5.4 m³ (C) | OB03 | adapt |
| Pogo suppressor | SSME accumulator | flown, reused | 17 L (A) | OB05 | adapt |
| Engine steering | Moog electric, redundant | flown, upper stages | 7.7 kg each, controller 12.2 kg, 8.9 kN, 28 V (A) | OB26 | use as is, small engines |
| Engine steering, large | Moog electric | ground tested | 28 kW, 214 kN at 132 mm/s, 270 V (M) | OB26 | adapt |

**Adapt, and why**

- *Valve closing.* X-34 oxygen moves at about 5.6 m/s (C). Instant closure gives about 58 bar of water hammer; closure in 1 s on a 10 m line, 0.6 bar (C; sound speed 900 m/s and length S). Fix the closing law in the valve itself, as the Orbiter's anti-slam valves did (OB02).
- *Warm helium.* Residual helium varies as 1/T: 350 K instead of 200 K saves 43 % (C). Falcon heats its helium (OB04).
- *Depletion sensing.* The Orbiter kept 318 kg of hydrogen as margin (A, OB05). Combine level probes, burn time and pressure-temperature methods (OB47).
- *Composite vessels.* Fill in steps: the Orbiter kept the gas below 46 °C (OB02).
- *Purge.* Keep oxidiser and fuel in separate volumes with separate purge paths (OB41). A leak is then located by zone, and less gas is carried.
- *Disconnects.* Key every fitting and use different sizes, so that lines cannot be crossed (OB02). Put a valve near each line end: it allows a static leak check (OB41).
- *Slosh, pogo.* Size baffles and accumulators on our own tanks; neither transfers from another vehicle (OB50, OB49).

## 3. Orbital manoeuvring and attitude control (600)

| Function | Existing design, maker | State | Key figures | Id | Verdict |
|---|---|---|---|---|---|
| Orbital engine | Orbiter, Aerojet | flown, reused | 26.7 kN, 313 s, 8.6 bar, 118 kg, 1000 starts, 15 h (A) | OB09 | adapt |
| Large thruster | Orbiter primary | flown, reused | 3.87 kN, 10.5 bar, 20000 starts (A) | OB10 | reference |
| Fine thruster | ArianeGroup 200 N | flown on ATV | 216 N, over 270 s, 1.9 kg with valves (A) | OB22 | use as is, if storable |
| Cold gas block | Moog 50-820 | qualified | 52, 105 and 52 N at 138 bar, 0.43 kg, 98 mm, 6000 cycles (A) | OB23 | use as is |
| Cold gas supply | X-34 nitrogen | ground hardware | 209 L at 345 bar, regulated to 76 bar (C) | OB03 | adapt |
| Oxygen-methane thruster | NASA, Aerojet | ground tested | 22 to 67 N, feed 17 to 34 bar (M) | OB21 | adapt |
| Boil-off thruster | ULA IVF | ground tested | 27 to 54 N, 400 s (A) | OB20 | adapt |
| Storable tank | Orbiter | flown, reused | 1.247 × 2.448 m, 2.55 m³, 113 kg, 17 bar (A) | OB09 | adapt |

**Adapt, and why.** Storable propellants need suited crews, and nitrates in leaking valves grounded Orbiter thrusters (OB01). Thrusters fed from the main tanks remove toxic fluids, separate tanks and heaters (OB21). The price is unsteady thrust: it halved when the liquid partly boiled (A, OB21). Mount lines on the tank wall to keep them cold. For a short mission, cold nitrogen is simpler.

## 4. Electrical power (700)

| Function | Existing design, maker | State | Key figures | Id | Verdict |
|---|---|---|---|---|---|
| Battery, 28 V | EnerSys 8s44p | product | 3.69 kWh, 23 kg, 432 × 257 × 164 mm (A) | OB25 | use as is |
| Battery, actuators | Moog, made for reuse | product | 1.3 kWh, 24.9 kg, 148 to 202 V, 90 A (A) | OB24 | use as is |
| Fuel cell | Orbiter, UTC | flown, reused | 116 kg, 356 × 381 × 1016 mm, 7 kW, peak 12 kW (A) | OB08 | reference |
| Generator on boil-off | ULA IVF | ground tested | 3 kW, 300 V, engine under 50 kg (A) | OB20 | adapt |
| Distribution and valve drive | Airbus MFU, Vega-C | flown | 18 to 20.6 kg, 334 × 360 × 295 mm, 3.3 kW, 28 V and 55 V, loses 100 W (A) | OB11 | adapt |
| Harness | Orbiter | flown, reused | 367 km, 2087 kg of wire (A) | OB01, OB06 | create |
| Bonding | NASA standard | in use | per joint: 2.5 mΩ radio, 0.1 Ω shock, 1 Ω static; lightning under 500 V | OB53 | use as is |
| Lightning | Ares work, NASA | studied | aircraft waveforms, pad masts | OB54 | adapt |

**Adapt, and why**

- *Battery or fuel cell.* At 160 Wh/kg a battery costs 6.25 kg/kWh. A 116 kg fuel cell burning 0.4 kg/kWh breaks even near 20 kWh, reactant tanks excluded (C). A delivery mission of a few hours stays on batteries.
- *Two voltages.* Conductor mass varies as 1/V²: 200 V instead of 28 V divides it by about 50 (C), until wire strength sets the limit. Keep 28 V for avionics. Protect high voltage against arcs (section 9).
- *No hydraulics.* Orbiter hydraulic checks took about 20 h of powered running per flow (A, OB01).
- *Harness.* A European stage carries 200 kg of harness, 400 kg once installed. Flat cables with built-in supports are evaluated at over 30 % less (C, OB27): about 120 kg (C).
- *Power box.* The Vega-C unit has no internal redundancy (OB11): a reusable vehicle needs two, and resettable switches.

## 5. Avionics and instruments (800)

| Function | Existing design, maker | State | Key figures | Id | Verdict |
|---|---|---|---|---|---|
| Redundancy | Falcon, SpaceX | flown, reused | three strings, one fault tolerated (A) | OB04 | adapt |
| Computer box | Moog IAU | product | up to 8.3 kg, 37 W, 250 × 210 × 120 mm (A) | OB33 | adapt |
| Sensor node | X-33, Sanders | built, vehicle never flew | 50 nodes, 40 sensors each, 28 V (A) | OB39 | adapt |
| Network | TTEthernet, Ariane 6 | qualified 2022 | redundant, up to 1 Gbit/s, over 50 units (A) | OB38 | use as is |
| Engine controller | SSME, Honeywell | flown, reused | 95.7 kg, 600 W, 67 inputs, 43 outputs (A) | OB31 | create smaller |
| Flight termination | Honeywell AFTU | product | 0.17 kg, 84 × 56 × 20 mm, 3.5 W (A) | OB28 | use as is |
| Transmitter | L3Harris CSS-905A | product | 0.164 kg, 76 × 51 × 20 mm, 10 W radio, 27 Mbit/s (A); 36 W (C) | OB37 | use as is |
| Software rules | NASA NPR 7150.2D | in use | every condition tested (MC/DC), complexity 15 at most | OB55 | use as is |

**Adapt, and why.** Three identical strings do not protect against one shared software error (OB56): keep a simple, different backup for attitude and safing. X-33 nodes had a core that melts to absorb entry heat, so they needed no cooling loop (OB39); reuse the idea with current electronics. US rules ask for 0.999 reliability at 95 % confidence for flight safety systems, and for measured environments to set remaining life (OB29).

**Sensors a reusable launcher carries**

| Quantity | Example | Figures | Id | Verdict |
|---|---|---|---|---|
| Pressure | Honeywell AS17A | 0.14 kg, 0.7 to 690 bar, −54 to 149 °C (A) | OB46 | use as is; cryogenic lines need a standoff |
| Vibration | Endevco 7722 | 29 g, −269 to 177 °C, 1 to 4000 Hz (A) | OB45 | use as is |
| Temperature, strain | X-33 thermocouples, resistance probes, gauges, optical fibres | per node, above | OB39 | adapt |
| Speed, flow, angle, current, voltage | X-33 node inputs | per node, above | OB39 | adapt |
| Valve position | Orbiter switches | put them on the flapper itself | OB02 | adapt |
| Hydrogen leak | NASA and Makel module | 33 × 53 × 30 mm, 28 V, four wires (A) | OB40 | adapt |
| Oxygen leak | LASRE | 12 sensors, corrected for ambient pressure | OB42 | adapt |
| Fire | LASRE | 15 thermocouples in closed bays | OB42 | create |
| Impact | Orbiter wing | 132 accelerometers, 44 radio units, 20 kHz (M) | OB44 | adapt |
| Inertial | LN-200S, flown on Mars rovers | 0.748 kg, Ø 89 × 85 mm, 12 W, 1 °/h (A) | OB34 | use as is |
| Satellite navigation | catalogue of receivers | up to 1.2 kg, 8 W (A) | OB35 | use as is after launch dynamics test |
| Star tracker | catalogue | 0.04 to 3.3 kg, up to 18 W (A) | OB35 | use as is |
| Height at landing | Orbiter radar altimeter | 2.0 kg, 80 × 188 × 97 mm, up to 1524 m (A) | OB07 | adapt |
| Air data | Orbiter probes, out below about Mach 3 | four units of 8.7 kg (A) | OB07 | create flush ports |

## 6. Payload (900)

| Function | Existing design, maker | State | Key figures | Id | Verdict |
|---|---|---|---|---|---|
| Motor ring | Lightband, Rocket Lab | flown | 381 mm: 24 bolts, 2.63 kg; 610 mm: 36 bolts, 4.06 kg; 53 mm high; 60 cycles before inspection (A) | OB14 | use as is |
| Electromagnet ring | NEO, Exolaunch | product | 381 mm: 24 bolts, 4.78 kg, 50 mm high, 0.82 kg stays on satellite (A) | OB15 | use as is |
| Four points | Quadro Arrow, Exolaunch | product | 456 × 645 mm, 8.40 kg, to 300 kg (A) | OB16 | use as is |
| Clamp band | PAS, Beyond Gravity | flown | 381, 610, 937 mm: 3.7, 6.6, 28.6 kg (A) | OB12 | use as is |
| Ring dispenser | ESPA, Moog | flown | 1575 mm; six 381 mm ports, 610 mm high, 133 kg, 257 kg per port (A, load tested) | OB13 | adapt |
| Large ring | ESPA Grande, Moog | flown | four 610 mm ports, 1067 mm high, 211 kg, 700 kg per port (A, load tested) | OB13 | adapt |
| Plates | SpaceX rideshare | flown | hexagon of 6 or cube of 4 (A) | OB17 | adapt |
| Tower | OneWeb, RUAG | flown | 36 satellites, 1.7 m cylinder, 5.5 m high (A) | OB19 | adapt |

**Adapt, and why.** An ESPA ring weighs 7.5 to 8.6 % of the satellites it carries (C). These structures never come back. Ours must carry entry and landing loads empty, and full if a mission is aborted, then pass inspection. Ariane 6 offers the same idea at 1051 mm high, with six ports of 350 kg (OB12). For one large satellite, its 937 to 1666 mm adapters stand 322 to 453 mm high and weigh 65 to 95 kg (A, OB18).

<img src="../images/payload-ring-satellites.jpg" width="560" alt="Gold-coloured cylindrical payload ring with a round side port, and a satellite wrapped in foil fixed to another port">

*Satellites being mounted on an ESPA ring, September 2025. The free port on the left shows the bolted interface. Photo: [NASA/Frank Michaux](https://images.nasa.gov/details/KSC-20250905-PH-FMX01_0039), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

<img src="../images/cubesat-release.jpg" width="560" alt="Three small cube-shaped satellites in space above the Earth, next to parts of the space station">

*Three CubeSats just released from the space station, December 2024. Photo: [NASA/Butch Wilmore](https://images.nasa.gov/details/iss072e352045), [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/).*

## 7. Checklist: nothing forgotten

R = reuse, I = improve, N = new. "?" = no public figure found. Masses are announced (A) unless sections 2 to 6 give another letter.

| Function | Flown example | Mass, power | Id | R, I, N |
|---|---|---|---|---|
| Feed engines | Orbiter 432 mm manifold, 305 mm lines | hydrogen side 1293 kg, oxygen side 1111 kg, all valves included | OB02 | R layout; I flow liners |
| Isolate | J-2 102 mm valve, 50 ms | in feed | OB52 | I slower, electric |
| Pressurise | Falcon heated helium | Orbiter helium system 885 kg | OB04, OB02 | R; I recovery of heat |
| Fill, drain, leave the pad | Orbiter 203 mm | in feed | OB05 | R; I keyed, dry |
| Vent, relieve | Orbiter manifold, limit 3.8 bar | in feed | OB48 | I two relief paths |
| Purge bays | LASRE | 82 kg nitrogen | OB42 | R; I zone control |
| Gauge | Orbiter points | ? | OB05 | I fusion of methods |
| Damp slosh | baffles | ? | OB50 | R |
| Stop pogo | SSME accumulator | 17 L | OB05 | R |
| Dump residuals | Orbiter, 2450 kg after cutoff | in feed | OB02 | R; X-34 aimed at 300 s |
| Steer engines | electric actuators | 7.7 kg each | OB26 | R; I larger |
| Change orbit | Orbiter engine | 118 kg | OB09 | I propellant |
| Control attitude | Falcon nitrogen jets | 0.43 kg per block | OB04, OB23 | R |
| Store energy | 28 V battery | 23 kg, 3.7 kWh | OB25 | R |
| Distribute power | Vega-C MFU | 20 kg, 100 W | OB11 | R; I second string |
| Wire | Orbiter | 3175 kg | OB06 | N flat, by zone |
| Bond, resist lightning | Saturn, Shuttle | ? | OB53, OB54 | R |
| Cool avionics | X-33 melting core | ? | OB39 | I |
| Compute | Falcon strings | 8 kg, 37 W per box | OB04, OB33 | R; N backup |
| Navigate | Orbiter inertial units | 26 kg then; 0.75 kg now | OB07, OB34 | R |
| Land | X-40A satellite-inertial unit | altimeter 2 kg | OB36, OB07 | R; I time stamp |
| Sense air data | Orbiter probes | 35 kg | OB07 | N flush |
| Control engine | SSME | 96 kg, 600 W | OB31 | N smaller |
| Monitor health | Orbiter wing | battery radio units | OB44 | I; N life record |
| Detect leaks | Shuttle ground spectrometer, 600 ppm hydrogen limit | on ground | OB43 | N onboard |
| Detect, fight fire | LASRE thermocouples | ? | OB42 | N |
| Carry data | Ariane 6 | ? | OB38 | R |
| Record | Orbiter tape memory | 10 kg, 50 W | OB06 | I crash-proof, solid state |
| Transmit, be tracked | S-band transmitter | 0.16 kg, 36 W | OB37 | R |
| Receive commands | Ares I, studied: 4 S-band antennas | ? | OB32 | R |
| End flight safely | Falcon onboard logic | 0.17 kg, 3.5 W per unit | OB04, OB28 | R |
| Separate stages | Falcon, 3 latches, 4 pushers | ? | OB04 | R, testable before flight |
| Hold satellites | ESPA | 133 to 211 kg | OB13 | I; N returnable |
| Release satellites | Lightband | 2.6 to 4.1 kg | OB14 | R |
| Serve satellites | Falcon, two 61-pin connectors | ? | OB04 | R |

## 8. What each needs from the others

| Component | Needs |
|---|---|
| Valves | 28 V or helium; position signal; leak port; removable without cutting lines |
| Helium vessels | cool filling, covers during work, view of the whole surface |
| Engine actuators | 270 V class supply, path for braking energy, heat sink, stiff mounts |
| Batteries | 24 to 32 V at equipment; temperature control; vent path; door for swaps |
| Computers, nodes | two supplies, two networks, cold plate or melting core, sealed or purged box |
| Antennas, altimeter, air data | openings in the heat shield, agreed early with the airframe |
| Leak sensors | placed at vents, downstream of the purge flow |
| Flight termination | own batteries, own navigation, no shared connector |
| Dispenser | 24 to 36 V, pulse of 0.1 to 1 s per ring (A, OB14, OB15), release signal, clear path, crane access |

Needs without an id are engineering judgement (S).

## 9. What is forgotten, and has failed

Causes and figures are those of the investigations or of the press reports named.

- **Reused software, new flight.** Ariane 501: an alignment task kept running after lift-off, a number overflowed, both identical units stopped at 36.7 s (OB56).
- **Small support part.** CRS-7: a cast rod end of industrial grade held a helium vessel in cryogenic oxygen, without the maker's 4:1 margin. Everything ended within 0.9 s, and buffered telemetry was lost (OB57).
- **Vessel damage on the ground.** In 2025 a nitrogen vessel with undetected damage destroyed a Starship on its stand. On the flight before, a failed tank gas diffuser had cost attitude control (OB58).
- **High voltage.** An arc in the motor controller supply shorted Electron's batteries in 2023 (OB59).
- **Slosh.** Falcon 1 flight 2 lost control without oxygen baffles (OB60).
- **New pump, old valve timing.** On STS-104 shutdown pressure reached 5.5 bar. Closing the prevalve 2 s later cured it. Ground tests could not show it: their lines were larger (OB48).
- **Valve order.** Opening gas before propellant slams the empty line (OB51).
- **Pogo.** It damaged a Diamant B payload and shut an engine down early (OB49).
- **Tiny leaks.** LASRE was cancelled over an oxygen leak near 0.7 cm³/s, never located (OB41).
- **Wires and connectors.** A chafed wire cost two STS-93 engine controllers their redundancy; a connector was left unlocked on STS 51-B (OB01).
- **Navigation at lift-off.** A receiver lost lock for a whole rocket test flight (OB30).

## 10. Model first in CATIA

| Part | Dimensions given | Id | Missing |
|---|---|---|---|
| Separation ring, 381 mm | 24 holes, 53 mm high | OB14 | section profile |
| Ring dispenser | Ø 1575 mm, 120 bolts, 610 mm high, six ports of 24 bolts | OB13 | wall thickness |
| Satellite adapter, 937 mm | 56 M10 holes on Ø 943.61 mm, 130 mm high | OB12 | band section |
| Four-point release | 456 × 645 mm, 16 M8 | OB16 | latch interior |
| Oxygen feed line with bellows | 114 mm bore, 65.3 kg/s | OB03 | length, route, wall |
| Helium vessel and strut | 660 mm, 133 L, 33 kg, 310 bar | OB05 | fittings |
| Battery, MFU, IAU boxes | sections 4 and 5 | OB25, OB11, OB33 | connectors, feet |
| Storable or methane tank | 1.247 × 2.448 m | OB09 | inner devices |

Start with the dispenser and its ring: full interfaces, clear loads. Makers' drawings stay theirs; model from published interfaces only.

## 11. Still missing

- Masses of single valves, lines, disconnects, antennas and connectors: only system totals were found.
- A public data sheet for an operational launcher's flight computer, and life figures for any avionics reused on Falcon.
- Mass of the OneWeb dispenser, and any public design of a flat satellite stack.
- A hydrogen or methane sensor proven through many flights, and a flown fire suppression system without crew.
- Flush air data hardware with dimensions.
- Our own needs: propellants, mission length, energy, satellite size. Without them no mass budget is possible.
