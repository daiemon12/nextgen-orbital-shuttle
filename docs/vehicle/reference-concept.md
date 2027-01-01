# Reference concept: an A380-size aircraft with the line of the SR-71

The project wants an aircraft as heavy as an A380, inspired by the line of the SR-71 and of later fictional hypersonic aircraft (a shape, not data). Engines: turbojet, ramjet, scramjet, then rocket. Fuels: kerosene and hydrogen.

**Every result is calculated** with the rules of the [first comparison](architecture-comparison.md): `python calc/compare.py concept`. Ids: [calc/README.md](../../calc/README.md). Orbit: 500 km.

## 1. The answer

1. **One vehicle from runway to orbit (D1) does not close, by far.** 120 t reach orbit, and it weighs 369 t empty. It must be 72 % lighter than published relations, 64 % lighter than the best parts of 2027. Nothing published comes near.
2. **As a first stage, this aircraft closes on paper.** With a small winged rocket stage under the orbiter (D3), it lifts 7.4 t with published relations, 12.6 t with parts flown or tested by 2027.
3. **With engines drawn part by part, D3 falls to 5.3 and 10.6 t** at its best Mach number. The subsonic carrier R1b gives 5.3 and 7.3 t.
4. **Start at Mach 2.5 with turbojets alone.** Ramjets then add 0.5 t at most.

## 2. Payload, engines weighed by relation

At 575 / 640 t. Negative: mass missing.

| Option | N0, published relations | N1, flown or tested by 2027 | Empty at 575 t, N0 / N1 |
|---|---|---|---|
| D1, one vehicle | -266 / -299 t | -188 / -212 t | 369 / 289 t |
| D2, orbiter released at Mach 5.5 | 1.4 / 1.7 t | 8.0 / 9.0 t | 336 / 279 t |
| D2s, scramjet to Mach 8 | 2.7 / 3.0 t | 10.9 / 12.1 t | 360 / 306 t |
| **D3, Mach 4, rocket stage** | **7.4 / 8.2 t** | **12.6 / 14.1 t** | 330 / 267 t |
| R1b, subsonic carrier | 5.3 / 6.1 t | 7.3 / 8.3 t | 278 / 264 t |
| R3, first ramjet option | 0.9 / 1.1 t | 6.6 / 7.4 t | 327 / 267 t |

**Aircraft at 575 t:** span 45 m, length 86 m, take-off at 99 m/s (airliner tyres: 105), runway 2 600 to 3 200 m, 25.5 t on each of 21 main wheels (777-300ER: 26.4). A kerosene rocket stage equals methane: **two fuels are enough**.

## 3. The engines decide

Payload at 575 t with the 12 modules of the [nacelle study](../../requirements/nacelle.md), N0 / N1:

| The 12 modules weigh | D1 | D2 | D3 |
|---|---|---|---|
| 201 t, as drawn (±50 %) | -385 / -343 t | -1.6 / 2.1 t | 2.6 / 5.6 t |
| 84 t, 7 t each | -268 / -226 t | -1.6 / 5.9 t | 7.5 / 11.9 t |
| 81 t, vehicle relation | -265 / -223 t | -1.6 / 6.0 t | 7.6 / 12.1 t |

- **Module mass for 5 t:** D3 needs 11.8 t (N0) or 17.7 t (N1); D2 needs 9.2 t at N1, and no mass is enough at N0.
- **7 t is a turbojet with its inlet** (6.9 t, same method). The duct weighs 9.9 t more when drawn, 0.6 t by our relation.
- **D2 stops near Mach 4.5** with these intakes: they cannot push it to the release height at 5.5. Their scramjet thrust is 1.11 times drag at Mach 7: D2s is out of reach.

**The slowest nacelle is the lightest.** Smallest set with thrust 1.3 times drag, and payload of D3:

| Separation | N0 | N1 |
|---|---|---|
| **Mach 2.5, turbojets only** | **103 t, 5.3 t** | **55 t, 10.1 t** |
| Mach 3.5 | 147 t, 4.6 t | 75 t, 10.6 t |
| Mach 4 | 154 t, 4.1 t | 78 t, 10.3 t |
| Mach 5.5 | 195 t, no | 116 t, no |

N1 needs half the engines: drag measured on the XB-70 is about half that of the paper study. **Check drag first.**

## 4. What 2027 brings (N1)

Payload of D3, step by step:

| Part | Best figure | Status | D3 |
|---|---|---|---|
| tanks | composite, 25 % lighter [N1A] | 5.5 m tank tested in 2014, saving calculated | 8.6 t |
| airframe | 20 % lighter [N1B] | announced, Boeing 787 | 10.7 t |
| rocket engines | RS-25, Raptor 3 [N1C, N1D] | flown; Raptor mass announced, 2026 | 11.1 t |
| drag | XB-70 [XBF] | measured in flight | 12.6 t |

Heat shield, turbojets, landing gear, systems: no better figure found, no gain taken. The 787 is a cold airframe; without its gain on the hot aircraft, D3 gives 11.1 t.

**The year does not change** the energy of hydrogen, heating at a given speed or the rocket equation: they condemn D1. The margin is in empty mass.

## 5. What must still be gained (N2, not a forecast)

All dry parts together, 575 t:

| Goal | D1 | D2 | D2s | D3 | R1b | R3 |
|---|---|---|---|---|---|---|
| 5 t, from N0 | -72 % | -10 % | -7 % | reached | reached | -13 % |
| 5 t, from N1 | -64 % | reached | reached | reached | reached | reached |
| 20 t, from N1 | -69 % | -23 % | -17 % | -20 % | -54 % | -27 % |

Payload gained when a part is 1 % lighter, D3 at N1: **wings and bodies 97 kg, tanks 52, heat shield 51**, systems 38, landing gear 32, jet engines 32, rocket engines 21. Rocket impulse gives 426 kg per 1 %, but chemistry leaves little to win.

## 6. Other risks for D3, N0 / N1

- Aircraft as heavy as the SR-71: 4.2 / 9.4 t; as the XB-70: 2.0 / 7.0 t.
- Orbiter as heavy as in the General Dynamics study: 1.8 / 5.5 t.
- Never flown: a turbojet to ramjet hand-over above Mach 3.2, or a 200 t release at Mach 4. In 1966 a 5 t drone struck its carrier; both were lost [D21].

## 7. Satellites brought back, equator

- Landing loaded, already counted, costs D3 1.2 t (N0) or 2.0 t (N1).
- Fetching 2 t costs 1.2 to 1.5 t of payload, 5 t costs 1.5 to 1.8 t: 100 m/s and a 10 % cradle (assumed), a 410 kg arm [N1F].
- Equator instead of 28.5°: +0.3 to +0.4 t eastward, nothing for polar orbits.

## 8. Lessons from MAKS

- Its slower release gives R1b 5.0 to 5.1 t instead of 5.3.
- Its three-propellant engine (never flown) does not save R1: 9 t missing at N0. In D2 it gives 5.0 / 11.2 t, jets by relation.
- Turning at 1.8 g (Ariane 6 limit) or 1.35 g (Vega C) costs nothing: lighter wings pay for the longer turn.
