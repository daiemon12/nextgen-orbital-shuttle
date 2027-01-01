# Economics: can a reusable vehicle from an airport beat SpaceX on cost per flight?

Sources: EC01 to EC62 in `docs/economics-sources.tsv`; LV, A, OB and bracketed ids in `sources/*.tsv`. Every total comes from `calc/costs.py`. Money is in US dollars of 2027, converted with the US consumer price index CPI-U, November 2026 (EC01, EC02). M$ is a million, bn$ a billion. Status: **M** measured or paid, **A** announced by the maker, **E** estimate by someone else, **C** calculated here, **S** assumed here.

**Vehicle used.** Masses come from `calc/costs_inputs.tsv`, written by `calc/compare.py` for a payload of 5 t. The detailed figures use option R1b: a subsonic carrier aircraft that releases a small winged rocket stage and its orbiter. With published mass relations it is the only runway option lighter than the heaviest aircraft flown, 640 t. This is not a choice of architecture; section 6 gives the others.

## 1. Short answer

- **Reuse spreads the cost: right, and it is the main effect.** From 50 to 1 000 flights, the cost per flight falls 11 times in our middle case (C).
- **Parts are cheaper in 2027: right, but it is a small lever.** Parts at half price lower the cost per flight by 7 to 8 % up to 200 flights, and by 13 % at 1 000 (C, middle case). Development is the largest item, and in two of the three NASA estimates used here only 8 to 10 % of it is hardware (EC04).
- **The large lever is the way of working.** NASA's own cost model gave 3 977 M$ of 2010 for Falcon 9 done the agency's way. NASA then verified about 300 M$ really spent (EC04, EC24). No manufacturing case found here shows such a factor.

The vehicle passes the Falcon 9 list price per flight after about 70 flights with low values and 280 with middle values. Per kilogram it needs about 250 and 2 240, and it loses to Starship in almost every case.

## 2. What has to be beaten

| Target | Per flight | Per kg, full | Status and source |
|---|---|---|---|
| Falcon 9, list price 2026 | 74 M$ | 4 000 $ at 18.5 t | A, LV34, LV25; 4 000 also in EC26 |
| Falcon 9, cost "with everything", 2020 | 28 M$, so 36 M$ of 2027 | 1 970 $ | A, EC21 |
| Falcon 9, one more flight | 13.7 to 15 M$ | 740 to 810 $ | E, EC06; A, LV28 |
| Falcon 9, shared flight | | about 7 000 $ | [rideshare26] |
| Neutron, not flown yet | 70 M$, 55 before November 2026 | 5 400 $ at 13 t | A, EC60, LV44 |
| Starship, price in a customer's annual report | 90 M$ | 900 $ if 100 t are on board | EC19, LV22 |
| Starship, study with ten uses | | 133 to 233 $ | E, hypothetical, EC26 |
| Starship, company aim | | about 185 $ | A, LV22 |

A price is not a cost. Falcon 9 sells at about twice its full cost and five times the cost of its next flight. A rival that only beats 74 M$ can be answered by a price cut. Starship had flown 16 times by December 2026 and no ship had flown twice (LV35), so its aim is not a result.

## 3. Method and results

Cost per flight = development and vehicles spread over the flights, plus refurbishment, propellant, operations, insurance and lost vehicles. No profit, no tax.

| Input | Low | Middle | High | Anchor |
|---|---|---|---|---|
| Development, rocket stages | 3.1 bn$ | 11.9 bn$ | 27.9 bn$ | NASA 1994, 18 bn$ for an all-rocket vehicle [access94], scaled by mass, times the three ways of working of EC04 |
| Development, carrier aircraft | 0.6 bn$ | 1.5 bn$ | 3.7 bn$ | two new designs, 0.40 and 2.38 bn$ of 2010 [hls11] |
| One carrier aircraft | 280 M$ | 660 M$ | 1 570 M$ | same study; an A380 was listed at 446 M$ in 2018 (EC59) |
| Rocket structure, per kg | 2 000 $ | 8 000 $ | 40 000 $ | Falcon 9 booster 1 100 to 1 350 (C from EC06, LV24, LV25), F-35A 6 900 (EC07, EC25), orbiter Endeavour 61 000 (EC08, LV09) |
| Flights per orbiter | 200 | 100 | 40 | best flown 39 (LV30); S |
| Upkeep of the orbiter, share of its price per flight | 0.3 % | 1 % | 4 % | Shuttle labour alone about 2.6 % (C from LV03, EC08) |
| Permanent staff | 300 | 1 000 | 4 000 | S, at 250 000 $ a year each |
| Rocket stages lost per flight | 0.2 % | 1 % | 2 % | Shuttle 2 in 135 (LV07), Falcon landings 13 failed in 701 (LV26) |
| Years to fly 200 and 1 000 | 6 and 9 | 13 and 18 | 19 and 28 | Falcon family: 200 in 12.6 years (LV26, EC58); 1 000 extrapolated |

