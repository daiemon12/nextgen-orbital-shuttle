# Propulsion nacelle: specification, first version

**Short answer.** The nacelle can be drawn and tested. It cannot yet carry the vehicle.

- **Layout:** turbojet on the vehicle side, ramjet duct below it, shared ramps, shared expansion ramp.
- **Hand-overs:** turbojet to ramjet from Mach 2.5 to 3.0. Ramjet to scramjet near Mach 5.5, later.
- **First version:** separates at Mach 5.5 with the ramjet only.
- **Size of one module:** 31.8 m long, 2.6 m wide, 3.6 m deep. A 575 t vehicle needs **12 modules**, not two engines.
- **Main problem:** 12 modules weigh about 200 t (C, ±50 %), 35 % of take-off mass. The vehicle study allows about 81 t.
- **Second problem:** real nozzle losses may leave no thrust margin near Mach 1.1.

Marks: **M** measured, **A** announced, **E** estimated by someone else, **C** calculated here, **S** assumed here. Dimensions are in [nacelle-parameters.tsv](nacelle-parameters.tsv), calculated and checked by [calc/nacelle.py](../calc/nacelle.py). Ids are in [sources](../sources/).

## 1. What it must do

1. Push from standstill to Mach 5.5 with thrust at least 1.3 times drag (S).
2. Change engine without thrust falling below drag.
3. Survive an unstart, a flame-out or a stuck ramp, and let the vehicle land.
4. Stay on the stage that turns back. Carried to orbit, it would be 200 t of dead mass.

## 2. Flight points, one module of 12

All C. Drag is that of a NASA study vehicle (BT1), scaled.

| Mach | Altitude km | q kPa | Recovery | Air, jet / duct kg/s | Thrust, jet / duct kN | Thrust / drag |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1.00 | 284 / 0 | 349 / 0 | |
| 1.1 | 5.1 | 45 | 1.00 | 302 / 133 | 353 / 71 | 1.40 |
| 2.0 | 10.2 | 72 | 0.93 | 386 / 214 | 336 / 182 | 2.18 |
| 2.95 | 15.2 | 72 | 0.82 | 300 / 300 | 247 / 284 | 2.45 |
| 3.0 | 15.4 | 72 | 0.81 | 0 / 351 | 0 / 332 | 1.54 |
| 4.0 | 19.1 | 72 | 0.67 | 0 / 479 | 0 / 410 | 2.17 |
| 5.5 | 23.1 | 72 | 0.43 | 0 / 502 | 0 / 272 | 1.36 |
| 6.5, scramjet | 25.3 | 72 | | 0 / 472 | 0 / 265 | 1.24 |

The vehicle climbs to Mach 5.5 in 530 s with 56 t of kerosene and 34 t of hydrogen.

**How good is this?** The inlet geometry matches a published Mach 7 design (CR-2008-215214, itself calculated) within 0.1 %. The impulse matches a hydrogen engine measured at Mach 5.1 to 7.25 (V14) within 5 %. But one input, the compression, was read on a damaged scan: over its plausible range the error runs from -11 to +16 %. Below Mach 5 nothing checks the ramjet mode.

## 3. Architecture

**Chosen: over-under.** Each duct keeps its own shape, the turbojet can be shut and cooled, and the lower duct can become a scramjet. The inlet hand-over was shown in a wind tunnel at Mach 4 and 3, without engines (CC01, M).

