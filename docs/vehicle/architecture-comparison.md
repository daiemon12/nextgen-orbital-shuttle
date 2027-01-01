# Which way to leave a runway? Six options compared by calculation

We want an uncrewed shuttle that takes off from an airport runway, leaves satellites in orbit, and lands on a runway with every part reused. This page compares the ways to do it, with the same rules for all.

**Every result on this page is calculated.** Nothing was simulated in detail or tested. Programs, sources and checks are in [calc/](../../calc/README.md); ids in brackets are listed there. 1 t = 1 000 kg. First version: 1 January 2027.

**Added the same day:** the [reference concept](reference-concept.md) adds family D, an aircraft with the line of the SR-71. Its option D3, a Mach 4 aircraft with the rocket stage of R1b, lifts 7.4 t at 575 t with the same rules, against 5.3 t for R1b. With its engines drawn part by part, it also gives 5.3 t. The text below compares the first seven options.

## 1. The answer

1. **With published mass figures, one option carries a useful payload from an airport: a large subsonic aircraft that carries a small winged rocket stage with the orbiter on it.** With 5 t of satellites to 500 km it weighs 544 t at take-off. An A380 weighs 575 t.
2. **Its limit is about 5.3 t of payload** at 575 t and 80 m of span. At 640 t, the heaviest aircraft that ever flew, it is 6.0 t, with a span that many airports refuse. 10 t does not fit, with any option and published mass figures.
3. **The margin is thin.** With all empty masses 10 % higher the payload falls to 4.0 t, with 20 % to 2.8 t. If the rocket stage and the orbiter are as heavy as the heaviest published designs, 0.9 t is left, even at 640 t.
4. **The turbojet and ramjet first stage, our starting idea, loses.** With the same mass figures it lifts 0.9 t at 575 t. It needs structures about 20 % lighter to lift 5 t at 640 t, and 30 % lighter to equal the carrier aircraft.
5. **The vertical rocket stays far lighter**: 32 t of dry mass for 5 t of payload, against 263 t. The runway has a price, and most of it is the carrier aircraft.
6. **An airport without hydrogen can still work.** With methane in both rocket stages the payload falls from 5.3 to 4.3 t. With kerosene in both it is 3.9 t, and oxygen is the only liquefied gas to bring.

This is a direction, not a proof. The mass relations miss vehicles that flew by up to 31 %, and paper studies by up to 56 %, in both directions (section 4).

## 2. The options

| Code | First part of the climb | Then | Result for 5 t, with published mass figures |
|---|---|---|---|
| A | rocket, vertical take-off | orbiter | benchmark only: it does not use a runway |
| R1 | subsonic aircraft to 9.5 km and Mach 0.82 | orbiter alone | **does not close**: no size reaches orbit with a payload |
| **R1b** | same aircraft | winged rocket stage to 3.3 km/s, then orbiter | **fits an airport, up to 5.3 t** |
| R2 | turbojet stage to Mach 2 to 2.9 | orbiter | **does not close** |
| R3 | turbojet and ramjet stage to Mach 4 to 5.5 | orbiter | closes, far too heavy for an airport |
| R4a | winged rocket stage from the runway | orbiter | closes, far too heavy for an airport |
| R4b | same, with turbojets for climb and return | orbiter | **does not close** |

R1b was not in the original list. We added it when R1 failed: the orbiter alone had to do too much. It is not a new idea. A NASA and DARPA study of 2011 also ranked a subsonic carrier with a reusable rocket first for the medium term, ahead of the turbojet and ramjet carrier, in a group it called nearly equal [CC04] (as read in our [note on these engines](../propulsion/combined-cycle-airbreathing.md)).

All options use the same winged orbiter rules: three engines, heat shield, landing gear, landing with its payload after a failed mission, 10 % of growth margin, 1 % of speed in reserve and 1 % of propellant left in the tanks.

## 3. What an airport allows

