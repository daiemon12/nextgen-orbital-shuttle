# The range: one launch set, two orbiters, one tug, one robot

Which vehicles do we need to reach 35 786 km, service satellites and clean orbits, always from a runway and back?

Marks: **M** measured, **A** announced, **E** estimated by others, **C** calculated in [calc/family.py](../../calc/family.py), **S** assumed. FA ids are in [family-sources.tsv](../../sources/family-sources.tsv), the others in the other source files. First version: 1 January 2027.

## 1. The answer

1. **The winged orbiter should not go to 35 786 km.** Even empty, it needs 32.6 t of propellant in orbit, more than its tanks hold: nine tanker flights (C).
2. **The best way is an electric tug that lives in space.** With 50 kW it takes 2 t up and returns empty on 2.0 t of xenon, about one orbiter flight per round trip. The price is time: 228 days up, 115 back (C).
3. **Five vehicles are enough.** One carrier aircraft and rocket stage launch all the others.
4. **Robots on the ground save at most 9 % of the cost per flight** (middle case, 200 flights, C). They matter far more if upkeep is as heavy as the Shuttle's.
5. **Geostationary service alone does not justify the launcher.** In July 2026 a Falcon 9, listed at 74 M$ (A) [LV34], launched a two-arm robot towards that orbit [FA12].

## 2. Ways to 35 786 km

All start at 500 km and 28.5°. One orbiter flight brings 5 t and costs 24 M$ (low values) to 98 M$ (middle values) at 200 flights. Tug and xenon are not priced. All C.

| Way, 2 t up | Propellant | Flights per trip | M$ per trip | Verdict |
|---|---|---|---|---|
| The orbiter itself | 38.7 t | 11 | 260 to 1 100 | no |
| Hydrogen tug, engines only | 22.5 t | 7 | 167 to 684 | no |
| Same with an air brake | 10.7 t | 4 | 96 to 391 | later |
| **Electric tug, 50 kW** | **2.0 t** | **1** | **24 to 98** | **first** |

Bringing 2 t back as well takes five flights with the air brake, still one with the electric tug.

**Return heat.** From 35 786 km the orbiter meets the air at 10.3 km/s instead of 7.9. Peak heating is 3.8 times higher and its nose would reach 2 125 °C instead of 1 445 (C). Reused carbon parts stop near 1 540 to 1 650 °C [AT05, AT17]. Many shallow passes solve this, as the X-37B did in 2025 (M) [FA10]. The propellant problem remains.

**Air brake on the electric tug: no.** In 31 days it heats surfaces to 736 °C. At 294 °C, still hot for solar arrays, it takes eight years (C).

**Radiation.** The tug spends 91 days of its climb between 1 000 and 8 000 km. Behind 4 mm of aluminium, electronics take up to 140 krad going up, 70 coming back (C, upper estimate) [FA09]. SMART-1 lost 7 % of its array power in 60 days there (M) [FA07]. At 5 to 20 % lost per crossing (S), half the power is gone after two to seven round trips (C).

**Depot in low orbit: second step.** Filling the air-brake tug for 2 t both ways takes four tanker flights and 27 days (C). That assumes 0.2 % lost a day; near Centaur's 2 % [FA39] it takes six. No transfer of cold propellant between two spacecraft was confirmed by September 2026 [FA35]. Xenon does not boil away, so the first depot is a simple tank.

**The runway helps.** The carrier can release near the equator. From 5° instead of 28.5°, the electric trip falls to 167 and 87 days (C).

## 3. The range

Masses C, endurance S.

| | Launch set | Small orbiter | Cargo orbiter | Electric tug | Robot servicer |
|---|---|---|---|---|---|
| **Job** | lifts all from a runway | long stays, inspection, tests | satellites, tanks, tugs; dead satellites home | moves loads between orbits | inspects, holds, refuels, repairs |
| **Payload, orbit** | 48 t to 66 km, 3.3 km/s | 2 t to 500 km | 5 t to 500 km | 2 t to 35 786 km | wherever the tug goes |
| **Endurance** | hours | 9 months, solar | 3 to 7 days, fuel cells | 3 round trips | 10 years |
| **Size** | 544 t at take-off; stage 23 t dry | 5.3 t dry, 23 t full | 10.4 t dry, 48 t full, 20 m long | 2.7 t dry, 50 kW | 1.4 t, two arms |
| **Shares** | same for both orbiters | engine, electronics, tiles | the same | body and port of the depot | arm, port, cameras |
| **Needs first** | engines, heat shield tests | launch set | small orbiter reused | array, thruster life test | capture of our own targets |
| **Order** | 1 | 1 | 2 | 3 | tests in 1, work in 3 |

The **depot**, step 4, is the tug's body without engines. Step 5 is a chemical tug, if customers pay for speed.

**Why the small orbiter first.** On the same rocket stage, 65 % full, it makes 153 t at release instead of 236 (C). The existing Roc aircraft is announced for 250 t [ROC]: it could lift early flights before our own carrier exists. Its owner has not been asked, and its span exceeds 80 m.

**Why two orbiters.** At 2 kW (S), fuel cells burn 134 kg in a week but 5.2 t in nine months. A 13 m² solar array replaces them (C).

**First trip up.** One cargo flight can carry tug, xenon and a 1.4 t servicer, one way (C). Both stay and work.

**The cargo orbiter keeps the tug alive.** Thrusters designed for 1 770 kg of xenon each [FA08] last 3.6 round trips (C), about as long as the arrays. At 2.7 t, the tug can ride home in the orbiter for new ones.

## 4. Robots on the ground

Work hours per flight: Shuttle over 750 000 (M) [LV03]; HL-20 study 1 486 (E) [AT12]; Falcon 9 booster unpublished, at most 1 700 to 6 800 from its cost (C) [LV28, EC21]. Our model allows 900, 10 300 or 157 000 (C).

Cost per flight in M$ at 200 flights, if robots cut labour (70 % of upkeep and half of the permanent staff, S):

| Case | today | -30 % | -60 % | -90 % |
|---|---|---|---|---|
| Low | 23.9 | 23.5 | 23.1 | 22.7 |
| Middle | 97.7 | 94.6 | 91.6 | 88.6 |
| High | 382 | 355 | 328 | 301 |

The robots are not priced. At 1 000 flights the middle case falls from 29.5 to 25.5: **flying more often saves far more than cutting hours**.

So design for people today and let robots take over when they can:

- every part comes out from outside, with one tool;
- connectors mate without being seen;
- every tile has a number and a scan, which fixed cameras can take now;
- nobody works near toxic propellants.

Nothing here depends on a robot that does not exist.

## 5. Weak points

1. **The 5 t margin.** With empty masses 10 % higher, payload falls to [4.0 t](architecture-comparison.md). Tug and xenon weigh 4.7 t.
2. **Tug life.** We found no result of the thruster life test planned for autumn 2026 [FA08]. Array losses are a range. Xenon supply was not studied.
3. **Five development bills.** Costs here cover the launch set and one orbiter only.
4. **Checks.** Our chemical tug carries 11 to 12 % less than NASA's design [FA01]. Errors are 2 % on a flown stage [FA02], under 0.1 % on a slow transfer [FA03], 3 % on the Shuttle's hottest wall with three assumed inputs.
