"""What an ordinary airport allows, and what the heaviest aircraft really used.

Sources: ids in brackets, listed in calc/README.md.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atmosphere import G0  # noqa: E402

# Aircraft that flew: take-off mass t, span m, wing area m2, wheels in all,
# runway m [AN225, A380, ROC, XB, CONC]. None = not found in the source read.
FLOWN = (("Antonov An-225", 640.0, 88.4, 905.0, 32, 3500.0),
         ("Stratolaunch Roc (design)", 589.7, 117.0, None, 28, 3700.0),
         ("Airbus A380-800", 575.0, 79.75, 845.0, 22, 3000.0),
         ("North American XB-70", 245.8, 32.0, 585.0, None, None))

MASS_DAILY = 575e3          # kg, A380: heaviest aircraft in airline service [A380]
MASS_RECORD = 640e3         # kg, An-225: heaviest aircraft that flew [AN225]
SPAN_MAX = 80.0             # m, code letter F, and the 80 m box at the gate [CODEF, A380]
TYRE_SPEED = 235 * 0.44704  # m/s, highest usual rating of airliner main tyres [TYRE]
TYRE_SPEED_TOP = 279 * 0.44704   # m/s, Concorde tyre [TYRE]
TYRE_LOAD = 72200 * 0.45359237   # kg, heaviest 235 mph tyre in the table [TYRE]
# Pavement: load on one main wheel of a 777-300ER, 3 345 kN on 12 main wheels
# [ACN], one of the hardest airliners on a runway. 93 % on the main gear: A
WHEEL_LOAD = 0.93 * 3345e3 / G0 / 12
RUNWAYS = (3000.0, 4000.0)  # m, range set by the project lead

LIFT_OFF_CL = 0.8           # slender wing near the ground, A
ROLLING = 0.02              # rolling friction, textbook
BRAKE = 0.25                # mean deceleration / g when the take-off is rejected, A
RHO_SL = 1.225


def lift_off_speed(mass, area):
    """Speed in m/s where the wing carries the mass."""
    return math.sqrt(2.0 * mass * G0 / (RHO_SL * area * LIFT_OFF_CL))


def runway_length(speed, thrust_weight, drag_weight=0.10):
    """Longer of: run x 1.15 plus 300 m to clear the fence; stop from 90 % of speed."""
    a = G0 * (thrust_weight - ROLLING - 0.5 * drag_weight)
    run = speed ** 2 / (2.0 * a)
    v1 = 0.9 * speed
    stop = v1 ** 2 / (2.0 * a) + 2.0 * v1 + v1 ** 2 / (2.0 * BRAKE * G0)
    return max(1.15 * run + 300.0, stop)


def main_wheels(mass):
    """Main wheels needed to stay at the pavement load of a 777-300ER."""
    return math.ceil(0.93 * mass / WHEEL_LOAD)


def check(mass, area, span, thrust_weight):
    """Figures at take-off and list of the limits passed."""
    v = lift_off_speed(mass, area)
    length = runway_length(v, thrust_weight)
    limits = []
    if mass > MASS_RECORD:
        limits.append("heavier than any aircraft flown")
    elif mass > MASS_DAILY:
        limits.append("heavier than an A380")
    if span > SPAN_MAX:
        limits.append("span over 80 m")
    if v > TYRE_SPEED:
        limits.append("faster than airliner tyres")
    if length > RUNWAYS[1]:
        limits.append("over 4 000 m of runway")
    return {"speed": v, "runway": length, "wheels": main_wheels(mass), "span": span,
            "limits": limits}


def main():
    print("Aircraft that flew [sources in README]")
    print("  name                        t      span m   kg/m2   wheels  runway m")
    for name, m, span, area, wheels, run in FLOWN:
        load = f"{1000*m/area:6.0f}" if area else "     ?"
        print(f"  {name:26s}{m:7.0f}{span:9.1f}{load:>9s}{wheels or '?':>8}{run or '?':>9}")
    print("\nLimits used")
    print(f"  take-off mass: {MASS_DAILY/1000:.0f} t every day, {MASS_RECORD/1000:.0f} t record")
    print(f"  tyre speed: {TYRE_SPEED:.0f} m/s usual, {TYRE_SPEED_TOP:.0f} m/s Concorde")
    print(f"  load per wheel: pavement {WHEEL_LOAD/1000:.1f} t, tyre {TYRE_LOAD/1000:.1f} t")
    print("\nMain wheels needed at the pavement limit")
    for m in (250, 400, 575, 640, 800, 1000):
        print(f"  {m:5d} t: {main_wheels(1000*m):3d}")
    print("\nRunway at 100 m/s lift-off against thrust/weight")
    for tw in (0.25, 0.35, 0.5, 0.7, 1.0):
        print(f"  {tw:4.2f}: {runway_length(100.0, tw):6.0f} m")
    v = lift_off_speed(1.0, 1.0 / 680.0)
    print(f"\nCheck on the A380: 680 kg/m2 at the same lift coefficient would need {v:.0f} m/s;"
          "\n  it has flaps, so the coefficient above only holds for slender wings.")


if __name__ == "__main__":
    main()