| Limit | Value used | Where it comes from |
|---|---|---|
| Take-off mass | 575 t every day, 640 t as a record | A380; An-225 [A380, AN225] |
| Span | 80 m | largest usual airport class, code F [CODEF, not opened; A380] |
| Runway | 3 000 to 4 000 m | requirement of the project |
| Load on one main wheel | 26.4 t | Boeing 777-300ER, among the hardest airliners on a pavement [ACN], C |
| Width of the landing gear | 14 to 16 m, outer wheels | code F [CODEF, not opened]; not checked, no gear is drawn yet |
| Tyre speed | 105 m/s; Concorde 125 m/s | highest usual airliner rating, 235 mph [TYRE] |

What the heaviest aircraft used:

| Aircraft | Take-off mass | Empty | Carried outside | Span | Wheels | Runway |
|---|---|---|---|---|---|---|
| Antonov An-225, one built, destroyed in 2022 | 640 t | 285 t | up to 200 t, on its back | 88.4 m | 32 | 3 500 m |
| Stratolaunch Roc, one built, in service | 590 t (design) | 227 t | up to 250 t, under the wing | 117 m | 28 | 3 700 m |
| Airbus A380, in airline service | 575 t | 285 t | nothing | 79.75 m | 22 | 3 000 m |
| **R1b carrier, 5 t of payload** (calculated) | **544 t** | **229 t** | **236 t** | **78 m** | **20 main** | **2 700 m** |

- **Mass and load: inside what was designed, beyond what we know was flown.** We found no flight of either aircraft with its full outside load. The An-225 did carry 254 t inside [AN225].
- **Two existing designs bracket it.** With the same rocket stages, the 250 t of Roc would give 5.4 t of payload and the 200 t of the An-225 4.1 t. But Roc is 117 m wide: it cannot use an ordinary airport.
- **Wheels.** With 20 main wheels like an A380, each carries 25 t. That is under the 26.4 t of a 777-300ER and the 26.7 t of an A380, which use ordinary large airports every day. Only the load per wheel was compared, not the full pavement rating.
- **Take-off speed.** 79 m/s, well under the tyre limit. R3 and R4a need 99 m/s.
- **Runway.** Our 2 700 m is a simple estimate. The real aircraft above need 3 000 to 3 700 m: plan for these.
- **"Any airport" means any airport that takes an A380.** That is a much shorter list than all airports.

## 4. How far to trust the method

One point with a mass flies over a round, turning Earth, with gravity, drag and engine thrust by altitude and Mach number. Part masses come from published statistical relations. The size grows until the payload closes.

| Check | Calculated against published |
|---|---|
| Saturn V, Apollo 11, mass in orbit | -3 % |
| Falcon 9, payload, four cases | +6 to +13 % |
| NASA air-launched rocket (paper study) | +7 and -8 % |
| NASA Beta II, turbojet and ramjet (paper study), dry masses copied | take-off mass 0 %, orbiter -7 % |
| Dry mass of five stages and aircraft that flew | -31 to +31 % |
| Dry mass of five paper studies | -38 to +56 % |

**The flight part passes, but not at the first try.** Limits were set before the first run: 5 % on Saturn V, 15 % on Falcon 9. Three runs failed, with Falcon 9 payloads up to 36 % too low, because the search for the steering law stopped too early. The fourth passed once the search was repaired; no coefficient was adjusted. The errors on Falcon 9 are now all on the generous side. **The mass part is the weak one.** So we do not only ask "what does it weigh?" but also "how light must it be to fit?"

## 5. Sizes

Hydrogen and oxygen orbiter, methane and oxygen in the rocket first stages, Jet A in the jets, 500 km, due east from 28.5° of latitude. "Structure 0.70" means 30 % lighter than the published relations, which nobody has shown on such vehicles.

**5 t of payload**