The other inputs are in the script, each with its mark. For comparison (C), Concorde cost 1.5 to 2.1 billion pounds by 1976 (EC22), so 16 to 22 bn$; Starship is above 15 bn$ and not finished (EC05).

**Cost per flight in M$, and per kg with the bay full (C)**

| Case | 10 flights | 50 | 100 | 200 | 1 000 | $ per kg at 10 | 100 | 1 000 |
|---|---|---|---|---|---|---|---|---|
| Low | 425 | 89 | 46 | 24 | 6.0 | 84 900 | 9 160 | 1 200 |
| Low, of which the carrier | 89 | 18 | 8.9 | 4.5 | 0.9 | 17 900 | 1 790 | 180 |
| Middle | 1 550 | 336 | 179 | 98 | 30 | 309 700 | 35 700 | 5 910 |
| Middle, of which the carrier | 216 | 43 | 22 | 11 | 2.2 | 43 300 | 4 330 | 430 |
| High | 4 150 | 1 030 | 614 | 382 | 182 | 831 000 | 122 900 | 36 400 |
| High, of which the carrier | 524 | 105 | 52 | 26 | 6.7 | 104 800 | 10 500 | 1 350 |
| Middle, money at 8 % a year | 2 370 | 560 | 312 | 175 | 51 | 473 600 | 62 400 | 10 200 |

Compare with 74 M$ and 4 000 $ per kg for Falcon 9, 90 M$ and 900 $ for Starship, and 185 $ announced. **At 10 flights the vehicle loses everywhere. At 100 it beats Falcon 9 per flight, with low values only. At 1 000 it beats it per flight with low and middle values, and per kilogram with low ones only.** Starship per kilogram stays ahead at all three.

**Where the money goes at 200 flights, M$ per flight (C)**

| Item | Low | Middle | High |
|---|---|---|---|
| Development | 19 | 67 | 158 |
| Vehicles | 1.8 | 6.3 | 33 |
| Refurbishment | 0.2 | 2.2 | 33 |
| Propellant | 0.2 | 0.6 | 1.5 |
| Operations | 2.9 | 17 | 100 |
| Insurance | 0.1 | 1.5 | 5.0 |
| Lost vehicles | 0.1 | 2.8 | 53 |

**What decides the answer.** One group of numbers moved from low to high, the rest in the middle (C):

| Group | Cost per flight at 100 flights | At 1 000 |
|---|---|---|
| Way of working (development bill of the rocket stages) | -49 to +90 % | -30 to +54 % |
| Permanent staff | -11 to +47 % | -17 to +71 % |
| Price of parts | -3 to +12 % | -14 to +60 % |
| Carrier aircraft, developed and bought | -7 to +18 % | -6 to +14 % |
| Lost rocket stages | -1 to +6 % | -8 to +35 % |
| Upkeep per flight | -1 to +5 % | -5 to +30 % |
| Flights per year | -7 to +7 % | -7 to +8 % |
| Propellant | under 1 % | -1 to +3 % |

The number of flights sold comes before all of them. The cases are two ends and a middle, not odds. Size changes the bill little: option R1b costs 78 M$ for 2 t and 103 M$ for 6 t (middle case, 200 flights), so a larger one is cheaper per kilogram.

## 4. Cheaper parts: what 2027 really changes

| Change | Case | Result | Status |
|---|---|---|---|
| Metal printing | Ariane injector head | 248 parts to 1, half the cost | A, A39 |
| Metal printing | RS-25 pogo accumulator | over 100 welds removed, cost -35 %, time -80 % | A, A30 |
| Metal printing | one NASA component | 18 months and 310 000 $, then 5 months and 125 000 $ | summary only, A37 |
| Printing and redesign, whole engine | RS-25 | 104.5 to 70.5 M$ of 2015, a third less; overhead not counted | NASA calculation, planned, EC09 |
| Flow forming | stiffened tank barrel, 3 m | cost up to -50 %, mass -10 % | projection, A47, A45 |
| Composites, placed by machine | 5.5 m hydrogen tank | cost -20 to -25 % | summary only, EC49 |
| Commercial electronics | space processors | about 1 000 times cheaper than hardened ones | stated in a paper, EC51 |
| Electric actuators | replace hydraulics | removes about 20 h of powered checks per turnaround; no price found | OB01 |

