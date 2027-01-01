# Mission requirement

What the vehicle must do, and the numbers it must reach. Two points are fixed by the project lead: take-off and landing on an ordinary airport runway, and a lower cost per flight than SpaceX through reuse. Reasons and calculations: `docs/economics.md` and `calc/costs.py`. Sources: EC in `docs/economics-sources.tsv`; LV and bracketed ids in `sources/*.tsv`. Money in US dollars of 2027. **A** announced, **M** measured, **E** estimate, **C** calculated here, **S** choice made here, to be confirmed.

## 1. Mission

| Item | Requirement | Why |
|---|---|---|
| Cargo | satellites in large numbers, no crew | fixed by the project lead |
| Payload | 5 t to 500 km, the case of `calc/compare.py`; to be confirmed | option R1b reaches the 575 t of an A380 with about 5.3 t, using published mass relations (C) |
| Inclinations | any, from one airport, by flying to the right latitude over the sea | orbits and dates that shared flights do not offer |
| Reuse | every stage, every flight | no stage, tank or fairing thrown away |
| Flights | 200 in ten years, then 50 a year | at 50 flights the middle case costs 336 M$ per flight (C) |
| Turnaround | 9 days at most at first, 3 days as the aim | best Falcon 9 reflight: 9 days, M (LV29) |

## 2. Airport, both ways

| Item | Requirement | Reference |
|---|---|---|
| Runway | 3 000 to 4 000 m, take-off and landing, with a rejected take-off inside it | Stratolaunch Roc, 590 t, needs 3 700 m (EC45) |
| Take-off mass | 575 t at most; 544 t calculated for option R1b | Airbus A380, 575 t (EC54) |
| Pavement | load per wheel no higher than an airliner in daily service | checked in `calc/airport.py` |
| Noise | measured and declared; aim 106 EPNdB at flyover | limit for airliners 106 (EC42); Concorde 119.5, M (EC43); afterburning jets of option R3 about 125 (C) |
| Oxygen and fuel on site | no storage beside the terminal; loaded vehicle at least 540 m from the public and 320 m from a traffic route (C, methane counted like kerosene, S) | US explosive tables (EC40); case of Mojave (EC41) |
| Hydrogen supply | road tankers, 2 per flight for option R1b (C) | 3.6 t per tanker (EC28) |
| Airspace | closed corridor to the sea, short and repeatable; aircraft-like flight until it is reached; rockets lit over the sea | S |
| Overflight | no supersonic flight over land on the way out; the return path is to be agreed with the authority | US rule for civil aircraft (EC38); change only proposed (EC39) |
| Range safety | 0.0001 expected casualty at most per launch and per re-entry; individual risk one in a million; the vehicle ends its flight by itself if it leaves the corridor | US rule (EC37); last point S |
| Return | landing at the same airport, with a second airport always in reach | Huntsville airport holds a US licence for orbital landings (EC55) |

An ordinary airport here means its runway, taxiways and control tower. It does not mean that airline traffic goes on beside a loaded vehicle: the distances above decide that. A coastal airport with few neighbours is the realistic first choice.

## 3. Cost targets

All targets hold together at 200 flights. The budget gives 39 M$ per flight: development 25 (carrier 3), vehicles 3.5, refurbishment 1.5, propellant 0.6, operations 6, insurance 1, lost vehicles 1.4.

| No | Target | To reach | Published figure to beat | Source |
|---|---|---|---|---|
| C1 | Full cost per flight, development included, at 200 flights | 40 M$ | 74 M$, Falcon 9 list price, A; 70 M$, Neutron, A | LV34, EC60 |
| C2 | Cost of one more flight | 10 M$ | 13.7 to 15 M$, Falcon 9, E and A | EC06, LV28 |
| C3 | Cost per kg, bay full | 8 000 $ at 200 flights, 3 500 $ at 1 000 | 28 000 $ on Electron, C; 7 000 $ shared and 4 000 $ on a full Falcon 9 | EC33, [electron22], [rideshare26], LV34, LV25 |
| C4 | Development, first service flight included | 5 bn$ | Starship above 15 bn$, E; Falcon 9 about 0.3 bn$ by 2010, M | EC05, EC24 |
| C5 | First rocket stages, mean price per kg of dry mass | 3 000 $ | Falcon 9 booster 1 100 to 1 350 $; F-35A 6 900 $; orbiter Endeavour 61 000 $ (C) | EC06, EC07, EC08 |
| C6 | Carrier aircraft, development and price of one | 0.6 bn$ and 300 M$ | studies of two new designs: 0.40 to 2.38 bn$ and 0.18 to 1.02 bn$ of 2010, E; A380 listed at 446 M$ in 2018, A | [hls11], EC59 |
| C7 | Refurbishment per flight | 1.5 M$ | Falcon 9 booster 0.25 to 1 M$, A; Shuttle over 750 000 hours, M | LV28, EC21, LV03 |
| C8 | Flights per orbiter, per rocket stage, per rocket engine | 200, 300, 50 | 39 for Discovery and 37 for a Falcon booster, M | LV30, [bgr26] |
| C9 | Rocket stages lost | 1 in 200 flights | Shuttle 2 in 135, M; Falcon landings 13 failed in 701, M | LV07, LV26 |
| C10 | Permanent staff | 300 people | 50 people on the ground, X-33 goal, never shown | LV54 |
| C11 | Propellant per flight, losses included | 0.6 M$ | NASA paid 8.7 $ per kg of hydrogen, M, and used 55 % of what it bought, M | EC14, EC17 |
| C12 | Insurance above that of a proven launcher | 1 M$ per flight | 6 to 10 % of the insured value on Falcon 9 in 2023, E | EC18 |

**Where this stands (C, option R1b).** At 200 flights the low case of `calc/costs.py` gives 24 M$ per flight with 3.7 bn$ of development; the middle case gives 98 M$ with 13 bn$. C1 and C4 lie between the two: they need a team that spends much less than an agency. Against the 7 000 $ per kg of a shared flight, C3 is not a win before about 770 flights in the middle case. No winged orbiter was found that reached C5, C7, C8 and C9 together.

**Not a target:** the price per kg of Starship. At 90 M$ for 100 t (EC19, LV22) it is 900 $ per kg, or 4.5 M$ per flight of ours; at the company's aim of 185 $ per kg (LV22) it is 0.9 M$. A 5 t vehicle does not win there. It has to win on the orbit, the date and the whole flight for one customer.

## 4. Conditions to stop or change course

- Development forecast above 9 bn$: the Falcon 9 price is out of reach at 200 flights, with the other numbers in the middle (C).
- Carrier development above 2 bn$: it takes 10 of the 40 M$ of C1.
- Refurbishment above 5.5 M$ per flight on the first test vehicle: C2 is lost, with the other lines of the budget and 1.5 M$ of airport and range per flight (C).
- No airport accepts the measured noise: change the engines or the site before the airframe.
- Fewer than 15 flights a year sold in advance: 200 flights take more than 13 years.