**Rejected: in-line**, air passing around or through the turbojet into one burner. It is the only family that flew, to about Mach 3.2, and one changed mode on a test bench in air simulating Mach 4 ([A](https://newatlas.com/aircraft/hermeus-chimera-hypersonic-test)). So it is the more proven choice. But at Mach 4.5 the idle fan sits at 1 050 K (CC02, C), a separate duct has 38 % less hot surface (TM-80141, C), and a round afterburner cannot become a scramjet.

**Can one nozzle serve both ducts?** One expansion ramp, yes. One throat, no: at Mach 1.1 the turbojet stream has nine times the pressure of the duct stream (C). The turbojet gets a flap. The duct has no mechanical throat: heat release chokes the flow.

**One fuel per duct.** Kerosene in the turbojet, hydrogen in the duct at every speed. Kerosene in the duct up to Mach 4 would save 20 t of hydrogen but burn 47 t more kerosene (C).

## 4. Hand-over logic

| Phase | Mach | Action | Go on only if |
|---|---|---|---|
| Duct lit | 1.1 | hydrogen burns in the lower duct | flame seen |
| Overlap | 2.5 to 3.0 | both burn; splitter starts to close | duct gives its thrust |
| Hand-over 1 | 3.0 | turbojet to idle, splitter shut, nozzle flap shut, bay purged | lower inlet started, thrust above drag |
| Ramjet | 3.0 to 5.5 | fuel limits burner gas to 2 500 K (S) | margin to unstart |
| Hand-over 2, later | about 5.5 | fuel moves upstream, flow stays supersonic | tested on the ground first |

At Mach 3.0 thrust drops by 37 % but stays 1.54 times drag (C). At Mach 2.5 the duct alone gives 46 % of the total: too early. Above 3.0 we have no turbojet thrust curve.

**Is the scramjet worth it?** On paper, yes: separating at Mach 6.5 instead of 5.5 cuts the orbiter from 405 to 264 t (5 t payload, C) for 24 t more hydrogen. Three reasons to wait:

- Thrust is only 1.24 times drag, and useful impulse (thrust minus drag, per unit of fuel) falls to 386 s, below a hydrogen rocket.
- The longest flown burn we found is 210 s, near Mach 5.1, on an expendable vehicle (M). A cooled full-size burner ran over 1 200 s on the ground in 2026 ([A](https://www.janes.com/defence-intelligence-insights/defence-news/defence/india-extends-run-time-of-scramjet-combustor)). We need 142 s on every flight.
- Walls pass what nickel accepts (section 5).

So the duct is shaped for it, and the first version does not use it. A capture height of 3.2 m would restore a ratio of 1.40 at Mach 6.5, for a nacelle 35 m long.

## 5. Walls

Radiating walls at Mach 5.5, then 6.5 (C).

| Wall | Condition | Material |
|---|---|---|
| Ramp 1 | 964 K, then 1 084 K | Haynes 282, limit 1 143 K (M04) |
| Ramps 2 and 3, splitter | about 1 051 K, then 1 214 K | Haynes 282, then C/C-SiC |
| Cowl lip, 2 mm radius | 3.9 MW/m², up to ten times more if a shock hits it (TM-100484, M) | copper alloy insert cooled by hydrogen |
| Isolator, burner, web | gas 2 500 K, 1.7 MW/m² average, 1.36 MPa | nickel channels cooled by hydrogen, wall 1 100 K (S) |
| Turbojet bay | air at 607 K at Mach 3, 1 549 K at Mach 5.5 | shut, purged, insulated |
| Nozzle flap, expansion ramp | burner gas | cooled nickel, C/C-SiC to be tested |
| Moving seals | 1 089 K rope, 1 478 K ceramic wafers (M) | both, by zone |

**Cooling margin is thin:** at Mach 5.5 the duct takes 77 MW and its hydrogen can absorb 94 MW (C).

## 6. Moving parts

| Part | Travel (C) | Job |
|---|---|---|
| Ramp 2 | 3.5° | opens the turbojet throat from 233 to 526 mm |
| Splitter nose | 6.3° | shuts the turbojet duct and becomes ramp 3 |
| Cowl flap | 11.3° inward | starts the lower duct at Mach 3 |
| Nozzle flap | 7.3° for the throat, 27° to shut | turbojet throat |

Each has two actuators and a position sensor (S).

## 7. Interfaces

- **Airframe:** largest thrust 554 kN per module. Front lugs take thrust, the rear link slides 88 mm for heat growth. A 217 mm diverter removes the boundary layer after 20 m of skin (S).
- **Kerosene:** up to 23 kg/s. **Hydrogen:** up to 12 kg/s, through the walls first.
- **Control:** ramp, splitter, flap and fuel under one controller, with wall pressures as unstart warning.
- **Rocket mode:** the rocket belongs to the orbiter. The nacelle gives a separation signal, a closed hydrogen valve and a clear expansion ramp. Separation happens after a pull-up to thinner air, not calculated here.

## 8. Failures

| Failure | Effect | Answer |
|---|---|---|
| Unstart | thrust lost, strong yaw | cut fuel, open cowl flap, restart; neighbours reduce thrust |
| Flame-out | thrust lost | relight twice, then descend |
| Splitter stuck open | hot air reaches the turbojet | stay below Mach 3, go home |
| Splitter stuck shut | no turbojet for landing | land on the other modules |
| Cowl flap stuck | lower duct will not start | no hand-over |
| Cooling lost | burner wall burns through | cut fuel, slow down |

One module lost leaves 1.22 times drag at Mach 1.05 (C).

## 9. Tests, in order

1. Inlet model with all three flaps in a wind tunnel, Mach 2 to 6, with forced unstarts.
2. Burner segment on heated air: cooling, choking by heat, both modes.
3. Splitter, seals and actuators, full size, hot, thousands of cycles.
4. Small turbojet behind the inlet: full hand-over on the ground.
5. Small uncrewed aircraft, to Mach 3, then higher. Space comes after.

## 10. Open questions

1. **Transonic nozzle.** A published nozzle of this type loses 16 to 28 % of gross thrust at Mach 1.2 (TM-106924, C). Thrust / drag at Mach 1.1 would fall from 1.40 to between 0.91 and 1.15. Blocking point.
2. **Mass.** Can a module fall from 17 to 7 t? If not, this vehicle does not close. The vehicle study already prefers a subsonic carrier with a rocket stage.
3. Burner gas at 2 300 K instead of 2 500 leaves 1.13 times drag at Mach 5.5.
4. Our shocks give a recovery of 0.35 at Mach 5.5, the standard curve 0.43. Thrust / drag falls from 1.36 to 1.30.
5. Below Mach 3 the lower inlet is not started and spills air. This drag and base drag are not counted. Ten per cent more drag leaves 1.21.
6. The turbojet is a paper engine (BT4). Its air flow at Mach 3 lies between 267 and 376 kg/s, depending on the estimate (C).
7. Side walls, corners and interaction between modules: nothing calculated.