One part gains 35 to 50 %. A whole engine gains a third. Composites also have a counter-example: the 787 programme cost about 32 bn$ against a plan of 5 to 7 (EC50, summary only).

**For the argument.** Printing needs no tooling, and reuse kills the series: 1 000 flights need 1 to 4 rocket stages and 5 to 10 orbiters (C, low and middle), so there is little learning to count on. Printing also shortens each test and redesign loop. In a lean programme hardware weighs more: about a third of the 443 M$ estimate (two test units, EC04). There, parts at half price bring 16 to 18 % (C, low case).

**Against it.** Even parts at a tenth of their price save 12 to 14 % up to 200 flights in the middle case (C). Cheaper methods leave these unchanged:

- **Tests and certification.** NASA's standard for printed flight parts asks for witness specimens, proof tests and full inspection (A01).
- **Work around the part.** About 70 % of the cost of a printed part can lie before and after the build (A02).
- **First-unit errors.** One printed copper chamber was lost to degraded material while its sister ran 51 starts (A36, summary only). A composite first-stage tank for Neutron burst in a pressure test in January 2026 (LV43).
- **Upkeep.** Nearly 30 % of Shuttle turnaround work was unplanned repair (LV01). Price per part does not predict it.

## 5. What the old studies got wrong, and right

| Subject | Study | Result | Verdict |
|---|---|---|---|
| Shuttle cost per flight | 10.5 M$ of 1971 (EC20), so 87 M$ | 1.5 bn$ of 2010 over the whole programme (LV17), so 2.3 bn$ | wrong, 27 times |
| Shuttle flight rate | 57 a year (EC47) | 135 flights in 30 years (LV10) | wrong, more than 10 times |
| Shuttle development | 5.15 bn$ of 1971 (EC20), so 43 bn$; judged 30 to 50 % too low at the time (EC48) | slight overrun (EC20) | about right |
| Number of flights to break even, full reuse | 506, money at 10 % (EC47) | our range, money free: 70 to 280 | hundreds in both |
| Falcon 9 development, by the agency's model | 3 977 M$ (EC04) | about 300 M$ (EC24) | wrong, 13 times too high |

The last line supports the project lead: the agency model overstated what a small, integrated team spends. Part of that gap is corrected data and parts taken from Falcon 1 (EC04). The first lines warn against the opposite error. The Shuttle missed its cost on flight rate and work per flight, not on the price of its parts.

## 6. What an airport launch is worth, and what it costs

**Worth, per flight**

- **No fixed pad.** The Ariane 6 complex was a 600 million euro contract in 2015 (EC34), so about 0.9 bn$ (C, 1.11 dollars per euro assumed). That is 4.7 M$ over 200 flights, 0.9 M$ over 1 000.
- **Weather.** At Cape Canaveral, weather touches 24 % of countdowns (EC35), and a late Shuttle scrub cost about 0.5 M$ in 2011 (EC36). So at most 0.2 M$ per flight (C). Lightning, icing and crosswind still apply on a runway.
- **Any inclination.** A carrier can fly to the right latitude and out to sea. The value is a second pad avoided, again 0.9 bn$, and dates that customers can choose. No published price for that was found.

**Cost, against the vertical benchmark A with the same payload and rules (C, M$ per flight, middle case, no pad counted)**

| Option | Structure | Take-off, t | 200 flights | 1 000 flights | Vertical A, 200 and 1 000 |
|---|---|---|---|---|---|
| R1b, subsonic carrier, rocket stage, orbiter | as published | 544 | 98 | 30 | 85 and 27 |
| R1b, subsonic carrier, rocket stage, orbiter | 30 % lighter | 421 | 86 | 26 | 74 and 23 |
| R3, turbojet and ramjet stage | 30 % lighter | 412 | 207 | 63 | 74 and 23 |
| R4a, winged rocket stage | 30 % lighter | 521 | 158 | 50 | 74 and 23 |

"30 % lighter" means structures 30 % below the published relations, an assumption. The other cases are heavier than any aircraft flown (R3 and R4a as published, R2 and R4b even 30 % lighter) or do not close (R1, R2, R4b as published, R1 in both).

