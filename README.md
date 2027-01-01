# NextGen Orbital Shuttle

**An open-source, uncrewed and fully reusable shuttle that takes off from an airport runway, puts satellites into orbit in large numbers, and lands on a runway again.**

![X-37B, an uncrewed orbiter, on a runway after coming back from orbit](docs/images/x37b-runway.jpg)

*An uncrewed orbiter already comes back from orbit to a runway: the X-37B in November 2022. We also want to leave from one. Photo: Staff Sgt. Adam Shanks, U.S. Space Force, public domain.*

Led by **Adam M'HAMDI**. Open to everyone, in every country.

[The goal](#the-goal) · [Where we are](#where-we-are) · [Read the documentation](#read-the-documentation) · [Fund or partner with us](PARTNERS.md) · [Contribute](CONTRIBUTING.md)

Today a launch needs a launch site, a pad and a slot in its calendar. We want a vehicle that leaves from an airport, comes back to an airport, and flies again within days. The point is to bring space, and the technology behind it, within everyone's reach.

## The goal

![From a runway to orbit and back to a runway, in seven steps](docs/images/flight-profile.svg)

| | Target to beat | Our aim |
|---|---|---|
| Where it flies from | a handful of fixed launch pads | an ordinary airport runway, almost anywhere |
| Where it lands | a droneship, a pad or the sea | an airport runway |
| What is reused | Falcon 9 reuses its first stage and throws the second one away | everything, flight after flight |
| Cost of one more flight | about US$15 million for a Falcon 9, as its maker said in 2020 | lower, with the cost of the vehicle spread over hundreds of flights |
| Time between two flights | 9 days for the fastest Falcon 9 booster, 54 days for the fastest Space Shuttle orbiter | days for the whole vehicle |

The figures to beat, with their sources, are in [docs/reuse/launch-vehicles.md](docs/reuse/launch-vehicles.md). "Lower" is a number in [requirements/mission.md](requirements/mission.md).

## Why now

- **Complex parts are cheaper to make.** Cooled chambers, injectors and manifolds that took many welded pieces can be printed in one.
- **Reuse is no longer a theory.** Boosters fly dozens of times, and uncrewed vehicles already come back from orbit to a runway.
- **The published knowledge is there.** Decades of public reports give dimensions, tests and failures to start from.

## What is hard, and what we do not know yet

We would rather write this here than let you find it out.

- **The studies we read go against a runway take-off.** They find 1.5 to 2.6 times more empty mass than for a vertical rocket of the same payload, because wings and landing gear must carry all the propellant. See [mission and architecture](docs/propulsion/mission-and-architecture.md).
- **We keep the runway anyway.** It is what makes the vehicle free of launch sites. Those studies date from 1972 to 2005: we are running the numbers again with today's manufacturing, and with the cost spread over a whole life of flights.
- **If the calculation says no, we will publish that too,** and look for another way to leave a runway.

## Ways to leave a runway

Every option is compared with the same method. The design is not chosen yet: the second one below leads in the first calculations.

![Four ways to leave a runway, and the speed each one gives before separation](docs/images/launch-options.svg)

| Option | How it works | Main question |
|---|---|---|
| Subsonic carrier aircraft | a large aircraft releases the orbiter at altitude | the orbiter must do almost all the work: in our calculations it does not reach orbit with a payload |
| **Subsonic carrier aircraft plus a small winged rocket stage** | the aircraft releases both at altitude, the stage flies back | releasing 236 t in flight, and a thin mass margin |
| Turbojet booster | a fast aircraft carries the orbiter to Mach 2 to 3 | engine mass |
| Turbojet plus ramjet booster | the same, up to Mach 4 to 5.5 | the thrust dip when one engine hands over to the other |
| Winged rocket stage | rocket thrust from the runway, wings to climb and return | noise and propellant at an airport |

It has been done in part before:

| | |
|---|---|
| ![Enterprise leaving its 747 carrier](docs/images/enterprise-747-separation.jpg) | ![Roc carrier aircraft in flight](docs/images/stratolaunch-roc.jpg) |
| The orbiter Enterprise leaves its 747 carrier in flight, 1977. Photo: NASA. | Roc, a carrier aircraft built to release vehicles, 2023. Photo: Eva Folsom, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), resized. |
| ![Engine inlet model in a wind tunnel](docs/images/combined-cycle-inlet-model.jpg) | ![Firing test of a printed chamber](docs/images/printed-chamber-hot-fire.jpg) |
| Inlet for a turbojet plus ramjet, in a wind tunnel, 2011. Photo: NASA/GRC/Quentin Schwinn, cropped. | A chamber with a printed copper liner on a firing test, 2018. Photo: NASA/MSFC/David Olive. |

## First answers, all calculated

