"""Cost per flight of a fully reusable launcher, in 2027 US dollars.

    python costs.py              every vehicle in short, then one in detail
    python costs.py NAME ...     the detail of the vehicles named
    python costs.py --check      the method against vehicles whose bills are known
    python costs.py --format     the input format, with the placeholder rows

Reads calc/costs_inputs.tsv, written by compare.py (masses by part, propellant,
lives if given). If the file is missing, PLACEHOLDER rows below are used and every
table says so. --format shows the columns; the note of a row tells the carrier
aircraft from the rocket stage.

cost per flight = development / flights + vehicles bought / flights
                + refurbishment + propellant + operations + insurance + losses

Three cases, low, middle and high, move every uncertain number together: they
are the two ends and a middle, not a probability. No profit, no tax, and the
cost of money is printed apart. Test vehicles belong to development and are
not used again in service. Marks: S sourced (ids of
docs/economics-sources.tsv and sources/*.tsv), C calculated here, A assumed.
Standard library only.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "costs_inputs.tsv")

# ------------------------------------------------------------ price index
# US consumer price index CPI-U, 1982-84 = 100, yearly means [EC02], S; 1991 is
# from [EC03]. 2027 stands for the last published month, November 2026 [EC01], S.
CPI = {1971: 40.5, 1976: 56.9, 1991: 136.2, 1994: 148.2,
       2010: 218.1, 2015: 237.0, 2018: 251.1, 2020: 258.8, 2027: 336.04}


def to_2027(value, year):
    return value * CPI[2027] / CPI[year]


# ------------------------------------------------------------ the three cases
LOW, MID, HIGH = 0, 1, 2
CASE = ("low", "middle", "high")
FLIGHTS = (10, 50, 200, 1000)
COMPARED = (10, 100, 1000)              # flights of the table against Falcon 9 and Starship

# Development: NASA's 1994 estimates, technology included, business as usual
# [access94], S: jet and rocket two-stage vehicle from a runway 28 billion for
# 138 t dry, all-rocket vehicle 18.05 billion for 72 t dry (17.6 to 18.5).
DEV_1994 = {"jets": (28.0e9, 138e3), "rocket": (18.05e9, 72e3)}
DEV_EXPONENT = 0.5            # growth of the bill with dry mass, A
# What the way of working changes, by one cost model on one rocket [EC04], S:
# 3 977 (agency way), 1 695 (commercial way), 443 (small firm, fixed price, more
# parts already developed, no contingency) million dollars for Falcon 9. NASA
# verified that the company had spent about 300 [EC24].
APPROACH = (443 / 3977, 1695 / 3977, 1.0)
# Flight hardware inside that bill, same source: two units in the first figure,
# one in the others. Cheaper parts act on this share. Ground test articles are
# not split in the source.
DEV_HARDWARE = (143.6 / 443.4, 131 / 1659, 393 / 3977)

# A subsonic carrier aircraft is priced apart, from two new designs able to carry
# about 340 to 350 t, in dollars of 2010: 0.40 and 2.38 billion to develop, 0.18
# and 1.02 billion each [hls11], S. Middle: geometric mean, C. Not scaled, which
# is careful: the carriers of compare.py lift less.
CARRIER_DEV_2010 = (0.40e9, math.sqrt(0.40e9 * 2.38e9), 2.38e9)
CARRIER_UNIT_2010 = (0.18e9, math.sqrt(0.18e9 * 1.02e9), 1.02e9)

# First vehicle, dollars per kg of dry mass. Three measured points frame the
# structure: Falcon 9 booster about 1 200, F-35A 6 900, orbiter Endeavour
# about 61 000, engines included in the first two [EC06, EC07, EC08].
RATE = {
    "structure": (2000.0, 8000.0, 40000.0),          # A between these points
    "thermal protection": (3000.0, 12000.0, 40000.0),  # A
    "systems": (4000.0, 13000.0, 40000.0),           # middle: low end of an avionics rule [EC10]
    "rocket engines": (1000.0, 7000.0, 28000.0),     # Raptor to RS-25 [EC11, EC09]
    # middle: F135 at 22.4 million for 191 kN [EC12, EC25], so 117 dollars per
    # newton, for jet engines that push 83 N per kg of their mass
    "jet engines": (5000.0, 10000.0, 20000.0),
}
LEARNING = (0.85, 0.90, 0.95)          # unit cost when the number built doubles, A

LIFE = {                               # flights before replacement
    "carrier": (5000.0, 3000.0, 1000.0),       # A, airliners fly far more
    "booster": (1000.0, 300.0, 100.0),         # A
    "orbiter": (200.0, 100.0, 40.0),           # Shuttle design 100; best flown 39, A
    "rocket engines": (50.0, 25.0, 15.0),      # middle: DLR studies [LV05], S
    "jet engines": (1000.0, 300.0, 100.0),     # A
}
# Upkeep per flight, share of the price of the stage without its engines, A.
# Measured marks: F-35A about 0.07 % at 100 flights a year [EC13]; Falcon 9
# booster 0.8 to 20 % according to the estimate [LV28, EC06]; Shuttle labour alone
# about 2.6 % of an orbiter [LV03, EC08].
UPKEEP = {"carrier": (0.0003, 0.001, 0.004), "booster": (0.0005, 0.003, 0.015),
          "orbiter": (0.003, 0.01, 0.04)}
# Days between two flights of one vehicle, sets the smallest fleet, A
TURNAROUND = {"carrier": (1.0, 3.0, 14.0), "booster": (3.0, 14.0, 60.0),
              "orbiter": (3.0, 14.0, 60.0)}

# Dollars per kg loaded. Hydrogen: NASA 2025 award 8.7 [EC14] S, earlier award 22
# [EC15] S. Oxygen: US government list 0.73 [EC16] S, large plants below 0.1.
PRICE = {"LH2": (6.0, 8.7, 22.0), "LOX": (0.10, 0.20, 0.73),
         "RP1": (1.0, 1.5, 3.0), "LCH4": (0.5, 1.0, 2.0), "JP": (0.8, 1.0, 1.5),
         # high: US government list, 219 and 151 dollars per lb for the two
         # storable propellants, mixed at 1.65 [EC16], C; low and middle A
         "STORABLE": (50.0, 200.0, 390.0)}
# Bought / burned. The Shuttle engines used 55 % of the hydrogen and 30 % of the
# oxygen bought [EC17], S for the high case; the rest A.
WASTE = {"LH2": (1.15, 1.45, 1 / 0.55), "LOX": (1.3, 2.0, 1 / 0.30)}
WASTE_OTHER = (1.02, 1.05, 1.10)

STAFF = (300.0, 1000.0, 4000.0)        # people paid all year, A
WAGE = 250000.0                        # dollars per person and year, all costs in, A
PER_FLIGHT = (0.5e6, 1.5e6, 5.0e6)     # airport, airspace, range, payload work, A

# Years needed to reach 10, 50, 200 and 1 000 flights by the Falcon family: 4.1,
# 7.8, 12.6 and 18.4 (the last one extrapolated at 2025-2026 rates) [LV26, EC58], C
FALCON_YEARS = {10: 4.1, 50: 7.8, 200: 12.6, 1000: 18.4}
RAMP = (0.5, 1.0, 1.5)                 # multiplies these years, A

CARGO_VALUE = 40e6                     # insured cargo per flight, A
PROVEN_RATE = 0.05                     # premium on a proven launcher, A, near [EC18]
PREMIUM = (0.05, 0.08, 0.15)           # premium on this one, A
THIRD_PARTY = (0.1e6, 0.3e6, 1.0e6)    # third-party cover per flight, A

LOSS = (0.002, 0.01, 0.02)             # vehicle lost per flight. Shuttle 2 in 135,
#                                        Falcon landings 13 failed in 701 [LV07, LV26], A
GROUNDED = (0.1, 0.5, 2.0)             # years without flight after a loss, A
MONEY = (0.05, 0.08, 0.12)             # yearly cost of money, A
DEV_YEARS = (6.0, 8.0, 10.0)           # A

# ------------------------------------------------------------ what to beat
TARGETS = (
    # name, dollars per flight (None if only a price per kg), dollars per kg, ids
    ("Falcon 9, list price", 74e6, 74e6 / 18500, "LV34, LV25"),
    ("Falcon 9, cost with everything", to_2027(28e6, 2020), to_2027(28e6, 2020) / 18500, "EC21"),
    ("Falcon 9, next flight only", 15e6, 15e6 / 18500, "LV28, EC06"),
    ("Starship, price in a contract", 90e6, 90e6 / 100e3, "EC19, LV22"),
    ("Starship, company aim", None, 185.0, "LV22"),
)

# ------------------------------------------------------------ input rows
COLUMNS = ("vehicle", "stage", "kind", "item", "value", "unit", "status", "note")
PLACEHOLDER = [                        # (vehicle, stage, kind, item, kg)
    # runway vehicle of the first study: 445 t at take-off, orbiter 200 t
    ("placeholder", "all", "payload", "payload", 10e3),
    ("placeholder", "booster", "mass", "tanks and body", 118e3),
    ("placeholder", "booster", "mass", "thermal protection", 12e3),
    ("placeholder", "booster", "mass", "equipment", 18e3),
    ("placeholder", "booster", "mass", "turbojets, intakes", 29e3),
    ("placeholder", "orbiter", "mass", "tanks and body", 15e3),
    ("placeholder", "orbiter", "mass", "thermal protection", 5e3),
    ("placeholder", "orbiter", "mass", "equipment", 5e3),
    ("placeholder", "orbiter", "mass", "engines", 3e3),
    ("placeholder", "all", "propellant", "LH2", 91e3),
    ("placeholder", "all", "propellant", "LOX", 139e3),
]
# Stages and the rules that apply to them
ROLE = {"carrier aircraft": "carrier", "jet stage": "booster", "rocket stage": "booster",
        "booster": "booster", "orbiter": "orbiter"}
HEAVIEST = 640e3                       # kg, heaviest aircraft flown, limit of airport.py
WORDS = (                              # part name of masses.py -> price class
    ("jet engines", ("turbojet", "ramjet", "jet engine", "cruise jet", "turbofan")),
    ("thermal protection", ("thermal", "insulation", "tps")),
    ("structure", ("thrust structure",)),
    ("rocket engines", ("rocket engine", "engines", "engine")),
    ("systems", ("avionic", "electric", "wiring", "hydraulic", "equipment", "gimbal",
                 "manoeuvring", "system", "actuator", "battery")),
)


def price_class(name):
    low = name.lower()
    for group, words in WORDS:
        if any(w in low for w in words):
            return group
    return "structure"


class Vehicle:
    def __init__(self, name):
        self.name = name
        self.payload = 0.0
        self.mass = {}                                  # stage: {price class: kg}
        self.margin = {}
        self.propellant = {}
        self.life = {}                                  # (role, item): flights
        self.gross = 0.0

    def close(self):
        """Spread the growth margin over the parts of its stage."""
        for stage, parts in self.mass.items():
            bare = sum(parts.values())
            for key in parts:
                parts[key] *= 1.0 + self.margin.get(stage, 0.0) / bare
        if self.payload <= 0.0 or not self.mass.get("orbiter"):
            raise SystemExit(f"{self.name}: payload or orbiter mass missing in the input")
        self.gross = self.gross or self.dry() + sum(self.propellant.values()) + self.payload
        return self

    def first_unit(self, case):
        return sum(sum(stage_price(s, p, case).values()) for s, p in self.mass.items())

    def dry(self):
        return sum(sum(p.values()) for p in self.mass.values())

    def rocket_dry(self):
        return sum(sum(p.values()) for s, p in self.mass.items() if ROLE[s] != "carrier")


def stage_price(stage, parts, case):
    """Price of the first unit of a stage, dollars by price class."""
    if ROLE[stage] == "carrier":
        return {"carrier": to_2027(CARRIER_UNIT_2010[case], 2010)}
    return {g: m * RATE[g][case] for g, m in parts.items()}


def read_rows(path):
    """Rows (vehicle, stage, kind, item, value) and the options that do not close."""
    rows, open_ended, head = [], [], None
    with open(path, encoding="utf-8-sig") as handle:
        for line in handle:
            cells = [c.strip() for c in line.rstrip("\r\n").split("\t")]
            if line.startswith("#"):
                if "does not close" in line:
                    open_ended.append(line[1:].split(":")[0].strip())
            elif head is None:
                head = cells
            elif any(cells):
                cell = dict(zip(head, cells))
                stage = cell["note"] if cell.get("note") in ROLE else cell["stage"]
                scale = 1000.0 if cell["unit"] == "t" else 1.0
                rows.append((cell["vehicle"], stage, cell["kind"], cell["item"],
                             float(cell["value"]) * scale))
    return rows, open_ended


def build(rows):
    fleet = {}
    for name, stage, kind, item, value in rows:
        v = fleet.setdefault(name, Vehicle(name))
        if kind == "mass" and item == "margin":
            v.margin[stage] = value
        elif kind == "mass":
            parts, group = v.mass.setdefault(stage, {}), price_class(item)
            parts[group] = parts.get(group, 0.0) + value
        elif kind == "propellant" or item == "storable propellant":
            fuel = item if kind == "propellant" else "STORABLE"
            v.propellant[fuel] = v.propellant.get(fuel, 0.0) + value
        elif kind == "payload":
            v.payload = value
        elif kind == "life":                   # item: booster, orbiter, rocket engines...
            v.life[ROLE[stage], item] = value
        elif item == "take-off mass":
            v.gross = value
    return [v.close() for v in fleet.values()]


def load():
    """Vehicles, names of the options that do not close, placeholder or not."""
    if os.path.exists(INPUT):
        rows, open_ended = read_rows(INPUT)
        return build(rows), open_ended, False
    return build(PLACEHOLDER), [], True


# ------------------------------------------------------------ the model

# Each group of numbers can be taken low, middle or high on its own.
GROUPS = ("way of working", "price of parts", "life", "upkeep", "propellant",
          "people", "flight rate", "insurance", "losses", "carrier aircraft")


def same(case):
    return dict.fromkeys(GROUPS, case)


def falcon_years(flights):
    """Years the Falcon family needed, read between the four points, then at the
    rate of the last interval."""
    marks = sorted(FALCON_YEARS.items())
    if flights > marks[-1][0]:
        (n0, y0), (n1, y1) = marks[-2:]
        return y1 + (flights - n1) * (y1 - y0) / (n1 - n0)
    for (n0, y0), (n1, y1) in zip(marks, marks[1:]):
        if flights <= n1:
            return y0 + (y1 - y0) * math.log(flights / n0) / math.log(n1 / n0)


class Knobs:
    """Multipliers for the sensitivity runs, all 1 in the base case."""
    def __init__(self, parts=1.0, staff=1.0, upkeep=1.0, life=1.0, loss=1.0, years=1.0):
        self.parts, self.staff, self.upkeep = parts, staff, upkeep
        self.life, self.loss, self.years = life, loss, years


BASE = Knobs()


def series(first, count, slope):
    """Cost of `count` units (fractions allowed) with a learning slope."""
    b = math.log(slope, 2)
    whole = int(count)
    total_cost = sum((i + 1) ** b for i in range(whole))
    return first * (total_cost + (count - whole) * (whole + 1) ** b)


def family(vehicle):
    """Which 1994 estimate applies: does the first stage breathe air?"""
    for stage, parts in vehicle.mass.items():
        if ROLE[stage] == "booster" and parts.get("jet engines", 0.0) > 0.03 * sum(parts.values()):
            return "jets"
    return "rocket"


def carrier_development(vehicle, pick, knobs=BASE):
    if "carrier aircraft" not in vehicle.mass:
        return 0.0
    share = DEV_HARDWARE[pick["way of working"]]
    return (to_2027(CARRIER_DEV_2010[pick["carrier aircraft"]], 2010)
            * (1.0 - share * (1.0 - knobs.parts)))


def development(vehicle, pick, knobs=BASE):
    """Rocket stages and carrier aircraft, or jet stage and orbiter."""
    case = pick["way of working"]
    bill, mass = DEV_1994[family(vehicle)]
    spent = (to_2027(bill, 1994) * (vehicle.rocket_dry() / mass) ** DEV_EXPONENT
             * APPROACH[case])
    return (spent * (1.0 - DEV_HARDWARE[case] * (1.0 - knobs.parts))
            + carrier_development(vehicle, pick, knobs))


def cost(vehicle, pick, flights, knobs=BASE):
    """Dollars per flight by item, and what the fleet looks like."""
    parts_case, life_case = pick["price of parts"], pick["life"]
    years = falcon_years(flights) * RAMP[pick["flight rate"]] * knobs.years
    fixed = STAFF[pick["people"]] * knobs.staff * WAGE
    slope = LEARNING[parts_case]
    hardware = upkeep = lost = carriers = 0.0
    built = {}
    for stage, parts in vehicle.mass.items():
        role = ROLE[stage]
        case = pick["carrier aircraft"] if role == "carrier" else parts_case
        price = {g: c * knobs.parts for g, c in stage_price(stage, parts, case).items()}
        motors = sum(c for g, c in price.items() if g.endswith("engines"))
        body = sum(price.values()) - motors
        in_work = math.ceil(flights / years * TURNAROUND[role][pick["upkeep"]] / 365.0)
        life = vehicle.life.get((role, role), LIFE[role][life_case]) * knobs.life
        units = max(in_work, 1, flights / life)
        built[stage] = math.ceil(units)
        hardware += series(body, units, slope)
        for group, value in price.items():
            if group.endswith("engines"):
                span = vehicle.life.get((role, group), LIFE[group][life_case]) * knobs.life
                hardware += series(value, max(units, flights / span), slope)
        upkeep += body * UPKEEP[role][pick["upkeep"]] * knobs.upkeep
        if role == "carrier":                  # released before the rockets light: not lost, A
            carriers = series(body, units, slope)
        else:
            lost += 0.5 * (body + motors)      # a lost stage is at half of its life
    loss = LOSS[pick["losses"]] * knobs.loss
    fuel_case = pick["propellant"]
    fuel = sum(m * PRICE[p][fuel_case] * WASTE.get(p, WASTE_OTHER)[fuel_case]
               for p, m in vehicle.propellant.items())
    item = {
        "development": development(vehicle, pick, knobs) / flights,
        "vehicles": hardware / flights,
        "refurbishment": upkeep,
        "propellant": fuel,
        "operations": fixed * years / flights + PER_FLIGHT[pick["people"]],
        "insurance": THIRD_PARTY[pick["insurance"]]
        + (PREMIUM[pick["insurance"]] - PROVEN_RATE) * CARGO_VALUE,
        "losses": loss * (lost + GROUNDED[pick["losses"]] * fixed),
    }
    return item, {"years": years, "built": built, "carrier": (
        carrier_development(vehicle, pick, knobs) / flights, carriers / flights)}


def total(vehicle, pick, flights, knobs=BASE):
    return sum(cost(vehicle, pick, flights, knobs)[0].values())


def money_factor(case, years):
    """Repayment / spending when development is paid evenly before the first
    flight and returned evenly over the flying years."""
    r, build_years = MONEY[case], DEV_YEARS[case]
    grown = ((1.0 + r) ** build_years - 1.0) / (r * build_years)
    return grown * r * years / (1.0 - (1.0 + r) ** -years)


# ------------------------------------------------------------ tables

def m(value):
    """Millions, three figures at most."""
    v = value / 1e6
    return f"{v:,.0f}" if abs(v) >= 100 else f"{v:.1f}" if abs(v) >= 1 else f"{v:.2f}"


def row(name, cells, width=9):
    print(f"  {name:42s}" + "".join(f"{c:>{width}s}" for c in cells))


def table_short(fleet, open_ended):
    print("\nTotal cost per flight, million dollars of 2027, development included")
    row("vehicle, case, number of flights", [str(n) for n in FLIGHTS] + ["$/kg", "dev. bn"])
    for v in fleet:
        note = "" if v.gross <= HEAVIEST else ", heavier than any aircraft flown"
        print(f"  {v.name}: {v.gross/1000:.0f} t at take-off, {v.dry()/1000:.0f} t dry, "
              f"{v.payload/1000:.0f} t of payload{note}")
        for c in range(3):
            cells = [m(total(v, same(c), n)) for n in FLIGHTS]
            cells.append(f"{total(v, same(c), FLIGHTS[-1]) / v.payload:,.0f}")
            row("    " + CASE[c], cells + [f"{development(v, same(c))/1e9:.1f}"])
    print("  ($/kg: at the last number of flights, bay full)")
    if open_ended:
        print("  do not close, no cost: " + ", ".join(open_ended))


def table_vehicle(v):
    print(f"\n=== {v.name}: {v.dry()/1000:.0f} t dry, {v.payload/1000:.1f} t of payload, "
          f"{sum(v.propellant.values())/1000:.0f} t of propellant ===")
    print("Development, billions: " + ", ".join(
        f"{CASE[c]} {development(v, same(c))/1e9:.1f}" for c in range(3)))
    print("First vehicle, millions: " + ", ".join(
        f"{CASE[c]} {m(v.first_unit(c))}" for c in range(3)))
    for c in range(3):
        print(f"\n{CASE[c]} case, million dollars of 2027 per flight")
        data = [cost(v, same(c), n) for n in FLIGHTS]
        sums = [sum(d[0].values()) for d in data]
        row("flights", [str(n) for n in FLIGHTS])
        for key in data[0][0]:
            row(key, [m(d[0][key]) for d in data])
        row("TOTAL", [m(s) for s in sums])
        if "carrier aircraft" in v.mass:
            row("of which carrier: development", [m(d[1]["carrier"][0]) for d in data])
            row("of which carrier: bought", [m(d[1]["carrier"][1]) for d in data])
        row("dollars per kg, full load", [f"{s/v.payload:,.0f}" for s in sums])
        row("without development", [m(s - d[0]["development"]) for s, d in zip(sums, data)])
        row("total, money not free", [m(s + d[0]["development"] * (
            money_factor(c, d[1]["years"]) - 1.0)) for s, d in zip(sums, data)])
        row("years to fly them", [f"{d[1]['years']:.1f}" for d in data])
        row(" / ".join(data[0][1]["built"]) + ", built",
            ["/".join(str(n) for n in d[1]["built"].values()) for d in data])


def table_compare(v):
    """Cost per flight and per kg against the prices of Falcon 9 and Starship."""
    print(f"\n--- {v.name}: against Falcon 9 and Starship, bay full")
    row("", ["M$/flight", "", ""] + ["$/kg", "", ""], 10)
    row("number of flights", 2 * [str(n) for n in COMPARED], 10)
    for c in range(3):
        sums = [total(v, same(c), n) for n in COMPARED]
        row(f"{v.name}, {CASE[c]}", [m(s) for s in sums]
            + [f"{s/v.payload:,.0f}" for s in sums], 10)
        if "carrier aircraft" in v.mass:
            own = [sum(cost(v, same(c), n)[1]["carrier"]) for n in COMPARED]
            row("    of which the carrier aircraft", [m(s) for s in own]
                + [f"{s/v.payload:,.0f}" for s in own], 10)
    for name, flight, per_kg, ids in TARGETS:
        row(f"{name} [{ids}]"[:42], ["", "-" if flight is None else m(flight), "",
                                     "", f"{per_kg:,.0f}", ""], 10)


def goals(v):
    """Dollars per flight to reach, per flight then per kg with the bay full."""
    out = []
    for name, flight, per_kg, _ in TARGETS:
        if flight is not None:
            out.append((name + ", per flight", flight))
        out.append((name + ", per kg", per_kg * v.payload))
    return out


def table_targets(v):
    print(f"\n--- {v.name}: development bill that can be paid back, billions"
          "\n    (negative: every flight loses money even without it)")
    print(f"  {'':44s}{'goal M$':>8s}{'low':>8s}{'':16s}{'middle':>8s}")
    print(f"  {'number of flights':44s}{'':8s}" + 2 * "".join(f"{n:>8d}" for n in FLIGHTS[1:]))
    for name, goal in goals(v):
        line = f"  {name:44s}{m(goal):>8s}"
        for c in (LOW, MID):
            for n in FLIGHTS[1:]:
                items, _ = cost(v, same(c), n)
                running = sum(items.values()) - items["development"]
                line += f"{(goal - running) * n / 1e9:8.1f}"
        print(line)


def table_break_even(v):
    print(f"\n--- {v.name}: flights needed to pass each goal, steps of 10, 3 000 at most")
    row("", list(CASE))
    for name, goal in goals(v):
        cells = []
        for c in range(3):
            n = next((n for n in range(10, 3001, 10) if total(v, same(c), n) <= goal), None)
            cells.append(str(n) if n else "never")
        row(name, cells)


SENSITIVITY = (
    ("parts at half price", dict(parts=0.5)),
    ("parts at a tenth of the price", dict(parts=0.1)),
    ("half the permanent staff", dict(staff=0.5)),
    ("half the upkeep per flight", dict(upkeep=0.5)),
    ("twice the life of everything", dict(life=2.0)),
    ("half the losses", dict(loss=0.5)),
    ("twice the flight rate", dict(years=0.5)),
)


def table_sensitivity(v):
    print(f"\n--- {v.name}: change of the cost per flight, per cent")
    for c in (LOW, MID):
        row(f"{CASE[c]} case, one change at a time", [str(n) for n in FLIGHTS])
        for name, change in SENSITIVITY:
            row(name, [f"{100*(total(v, same(c), n, Knobs(**change))/total(v, same(c), n)-1):+.0f}"
                       for n in FLIGHTS])
    print("  (a faster rate also needs more vehicles, so the gain can vanish)")
    marks = (100, 200, 1000)
    row("middle, one group low then high", [x for n in marks for x in (str(n), "")])
    for group in GROUPS:
        cells = []
        for n in marks:
            for c in (LOW, HIGH):
                change = total(v, dict(same(MID), **{group: c}), n) / total(v, same(MID), n) - 1.0
                cells.append(f"{100*change:+.0f}")
        row(group, cells)


def table_to_win(v):
    """Groups that must reach the low value, largest saving first, to pass a goal."""
    print(f"\n--- {v.name}: groups that must reach their low value, the rest in the middle")
    for name, goal in goals(v):
        print(f"  {name}: {m(goal)} million")
        for n in FLIGHTS[2:]:
            pick, moved = same(MID), []
            while total(v, pick, n) > goal and len(moved) < len(GROUPS):
                left = [g for g in GROUPS if g not in moved]
                best = min(left, key=lambda g: total(v, dict(pick, **{g: LOW}), n))
                pick[best] = LOW
                moved.append(best)
            reached = total(v, pick, n)
            if reached > goal:
                verdict = "all of them are not enough"
            else:
                verdict = ", ".join(moved) or "none"
            print(f"    {n:5d} flights, {m(reached):>5s}: {verdict}")


def check():
    """The cost rules on two vehicles whose bills are known."""
    print("Shuttle orbiter Endeavour: 1.7 billion, taken as 1991 dollars [EC08]: "
          f"{to_2027(1.7e9, 1991)/1e9:.1f} billion of 2027, "
          f"{to_2027(1.7e9, 1991)/69e3:,.0f} dollars per kg (69 t without engines, LV09)")
    print("Falcon 9 booster: 30 million [EC06] for 22.2 to 27.2 t [LV25, LV24]: "
          f"{30e6/27.2e3:,.0f} to {30e6/22.2e3:,.0f} dollars per kg, engines in")
    hours = 750e3 * WAGE / 1700.0
    print("Shuttle labour, 750 000 hours per flight [LV03], 1 700 hours a year (A): "
          f"{hours/1e6:.0f} million, {100*hours/to_2027(1.7e9, 1991):.1f} % of the orbiter")
    for label, c in (("low", LOW), ("high", HIGH)):
        unit = to_2027(CARRIER_UNIT_2010[c], 2010)
        print(f"New carrier aircraft, {label} [hls11]: {unit/1e6:,.0f} million each, "
              f"{unit/227e3:,.0f} dollars per kg at the 227 t of Roc [EC45]")
    print(f"Airbus A380: 446 million of 2018 [EC59]: {to_2027(445.6e6, 2018)/1e6:,.0f} million")
    print(f"F-35A: 92 million [EC07] for 13.3 t [EC25]: {92e6/13.3e3:,.0f} dollars per kg, engine in")
    print("RS-25: 70.5 million of 2015 [EC09]: "
          f"{to_2027(70.5e6, 2015)/1e6:.0f} million, {to_2027(70.5e6, 2015)/3.5e3:,.0f} per kg")
    print("Flight hardware in the development bill of Falcon 9, NASA model [EC04]: "
          + ", ".join(f"{100*x:.0f} %" for x in DEV_HARDWARE))
    print("Concorde, 1.5 to 2.1 billion pounds of 1976 [EC22] at 1.80 dollars [EC23]: "
          f"{to_2027(1.5e9*1.8048, 1976)/1e9:.0f} to {to_2027(2.1e9*1.8048, 1976)/1e9:.0f}"
          " billion of 2027")
    print("Shuttle cost per flight promised in 1972, 10.5 million of 1971 [EC20]: "
          f"{to_2027(10.5e6, 1971)/1e6:.0f} million of 2027")
    print(f"Shuttle whole programme, 1.5 billion of 2010 [LV17]: {to_2027(1.5e9, 2010)/1e9:.1f}"
          " billion of 2027 per flight")
    print("NASA 1994, rocket single stage to the station, 38 to 41 million [access94]: "
          f"{to_2027(38e6, 1994)/1e6:.0f} to {to_2027(41e6, 1994)/1e6:.0f} million of 2027")


def show_format():
    print("# tab separated, UTF-8. kind: payload, mass, propellant, life (flights; item booster,")
    print("# orbiter, rocket engines or jet engines). Part names of masses.py. Unit kg or t.")
    print("\t".join(COLUMNS))
    for vehicle, stage, kind, item, value in PLACEHOLDER:
        print("\t".join((vehicle, stage, kind, item, f"{value:.0f}", "kg", "A", "PLACEHOLDER")))


def by_default(fleet):
    """First vehicle that an airport can take, not the vertical benchmark A."""
    return next((v for v in fleet if v.gross <= HEAVIEST and not v.name.startswith("A_")), fleet[0])


def main():
    if "--format" in sys.argv:
        return show_format()
    if "--check" in sys.argv:
        return check()
    fleet, open_ended, placeholder = load()
    flag = ("*** PLACEHOLDER MASSES: calc/costs_inputs.tsv is missing. Figures of\n"
            "*** docs/propulsion/mission-and-architecture.md are used instead. ***")
    if placeholder:
        print(flag)
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    unknown = set(names) - {v.name for v in fleet}
    if unknown:
        raise SystemExit("unknown vehicle: " + ", ".join(sorted(unknown)))
    table_short(fleet, open_ended)
    for v in [v for v in fleet if v.name in names] or [by_default(fleet)]:
        table_vehicle(v)
        table_compare(v)
        table_targets(v)
        table_break_even(v)
        table_sensitivity(v)
        table_to_win(v)
    if placeholder:
        print("\n" + flag)


if __name__ == "__main__":
    main()