| Option | Structure | Take-off | Dry, first stage | Dry, orbiter | Dry, all | Separation | Airport |
|---|---|---|---|---|---|---|---|
| A | 1.00 | 352 t | 20 t | 12.0 t | 32 t | 2.9 km/s | pad needed |
| **R1b** | 1.00 | **544 t** | 229 t carrier + 23 t stage | 10.4 t | 263 t | 3.3 km/s | **fits** |
| R3 | 1.00 | 2 268 t | 1 353 t | 71.6 t | 1 425 t | Mach 5.5 | 3.5 times the heaviest aircraft |
| R4a | 1.00 | 2 473 t | 883 t | 50.6 t | 933 t | 1.3 km/s | 3.9 times the heaviest aircraft |
| R1, R2, R4b | 1.00 | does not close | | | | | |
| A | 0.70 | 267 t | 14 t | 8.5 t | 22 t | 2.9 km/s | pad needed |
| R1b | 0.70 | 421 t | 177 t + 15 t | 7.7 t | 200 t | 3.3 km/s | fits |
| R2 | 0.70 | 1 614 t | 820 t | 67.5 t | 887 t | Mach 2.9 | too heavy |
| R3 | 0.70 | 412 t | 172 t | 23.8 t | 196 t | Mach 5.5 | fits |
| R4a | 0.70 | 521 t | 115 t | 17.0 t | 132 t | 1.6 km/s | fits |
| R4b | 0.70 | 1 225 t | 415 t | 16.0 t | 431 t | 1.7 km/s | too heavy |
| R1 | 0.70 | does not close | | | | | |

**10 t of payload:** A weighs 613 t. R1b weighs 981 t, and even at 0.70 it weighs 751 t. R3 and R4a do not close at 1.00 and weigh 752 and 982 t at 0.70. No option fits.

**Why the jets lose.** A rocket stage drops its weight as it burns. A jet stage carries wings, gear and engines sized for the full load, and leaves the orbiter at 1.2 to 1.7 km/s with 7 km/s still to find. The orbiter then grows, and the first stage with it.

**Separation speed of R3** (5 t, structure 0.70): 673 t at Mach 4, 565 at Mach 4.5, 480 at Mach 5, 412 at Mach 5.5. Faster is lighter every time. But no turbojet and ramjet engine has flown above Mach 3.2 (see [combined-cycle-airbreathing.md](../propulsion/combined-cycle-airbreathing.md)).

## 6. R1b in detail

**The flight, for 5 t**

1. The carrier takes off from the runway with 236 t outside, and flies 731 km away from the airport, opposite to the launch direction. That takes about 35 t of fuel out of 79 t, both ways.
2. At 9.5 km and Mach 0.82 it releases the rocket stage with the orbiter. This is the cruise of an airliner (assumed). The designers of the Soviet MAKS planned slower: 195 to 217 m/s near 8.2 to 8.6 km, or Mach 0.64 to 0.71, already climbing at 32 to 38° [OD040 to OD045]. With that release the payload at 575 t is 5.0 to 5.1 t instead of 5.3. The stage lights its engines, pulls up at 2 g at most and climbs.
3. At 66 km and 3.3 km/s (Mach 10.7) the stage has burnt 164 t of propellant and lets the orbiter go.
4. The orbiter burns 31 t of hydrogen and oxygen, reaches 500 km, releases the satellites.

**How each part comes back to a runway**

| Part | Return | At landing | Not solved yet |
|---|---|---|---|
| Carrier aircraft | flies back | empty, like an airliner | releasing 236 t at once |
| Rocket stage, 26 m long, 142 m² of wing | no engine: falls back into the air, glides to the airport it left, 731 km from the release point | 23 t, about 61 m/s | heating at Mach 10.7; one try only |
| Orbiter, 20 m long, 44 m² of wing | brakes by 130 m/s, re-enters, glides | 15 t with its payload, about 90 m/s, stops in about 1 600 m | waiting for an orbit that passes near the airport; heat shield upkeep |

The distance of 731 km explains the choice of the release point: the stage falls toward home. This clashes with [the mission requirement](../../requirements/mission.md), which wants the rockets lit over the sea and a landing at the same airport. For a launch to the east, an airport on an east coast would release over land, and one on a west coast would send the orbiter over land. The other way is to land the stage at a second airport and bring it back. **This has to be settled with the choice of airport.**

**How large can it be?**