- **One option fits an airport today:** a large subsonic carrier aircraft that releases a small winged rocket stage with the orbiter on it. For 5 t of satellites to 500 km it weighs 544 t at take-off. An A380 weighs 575 t. The limit is about 5.3 t of payload.
- **"Any airport" means any airport that takes an A380**, with room around the loaded vehicle.
- **Reuse is the main lever on cost.** From 50 to 1 000 flights, the cost per flight falls 11 times.
- **Against the Falcon 9 list price per flight**, the vehicle becomes cheaper after about 70 flights with low cost assumptions, and 280 with middle ones. Per kilogram it needs far more, and a fully reused Starship stays ahead.
- **Where it can win:** whole flights of 1 to 5 t, to the customer's own orbit and date.
- **The margin is thin.** Empty masses 10 % higher than planned take the payload from 5.3 t down to 4.0 t. Better structures, a better carrier or a better stage are the most useful help we can get.

## Where we are

| Step | State |
|---|---|
| 1. Gather free documentation | first pass done: 9 summaries, 531 public documents (430 opened, often in part, 101 seen as abstracts) |
| 2. Fix the requirements and the cost targets | first version: [mission](requirements/mission.md), [economics](docs/economics.md), [propulsion nacelle](requirements/nacelle.md) |
| 3. Compare the architectures by calculation | first version: [comparison](docs/vehicle/architecture-comparison.md), [reference concept](docs/vehicle/reference-concept.md), [programs](calc/README.md), checked against Saturn V and Falcon 9 |
| 4. Size the first engine | to do |
| 5. Model the first parts in 3D | to do, the first part follows from step 3 |
| 6. Whole vehicle, down to wiring and pipes | to do, see the [programme](docs/PROGRAM.md) |

Nothing here has been built or tested. We say measured, calculated or assumed for every key figure.

## Read the documentation

| Subject | Summary |
|---|---|
| Mission and architecture | [docs/propulsion/mission-and-architecture.md](docs/propulsion/mission-and-architecture.md) |
| Turbojet plus ramjet | [docs/propulsion/combined-cycle-airbreathing.md](docs/propulsion/combined-cycle-airbreathing.md) |
| Inlets and nozzles | [docs/propulsion/inlets-and-nozzles.md](docs/propulsion/inlets-and-nozzles.md) |
| Reusable rocket engines | [docs/propulsion/rocket-engines.md](docs/propulsion/rocket-engines.md) |
| Methods, data and materials | [docs/propulsion/methods-data-materials.md](docs/propulsion/methods-data-materials.md) |
| Launch vehicles to beat | [docs/reuse/launch-vehicles.md](docs/reuse/launch-vehicles.md) |
| Official dimensions: 277 figures from manuals, reports and patents, each with its source | [docs/reuse/official-dimensions.md](docs/reuse/official-dimensions.md) |
| Airframe and thermal protection | [docs/reuse/airframe-and-thermal.md](docs/reuse/airframe-and-thermal.md) |
| Fluids, power, avionics, payload | [docs/reuse/onboard-systems.md](docs/reuse/onboard-systems.md) |
| Reference concept: Mach 4 carrier aircraft, winged rocket stage and orbiter, 5 to 13 t to orbit by calculation | [docs/vehicle/reference-concept.md](docs/vehicle/reference-concept.md) |
| The range: launch set, orbiters, tug and robot, up to 35 786 km | [docs/vehicle/family.md](docs/vehicle/family.md) |
| Cleaning and servicing orbits | [docs/vehicle/orbital-services.md](docs/vehicle/orbital-services.md) |
| Additive manufacturing and open models | [docs/reuse/additive-and-open-models.md](docs/reuse/additive-and-open-models.md) |

Every source is listed in [sources/](sources/), with what it gives and whether we opened it.

## Videos

The videos are stored on Google Drive and linked here as they are made.

| Date | Subject | Folder | Video |
|---|---|---|---|
| | no video yet | | |

## Help the project

This project needs funds, equipment and people to go from documents to real parts. Even a small contribution helps. Individuals, universities, companies, investors and space agencies are welcome, wherever they are: see [PARTNERS.md](PARTNERS.md).

## Take part

Engineers, students and curious people are welcome. Checking one figure is already a contribution: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Open source. Designs, calculations and code are under the [CERN Open Hardware Licence v2, strongly reciprocal](LICENSES/CERN-OHL-S-2.0.txt): anyone may use, build and sell them, and whoever shares or sells an improved version must publish the improvement. Texts and our own images are under [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt). Details in [LICENSE.md](LICENSE.md).

The photographs belong to their authors and keep their own terms: see the [image credits](docs/images/CREDITS.md).

This project is independent. It is not linked to any of the companies or agencies it mentions or shows, and none of them supports it.