- **With a subsonic carrier, the runway comes close to paying for itself.** It costs 12.5 M$ more per flight than the vertical pair at 200 flights and saves about 5. This holds only if the carrier stays a simple, single-purpose aircraft: an A380 programme, 15 billion euros (EC59), would add about 118 M$ per flight (C).
- **With a fast or rocket first stage, it does not.** The gap is 84 to 133 M$ per flight at 200 flights.
- **Noise.** The limit for airliners is 106 EPNdB at flyover (EC42). A carrier with airliner engines should stay near it (S). Afterburning jets do not: scaled from Concorde, 119.5 EPNdB (EC43), option R3 reaches about 125 (C).
- **Hydrogen.** R1b buys 6.5 t per flight, 2 road tankers (C, EC28), and R3 25 t.
- **Explosive distance.** The US table gives at least 380 m to the public and 230 m to a traffic route for the oxygen and hydrogen of R1b (C from EC40). With methane counted like kerosene, which the table does not say, 538 m. Some distances were waived at Mojave in 2004 (EC41).
- **Permits.** At most 0.0001 expected casualty per launch and per re-entry (EC37). No civil aircraft may fly supersonic over US land without authorisation (EC38); a rule that would allow it below 5.3 Pa is only proposed (EC39).

**Three precedents, all with small expendable rockets.** Pegasus has flown 43 satellite missions since 1990 from a converted airliner; NASA paid 56.3 M$ for one in 2014 (EC61), for about 0.45 t at most (EC62). Virgin Orbit used a modified Boeing 747, lost two of six flights, never reached its rate, and closed in 2023 (EC46). Stratolaunch built its own carrier and ended its rockets in January 2019, before the aircraft first flew (EC62); no audited cost was found. Only the last one had a large carrier to pay for. What all three lacked is flight rate.

## 7. What would have to be true

**To beat Falcon 9 at its price, 74 M$ per flight.** About 280 flights with middle values, or 70 with all values low. At 200 flights it takes one thing: a development bill under 9 bn$, the rest in the middle (C).

**To beat Falcon 9 for good, below 15 M$ per flight.** Over 1 000 flights, it takes development of the rocket stages near 3.1 bn$, 300 permanent staff and parts at the low prices above, the rest in the middle: 11.5 M$ (C). At 200 flights it is out of reach, even with everything low. This assumes a winged orbiter whose upkeep per flight is 1 % of its price; no example was found.

**To beat Starship.** At the contract price, 900 $ per kg means 4.5 M$ per flight of ours. It takes about 1 520 flights with all values low, and never happens with middle values (C). Starship loses this advantage only when it flies part empty. At 90 M$ per launch, it costs more per kilogram than our low case (1 000 flights) below 75 t on board, and than our middle case below 15 t (C). The announced aim of 185 $ per kg means 0.9 M$ per flight. Our low case never goes below 2.3 M$, even with development paid by someone else (C): not possible at this size, whatever the parts cost.

## 8. The one market

The market is **whole flights for batches of about 1 to 5 t, to an orbit and a date chosen by the customer, for operators who compete with Starlink or cannot get a seat.**

Why it exists:

- Starlink took about 79 % of Falcon 9 missions in 2026 (EC31, summary only). Shared flights are booked through 2028 and Falcon 9 may retire around 2030 (EC56).
- Customers pay for their own flight. Rocket Lab earned 8.5 M$ per launch in 2025 (EC33) for about 0.3 t [electron22], so about 28 000 $ per kg, four times the shared price. It raised Neutron from 55 to 70 M$ before its first flight and booked eight missions in one quarter (EC60).
- Amazon bought 120 more launches in December 2026 for 2029 and later (EC32). Analysts expect nearly 41 000 satellites from 2026 to 2034 (EC29), and launch prices are rising (EC30).

The price to hold is 35 M$: 5 t at the shared price of 7 000 $ per kg. It takes about 140 flights with low values and 770 with middle ones (C).

Why it is narrow: 1 000 flights in 18 years are 54 a year, so 272 t. In 2025, all launchers outside SpaceX carried about 500 to 1 000 t (C from EC52 and EC53, which disagree on the world total). The vehicle would need a quarter to a half of that market. With 200 flights in 13 years it needs 80 t a year, but then development must stay near 5 bn$.

Rate is worth money: Rocket Lab's cost per launch fell from 7.0 to 4.8 M$ while it went from 10 to 21 launches a year (M, EC33).

## 9. Weak points of this page

- Masses are calculated, not weighed, and the calculation is still moving (inputs of 1 January 2027, 12:03).
- The development bill rests on one 1994 estimate scaled by the square root of dry mass (S), and the carrier on one 2011 study that assumes mature technology.
- Falcon 9 and Starship costs are statements or estimates. No audited cost per launch was found.
- The upkeep of a winged orbiter in 2027 is unknown. It is the first thing to test on a small vehicle.
- No sourced price was found for electric actuators, large low-cost jet engines, or insurance on a new reusable vehicle.