| Payload | Take-off | Released | Span | Main wheels | Airport |
|---|---|---|---|---|---|
| 2 t | 268 t | 116 t | 54 m | 10 | fits |
| 3 t | 363 t | 157 t | 63 m | 13 | fits |
| 4 t | 455 t | 197 t | 71 m | 16 | fits |
| 5 t | 544 t | 236 t | 78 m | 20 | fits |
| **5.3 t** | **575 t** | | **80 m** | **21** | **the edge, every day** |
| 6.0 t | 640 t | | 84 m | 23 | mass of the record aircraft, span too large |
| 8 t | 808 t | 350 t | 95 m | 29 | no |
| 10 t | 981 t | 425 t | 104 m | 35 | no |

**If the empty masses are higher**

| Change | Take-off with 5 t | Payload at 575 t | Payload at 640 t |
|---|---|---|---|
| as calculated | 544 t | 5.3 t | 6.0 t |
| carrier +10 % / +20 % | 567 / 590 t | 5.0 / 4.8 t | 5.7 / 5.5 t |
| rocket stage +10 % / +20 % | 572 / 603 t | 5.0 / 4.6 t | 5.7 / 5.3 t |
| orbiter +10 % / +20 % | 630 / 741 t | 4.4 / 3.6 t | 5.0 / 4.1 t |
| **all three +10 %** | 690 t | **4.0 t** | 4.5 t |
| **all three +20 %** | 890 t | **2.8 t** | 3.3 t |

**The orbiter decides.** It is only 4 % of the dry mass, yet 10 % more on it costs more payload than 20 % more on the carrier. Its dry mass is the first thing to design, and the first to prove.

## 7. What changes the order of the options

Yardstick: the largest structure factor that still fits under 640 t. Above 1, the option fits even with heavier structures than published. Below 1, it must be lighter.

| Case | R1 | R1b | R2 | R3 | R4a | R4b |
|---|---|---|---|---|---|---|
| 2 t of payload | 0.41 | **1.73** | 0.65 | 0.94 | 0.95 | 0.75 |
| 5 t of payload | no | **1.16** | 0.54 | 0.82 | 0.76 | 0.57 |
| 8 t | no | **0.73** | 0.45 | 0.71 | 0.62 | 0.45 |
| 10 t | no | 0.49 | 0.39 | **0.65** | 0.53 | 0.37 |
| 15 t | no | no | no | **0.51** | 0.36 | no |

At 5 t we changed 23 inputs one at a time: drag, impulse, engine thrust and mass, thrust lost at the hand-over, heat shield, growth margin, reserves, orbit, separation speed. **R1b stays first in every case, and R3 second.** The full table is printed by `compare.py vary`. The cases that hurt R1b most:

| Change, 5 t | Factor of R1b |
|---|---|
| orbiter must supply 500 m/s more | 0.89 |
| growth margin 25 % instead of 10 and 15 % | 0.92 |
| polar orbit | 0.93 |
| heat shield 40 % heavier | 1.01 |
| separation kept under 2.5 km/s | 1.02 |
| for comparison, a case that helps: orbit of 300 km at 53°, as in the earlier study | 1.20 |

Thrust lost at the hand-over from turbojet to ramjet hardly matters: R3 goes from 0.80 to 0.83.

**What does change the order**

- **Payload.** Above about 7 t (at 575 t) or 8 t (at 640 t) the carrier aircraft becomes too large, and R3 passes in front. But it then needs structures 30 % or more lighter than published.
- **Structures 30 % lighter.** At 0.70, R3 and R1b lift the same: 7.3 t at 575 t.
- **Very light designs.** With the dry masses of the two most optimistic studies (NASA Beta II and Interim HOTOL), R3 would lift 16 t at 640 t and R1b 10 t. With those of the heaviest, R1b lifts 0.9 t and all the others nothing.

So the jet and ramjet stage is not dead. It wins if somebody shows a much lighter structure on a real, large part.

## 8. Propellants, seen from the airport

Payload at 575 t, published mass figures:

