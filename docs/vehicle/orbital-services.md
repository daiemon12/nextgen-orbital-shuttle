# Cleaning and servicing orbits: what was done, what a robot must do

What can our orbiters, tug and robot offer once the transport works? Marks are those of [the range](family.md): C means calculated in [calc/family.py](../../calc/family.py), E estimated, S assumed. Results in section 2 are as reported by the operators. Sources: [family-sources.tsv](../../sources/family-sources.tsv).

## 1. The answer

1. **Prepared satellites can be served today.** Docking, refuelling and part exchange have all worked in orbit when both sides were built for it.
2. **Unprepared satellites are still hard.** We found no robot that caught and removed a dead object from low orbit. The latest rescue, in 2026, never reached its target [FA13].
3. **Start with holding, inspecting and refuelling.** Repair by robot arms comes after.
4. **Our difference is the return.** The cargo orbiter can bring up to 5 t back to a runway, which only the Shuttle has done with satellites [FA18].
5. **Clean one orbital plane at a time.** At 800 km, 5° of plane change costs 650 m/s, more than twice the trip down (C).

## 2. What was really done

| Date | Mission | Result |
|---|---|---|
| 1984 | Shuttle, Solar Max | repaired in orbit; the first capture failed because a small button blocked the jaws [FA17] |
| 1984 | Shuttle, Palapa B2 and Westar 6 | two satellites brought back, both flew again in 1990 [FA18] |
| 1993 to 2009 | Shuttle, Hubble | five servicing missions, with crews [FA19] |
| 1997 to 1999 | ETS-VII | automatic docking and arm work between two satellites built together [FA21] |
| 2007 | Orbital Express | capture, hydrazine transfer, battery exchange, all automatic [FA26] |
| 2013 | Dextre, space station | mock satellite refuelled through a normal ground valve [FA25] |
| 2018, 2019 | RemoveDEBRIS | net and harpoon worked on its own targets [FA23] |
| 2020, 2021 | MEV-1, MEV-2 | docked with working geostationary satellites; the first gave five more years [FA14] |
| 2021 | ELSA-d | magnet released and caught its own client [FA22] |
| 2024 | ADRAS-J | flew around a dead rocket stage at 50 m, no contact [FA20] |
| 2024 | OSAM-1 | cancelled before launch: cost, delays, no committed partner [FA24] |
| 2025 | SJ-25 and SJ-21 | refuelling in geostationary orbit, reported by the US defence department, not the operator [FA16] |
| 2026 | LINK, for the Swift telescope | no closer than 12 km, no capture [FA13] |
| 2026 | MRV-1 | two-arm robot on its way; first job planned for late 2027 [FA12, FA37] |

ClearSpace-1, the first European removal, is now planned for 2030 [FA38].

## 3. What the robot must do

| Job | What it takes | Today |
|---|---|---|
| **Inspect** | cameras and laser ranging, safe orbit around the target, no contact | done |
| **Capture** | match the spin, hold a strong point, absorb contact | done on prepared or steady targets |
| **Raise, lower, hold** | thrust through the common centre of mass | done in geostationary orbit |
| **Refuel** | seal, pressure control, gauging without gravity | done on prepared satellites |
| **Replace** | access, tools, one-move connectors | done by crews, or between satellites built for it |

**Who decides.** Radio takes a quarter of a second to geostationary orbit and back (C). The robot handles contact alone; people approve each step from the ground. Better robots will need fewer approvals.

**Arms that flew**

| Arm | Reach | Mass | Peak power |
|---|---|---|---|
| Canadarm | 15 m | 410 kg | not found |
| Canadarm2 | 17 m | 1 497 kg | 2 000 W (E) |
| European Robotic Arm | 11.3 m | 630 kg | 800 W |
| Dextre, whole robot, two arms | 3.5 m each | 1 850 kg | 2 000 W (E) |

Sources: [FA27, FA28]. All were sized for the Shuttle or a station. Our servicer needs two arms of 2 to 3 m and about 1 kW (S). We found no published mass for that size: our 1.4 t servicer is a budget, not a design.

## 4. Cleaning low orbits

ESA's model counts 54 000 objects above 10 cm, 9 300 of them active satellites. Only 57 % of dead satellites above 1 t in low orbit should leave within 25 years [FA34].

With 1 t of propellant, a 1.5 t servicer lowers from 800 to 350 km (C):

- one 3 t rocket stage, with storable propellant;
- fourteen, with electric thrusters, all in the same plane.

Electric thrusters are too weak to aim the final fall at an empty ocean, and pieces of heavy stages can survive it. These stages need a braking kit fixed by the robot: 210 m/s from 800 km (C). Satellites that fit the bay can come home instead.

## 5. What satellites should offer

- **A place to hold.** The launcher ring is the usual one. MICE, an ESA fitting, weighs under 720 g, accepts 850 N, and is being fitted to Copernicus satellites [FA30].
- **A refuelling port.** RAFTI is open licence and handles hydrazine, xenon and krypton (maker's data) [FA29]. The US space command prefers another, PRM, without excluding others [FA31]. No single world standard was found.
- **Marks** that cameras can read, and outside connectors.
- **Rules.** ISO 24330 (2022) sets principles for approach and servicing, not the shape of a port [FA32].

Our choice: a capture fitting, marks and a refuelling port on all our vehicles from the first flight, and adapters for both ports.

## 6. Law

A satellite stays its owner's property, dead or not, and its state of registry keeps control [FA33].
We touch nothing without written agreement from both.

## 7. Weak points

1. Capture of a tumbling, unprepared object is unproven. We test on our own targets first.
2. Two-arm work in geostationary orbit has not been done yet: MRV-1 will be the first test.
3. Prices and customers for removal were not studied.
