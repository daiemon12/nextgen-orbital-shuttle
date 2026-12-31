# Programme

The aim is a complete reusable launch system, modelled down to the wiring and the pipes, that beats today's launchers on cost per flight, turnaround, mass and drag. "Better" is a number to reach, not a claim: each target is set against a published figure and checked by calculation.

## 1. What "functional" means here

| Level | What it proves | Who can say it |
|---|---|---|
| Calculated | the equations give the performance, and the same method finds a published result again | this project |
| Simulated | structure, heat, flow and motion hold in a detailed model | this project |
| Tested | the real part does what was calculated | a test bench, not a model |

Nothing in this repository is called functional beyond the level it has really reached.

## 2. Product tree

| Code | System | Main contents |
|---|---|---|
| 100 | Airframe | primary structure, wings, tail, control surfaces, payload bay and doors, landing gear, access panels |
| 200 | Thermal protection and control | leading edges, tiles or panels, insulation, seals, radiators, heat exchangers |
| 300 | Air-breathing propulsion | variable inlet, turbojet, ramjet, variable nozzle, nacelle, actuation, lubrication, bleed air |
| 400 | Rocket propulsion | injector, chamber, cooling circuit, nozzle, turbopumps, valves, igniters, gimbal |
| 500 | Propellants and fluids | tanks, feed lines, pressurisation, fill and drain, vents, purge, gauging, hydraulics if they are needed |
| 600 | Orbital manoeuvring and attitude control | small engines, tanks, valves, lines |
| 700 | Electrical power | generation, batteries, distribution, harnesses, connectors, bonding, lightning protection |
| 800 | Avionics and instruments | computers, navigation, sensors, engine control, data network, radio, telemetry, flight termination, software |
| 900 | Payload | satellite dispenser, separation systems, electrical and mechanical interfaces |
| 1000 | Ground and production | tooling, transport, test benches, propellant loading, inspection and turnaround |

Every part has a code in this tree, an owner system, a mass, a material, a manufacturing route, its interfaces and its proof level.

## 3. Reuse before inventing

For each function, in this order:
1. **Use as is**: a component that exists, with public data and limits that fit.
2. **Adapt**: a published design, changed for a written reason (mass, life, temperature, cost), with the gain calculated.
3. **Create**: only when nothing known does the job.

A published photograph or a sales model is not a design. A reused design needs dimensions, limits and a right to use them.

## 4. Mass, shape and additive manufacturing

- One mass table for the whole vehicle, with a growth margin at each level and a comparison with real vehicles.
- Additive manufacturing where it removes parts, joints or mass: injectors, manifolds, cooled walls, brackets, heat exchangers, ducts. Machining, forming or composites where they are lighter, cheaper or safer.
- A light part that cannot be inspected, cleaned of powder or repaired is not an improvement.
- Shapes come from load paths and flow, then from what can be made.

## 5. Level of detail of the 3D model

| Level | Content |
|---|---|
| L0 | mass, centre of gravity and envelope of each system |
| L1 | outer shape and main volumes |
| L2 | systems in place, with their interfaces and access |
| L3 | working parts, with their joints and movements |
| L4 | parts that can be made: material, tolerances, surface finish, inspection |
| L5 | everything else: harnesses, connectors, pipes, brackets, fasteners, seals, sensors, labels |

A system moves up only when the level below holds: a detailed part built on a wrong architecture is lost work.

## 6. Order of work

1. **Needs**: payload, orbit, flight rate, cost target.
2. **Architecture**: one stage or two, air-breathing or not, propellants. Compared by calculation, with the losing options kept on record.
3. **Propulsion**: first engine sized, checked against a published engine, then its parts to L4.
4. **Vehicle**: outer shape, masses, structure, heat, stability from take-off to re-entry and landing.
5. **Systems**: fluids, power, avionics, instruments, payload, to L3 then L5.
6. **Whole vehicle**: assembly, clashes, movements, masses, simulations.
7. **Production and operation**: how it is made, inspected, turned around, and what it costs.

Each step ends with a review by someone who did not do the work, on figures and on several views of the model.

## 7. Tools

Parts are modelled in CATIA 3DEXPERIENCE through our own tool, Part Design first. Assemblies, harnesses, pipes and simulations follow as the tool learns those applications. Part Design alone cannot carry harnesses, pipes, flow or stress: those levels wait for the matching applications.

## 8. How the work is checked

An academic test of December 2026 on real mechanical design tasks ([arXiv 2612.06015](https://arxiv.org/abs/2612.06015)) shows where automatic design breaks: single parts only, the best systems still miss about one task in four, results drop on drawings with 50 dimensions or more, and a design that passes the checks it can see often fails the ones it cannot. Our rules follow from that:

1. **Small parts of the problem.** A part with many dimensions is built in stages, each one measured before the next.
2. **Every dimension is read back on the model** and compared with the requirement. The usual error is a right value put on the wrong feature.
3. **Hidden load cases.** The person or agent who designs a part does not see all the cases used to accept it.
4. **Real margin.** A part that only just passes is sent back.
5. **Assemblies are checked as assemblies**: clashes, clearances, movements, mass and centre of gravity, from several views.
6. **Two independent designs** for critical parts, compared on the same figures. The better one is kept, whoever made it.