| Orbiter / rocket stage | R1b | R3 (Jet A below) | To bring to the airport for R1b |
|---|---|---|---|
| hydrogen / methane | 5.3 t | 0.9 t | oxygen, methane, hydrogen |
| hydrogen / kerosene | 5.0 t | 0.9 t | oxygen, hydrogen |
| methane / methane | 4.3 t | 0.8 t | oxygen, methane |
| kerosene / kerosene | 3.9 t | 0.8 t | **oxygen only**, with rocket-grade kerosene |

- **Burnt by R1b with 5 t** (hydrogen and methane case): 79 t of Jet A, 155 t of oxygen, 37 t of methane, 4.5 t of hydrogen, 1.6 t of storable propellant.
- **Hydrogen is a small need here.** 4.5 t burnt, about 6.5 t bought with losses: two road tankers ([cost study](../economics.md)). A hydrogen plant at the airport is not needed to start.
- **Hydrogen in the ramjets of R3** instead of Jet A raises its factor from 0.82 to 0.85: a small gain for much more hydrogen.
- **Not solved:** about 200 t of oxygen and fuel leave the runway, hung outside an aircraft. The mission requirement asks for at least 540 m to the public: no airline terminal next to it.
- **Noise:** the rockets light at 9.5 km, far from the airport. At take-off, R1b has the engines of a very large airliner. R3 needs afterburning turbojets with a thrust of 0.6 times its weight, and R4a lights rockets on the runway. No noise was calculated here; the cost study estimates R3 near 125 EPNdB, above Concorde.

## 9. Flight rate and cost

Masses from this page, prices and rules from [the cost study](../economics.md), run on 1 January 2027. Its three cases move all prices together: they are two ends and a middle, not odds. US dollars of 2027, published mass figures unless noted.

| Vehicle | Per flight at 200 flights, low / middle | Per kg at 200 flights | Per kg at 1 000 flights |
|---|---|---|---|
| R1b, 2 t | 19 / 78 million | 9 600 / 39 000 $ | 2 420 / 11 700 $ |
| R1b, 4 t | 23 / 92 million | 5 640 / 23 000 $ | 1 420 / 6 920 $ |
| **R1b, 5 t** | 24 / 98 million | 4 780 / 19 500 $ | 1 200 / 5 910 $ |
| R1b, 6 t | 25 / 103 million | 4 200 / 17 200 $ | 1 060 / 5 220 $ |
| A, 5 t (benchmark) | 19 / 85 million | 3 800 / 17 000 $ | 990 / 5 330 $ |
| R3, 5 t, structure 0.70 | 50 / 207 million | 9 910 / 41 400 $ | 2 370 / 12 700 $ |
| R4a, 5 t, structure 0.70 | 36 / 158 million | 7 240 / 31 500 $ | 1 760 / 9 920 $ |
| Falcon 9 today, list price / one more flight | 74 / 15 million | 4 000 / 810 $ | |

- **Size.** Cost per kilogram falls as the vehicle grows, so the best size is the largest one that fits: about 5 t.
- **When hardware stops dominating.** For R1b with 5 t, the vehicles cost less per flight than the running costs after about 53 flights (low case) or 9 (middle). With development included it takes about 1 380 flights in the middle case. The low case needs more, 3 020, because its running costs are very small. At 50 flights a year, 1 380 flights take 28 years. **Development, not the vehicles, is the cost to spread.**
- **Against SpaceX.** Per flight, the cost study finds R1b under the Falcon 9 list price after about 70 flights (low case) or 280 (middle). Per kilogram it does not beat the cost of one more Falcon 9 flight in the middle case. Per kilogram it reaches the Falcon 9 list price after about 250 flights (low) or 2 240 (middle). Falcon 9 lifts about 3.5 times more, to a lower orbit.
- **The vertical rocket stays cheaper in every case.** R1b costs 7 to 26 % more per flight with the same payload, launch pad not counted.

**Flights needed before hardware costs less, per flight, than running the system** (5 t, low / middle case; "never" means not within the 5 000 flights searched)

