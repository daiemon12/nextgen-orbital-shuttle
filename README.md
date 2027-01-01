# NextGen Orbital Shuttle

An uncrewed, reusable space shuttle designed to put satellites into orbit in large numbers, at a high flight rate and a low cost per flight.

The project starts with propulsion, because it decides everything else: the shape, the mass, the trajectory and the price of a launch.

## Starting idea

- An uncrewed spaceplane that takes off and comes back like an aircraft.
- A combined engine: a turbojet and a ramjet in the same nacelle, with a variable inlet and a variable nozzle.
- Rocket propulsion for the part of the climb where there is no longer enough air. Where it sits (same vehicle or a second stage) is an open question.
- Service in orbit: release of satellites in series, then return.

These are hypotheses to test, not decisions. Each one stays open until a calculation, with its sources, settles it.

The whole programme (product tree, reuse of existing parts, levels of detail, order of work) is in [docs/PROGRAM.md](docs/PROGRAM.md).

## Where we are

| Step | State |
|---|---|
| 1. Gather free documentation, propulsion first | first pass done: 9 summaries, 531 public documents (430 opened, often in part, 101 seen as abstracts) |
| 2. Write the propulsion requirements (thrust, speed range, mass, temperatures) | to do |
| 3. Compare the architectures by calculation | in progress: an independent calculation, checked against vehicles that flew |
| 4. Size the first engine | to do |
| 5. Model the first parts in CATIA 3DEXPERIENCE | to do; the first part follows from step 3 |

## What the documents say so far

| Subject | Summary |
|---|---|
| Mission and architecture | [docs/propulsion/mission-and-architecture.md](docs/propulsion/mission-and-architecture.md) |
| Turbojet plus ramjet | [docs/propulsion/combined-cycle-airbreathing.md](docs/propulsion/combined-cycle-airbreathing.md) |
| Inlets and nozzles | [docs/propulsion/inlets-and-nozzles.md](docs/propulsion/inlets-and-nozzles.md) |
| Reusable rocket engines | [docs/propulsion/rocket-engines.md](docs/propulsion/rocket-engines.md) |
| Methods, data and materials | [docs/propulsion/methods-data-materials.md](docs/propulsion/methods-data-materials.md) |
| Launch vehicles to beat | [docs/reuse/launch-vehicles.md](docs/reuse/launch-vehicles.md) |
| Airframe and thermal protection | [docs/reuse/airframe-and-thermal.md](docs/reuse/airframe-and-thermal.md) |
| Fluids, power, avionics, payload | [docs/reuse/onboard-systems.md](docs/reuse/onboard-systems.md) |
| Additive manufacturing and open models | [docs/reuse/additive-and-open-models.md](docs/reuse/additive-and-open-models.md) |

First reading, still to be confirmed by our own calculation: two rocket stages, vertical take-off and a winged orbiter that lands on a runway come out lighter than a runway take-off with turbojets and ramjets.

## Videos

The videos of the project are stored on Google Drive and linked here as they are made. Each folder also links the videos about its own subject.

| Date | Subject | Folder | Video |
|---|---|---|---|
| | no video yet | | |

## Folders

- `docs/propulsion/`: one summary per subject, in our own words, every figure with its source.
- `docs/reuse/`: what already exists, part by part, with a verdict: use, adapt or create.
- `sources/`: the catalogue of documents, one table per subject.
- `requirements/`: what the engine and the vehicle must do.
- `videos/`: the full list of videos, with their Google Drive links.

## Rules

1. Public sources only. Nothing confidential, nothing from an employer.
2. A figure without a source, or without its conditions (altitude, Mach number, mixture ratio), is not used.
3. When sources disagree, both values are kept and the gap is explained.
4. Documents are linked, not copied into this repository.
5. What is measured, what is calculated and what is assumed are always told apart.

All rights reserved.