| Option, structure | Vehicles alone | Vehicles and development |
|---|---|---|
| R1b, as published | 53 / 9 | 3 020 / 1 380 |
| A, as published (benchmark) | 4 / 3 | 2 500 / 1 260 |
| R3, as published | 520 / 101 | never / 1 360 |
| R4a, as published | 380 / 86 | never / 1 460 |
| R1b, 0.70 | 47 / 8 | 2 700 / 1 200 |
| R2, 0.70 | 460 / 89 | never / 1 640 |
| R3, 0.70 | 119 / 21 | never / 2 040 |
| R4a, 0.70 | 31 / 10 | 4 500 / 1 840 |
| R4b, 0.70 | 320 / 59 | never / 2 120 |

A low number is not good news by itself: R3 as published gets there early only because running it costs so much. R1 does not close, so it has no cost. The masses by part, engine counts and propellants are in [calc/costs_inputs.tsv](../../calc/costs_inputs.tsv). Flights per airframe and per engine are set in the cost study and can be replaced there.

## 10. Gaps with the earlier study

[mission-and-architecture.md](../propulsion/mission-and-architecture.md) was written by another author from published studies. It was read only after the first results of this page. Before that, we had read its companion note on jet and ramjet engines and the NASA Beta II reports, so the two are not fully blind to each other.

| Subject | Earlier study | This page | Why |
|---|---|---|---|
| Best option with a runway | turbojet and ramjet stage, Mach 4 to 5.5 | carrier aircraft with a rocket stage | a subsonic carrier was not among its ten options |
| Vertical rocket, 10 t | 395 to 620 t | 460 to 613 t | agreement |
| Its dry mass | 50 to 89 t | 36 to 54 t | its empty first stage is 8 to 9 % of take-off mass, ours about 5 %, Falcon 9 about 4 % |
| R3, 10 t | 300 to 705 t | does not close at 1.00; 1 427 t at 0.85; 752 t at 0.70 | see below |
| Payload of R3 at about 680 t | 9 to 33 t | 1.0 t at 640 t; 8.4 t at 0.70 | same reasons |
| Speed to supply, staging plus orbiter | 9 000 m/s, ±400 | about 8 500 m/s at Mach 5.5 | our flight is the more generous one; 500 m/s more is tested in section 7 |
| Separation Mach | 5.5 better than 4 | same | agreement |
| Flights for a runway vehicle to become cheaper than the vertical one | 1 000 or more | not reached at 1 000, in any case | other prices; ours has no pad cost |

**R3 with 10 t, one rule changed after the other** (take-off mass in t):

| Rules | Structure 1.00 | 0.85 | 0.70 |
|---|---|---|---|
| this page | does not close | 1 427 | 752 |
| orbit of 300 km at 53° | does not close | 1 301 | 705 |
| and no flight reserve | 2 276 | 944 | 569 |
| and hydrogen in the ramjets | 1 741 | 801 | 495 |

With its rules and light structures we find its range again. The rest of the gap is dry mass: for the same propellant, our orbiter at 0.70 weighs as much as its heavy case (36 t empty), and 48 % more at 1.00 (81 t against 55 t). Our jet stage is 44 to 61 % of take-off mass where it uses 25 to 44 %. Both studies may be wrong: no such orbiter has flown.

## 11. What would change the answer

1. **The dry mass of the orbiter.** 20 % more takes away a third of the payload. 30 % less on all structures brings the ramjet stage level with the carrier.
2. **The carrier aircraft.** We found no flight with 236 t carried outside. If that fails, no option is left with published mass figures.
3. **The payload.** If 10 t is required, no option fits an ordinary airport with published mass figures. The choice is then between a larger special runway and two flights.
4. **The return of the rocket stage** from Mach 10.7, without an engine. Kept under 2.5 km/s, 5 t only just fits under 640 t.
5. **The airport.** Accepting 88 m of span, like the An-225, gives 6.0 t instead of 5.3.

**Next steps:** the dry mass of the orbiter part by part, then the heating of the stage and of the orbiter, then the release from the carrier. A second author should redo the R1b sizing with other mass relations.
