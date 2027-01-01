"""Point-mass ascent: gravity, drag, lift, rotating Earth, thrust that falls with
ambient pressure, throttling for acceleration and dynamic pressure.

Run this file to see the validation: the Saturn V of Apollo 11 and Falcon 9 are
flown with their published masses and engines, nothing is adjusted on them, and
the error is printed.

Sources: ids in brackets, listed in calc/README.md.
"""
import math
import os
import sys
from functools import lru_cache

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from atmosphere import G0, air, altitude_for_q  # noqa: E402
from engines import (F1_X5, MERLIN_VAC, MERLIN_X9, LBF, Rocket, ramjet_thrust,  # noqa: E402
                     scramjet_thrust, table, turbojet_isp, turbojet_ratio, TJ_MACH_MAX)

LB = 0.45359237
MU = 3.986004e14            # m3/s2, Earth gravity constant (textbook)
RE = 6371000.0              # m, mean Earth radius (textbook)
OMEGA = 7.2921e-5           # rad/s, Earth rotation (textbook)
AIR_TOP = 95000.0           # m, no drag above (numerical choice)

# Axial force coefficient of a launcher at zero incidence, engines running, on its
# largest cross-section: read by eye on the Saturn V curve of [AP5], +-0.03.
# Used for every vehicle here, because it is a published curve of a real one.
CA_MACH = (0.0, 0.3, 0.53, 1.0, 1.18, 1.55, 2.04, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0)
CA = (0.35, 0.35, 0.40, 0.65, 0.815, 0.65, 0.49, 0.40, 0.33, 0.225, 0.16, 0.10, 0.10)


def earth_speed(latitude_deg, azimuth_deg):
    """Ground speed due to the rotation, along the flight direction."""
    return OMEGA * RE * math.cos(math.radians(latitude_deg)) * math.sin(math.radians(azimuth_deg))


class Phase:
    """One burn: engine, drag area and the way the vehicle steers."""

    def __init__(self, engine, area, mode, amax=1e9, qmax=1e9, tilt=(0.0, 0.0),
                 wing=0.0, load=1.0, drag=1.0, induced=0.45):
        self.engine, self.area, self.mode = engine, area, mode
        self.amax, self.qmax, self.tilt = amax, qmax, tilt
        self.wing, self.load, self.drag, self.induced = wing, load, drag, induced


CL_MAX = 0.9                # lift coefficient limit, delta wing near the ground, A
WING_CD = 0.010             # friction drag of the wing on its own area, A


def rates(t, y, ph, rot):
    """Time derivative of (radius, radial speed, inertial horizontal speed, mass)."""
    r, vr, vt, m = y
    z = r - RE
    wind = vt - rot * r / RE
    v = math.sqrt(vr * vr + wind * wind) or 1e-6
    g = MU / (r * r)
    p, q, drag, lift = 0.0, 0.0, 0.0, 0.0
    if z < AIR_TOP:
        p, rho, a = air(z)
        q = 0.5 * rho * v * v
        drag = q * (ph.area * table(v / a, CA_MACH, CA) + ph.wing * WING_CD) * ph.drag
    thrust = max(0.0, ph.engine.thrust_vac - p * ph.engine.exit_area)
    share = 1.0
    if q > ph.qmax:                                  # throttle down to 60 % at most
        share = max(0.6, 1.0 - 4.0 * (q / ph.qmax - 1.0))
    if thrust * share > ph.amax * m:
        share = ph.amax * m / thrust
    sin_v, cos_v = vr / v, wind / v
    if ph.mode == "up":
        sin_t, cos_t = 1.0, 0.0
    elif ph.mode == "tangent":
        k = ph.tilt[0] - ph.tilt[1] * t
        cos_t = 1.0 / math.sqrt(1.0 + k * k)
        sin_t = k * cos_t
    else:
        sin_t, cos_t = sin_v, cos_v
        if ph.mode in ("lift", "hold") and q > 0.0:
            want = ph.load * m * G0 if ph.mode == "lift" else \
                max(0.0, m * (g - vt * vt / r) * cos_v)       # hold: constant path angle
            lift = min(want, CL_MAX * q * ph.wing)
            drag += ph.induced * lift * lift / (q * ph.wing)
    force = thrust * share
    ar = (force * sin_t - drag * sin_v + lift * cos_v) / m - g + vt * vt / r
    at = (force * cos_t - drag * cos_v - lift * sin_v) / m - vr * vt / r
    return vr, ar, at, -ph.engine.flow * share


def step(t, y, dt, ph, rot):
    """One Runge-Kutta step of order 4."""
    a = rates(t, y, ph, rot)
    h = 0.5 * dt
    b = rates(t + h, [y[i] + h * a[i] for i in range(4)], ph, rot)
    c = rates(t + h, [y[i] + h * b[i] for i in range(4)], ph, rot)
    d = rates(t + dt, [y[i] + dt * c[i] for i in range(4)], ph, rot)
    return [y[i] + dt / 6.0 * (a[i] + 2 * b[i] + 2 * c[i] + d[i]) for i in range(4)]


def relative(y, rot):
    """Altitude, air speed, path angle (rad), Mach number, dynamic pressure."""
    z = y[0] - RE
    wind = y[2] - rot * y[0] / RE
    v = math.hypot(y[1], wind)
    _, rho, a = air(z)
    return z, v, math.atan2(y[1], wind), v / a, 0.5 * rho * v * v


def burn(t, y, ph, rot, dt, until, log=None):
    """Integrate until until(t, y) turns positive; the last step is cut."""
    f0 = until(t, y)
    for _ in range(4000):
        new = step(t, y, dt, ph, rot)
        f1 = until(t + dt, new)
        if f1 >= 0.0:
            cut, last = (dt * f0 / (f0 - f1) if f0 != f1 else dt), new
            for _ in range(2):                          # secant on the stop condition
                last = step(t, y, cut, ph, rot)
                f2 = until(t + cut, last)
                if abs(f2 - f0) < 1e-12 or abs(f2) < 1e-6:
                    break
                cut = min(dt, max(0.0, cut * f0 / (f0 - f2)))
            return t + cut, last
        t, y, f0 = t + dt, new, f1
        if log is not None:
            log.append((t, y))
        if y[3] <= 0.0 or y[0] < RE - 2000.0:
            return None
    return None


# ------------------------------------------------------- steering to orbit

LAST = [(0.5, 1.2e-3)]      # last converged constants, first guess of the next case


def tangent_ascent(t0, y0, burns, rot, z_end, v_end, dt, guess):
    """Linear-tangent steering through a list of burns to a horizontal arrival.

    burns = [(engine, area, amax, mass at the end or None, mass dropped)].
    Finds the two steering constants that give altitude z_end and no climb rate
    at the inertial speed v_end. Returns (time, state, constants) or None.
    """
    def run(k):
        t, y = t0, list(y0)
        for engine, area, amax, m_end, drop in burns:
            ph = Phase(engine, area, "tangent", amax=amax, tilt=(k[0] + k[1] * t0, k[1]))
            stop = (lambda _, s: s[2] - v_end) if m_end is None else \
                   (lambda _, s: max(m_end - s[3], s[2] - v_end))
            out = burn(t, y, ph, rot, dt, stop)
            if out is None:
                return None
            t, y = out
            if m_end is None or y[2] >= v_end - 0.5:
                return t, y
            y = y[:3] + [y[3] - drop]
        return None

    for k in (LAST[0], guess, (0.9, 3e-3), (0.1, 3e-4), (-0.3, -1e-3), (2.0, 7e-3)):
        out = newton(run, k, z_end)
        if out is not None:
            LAST[0] = out[2]
            return out
    return None


def miss(out, z_end):
    """Arrival error: altitude in km, climb rate in units of 10 m/s."""
    return (out[1][0] - RE - z_end) / 1000.0, out[1][1] / 10.0


def newton(run, k, z_end):
    """Newton search on the two steering constants, with step halving."""
    base = run(k)
    for _ in range(12):
        if base is None:
            return None
        e = miss(base, z_end)
        if abs(e[0]) < 0.1 and abs(e[1]) < 0.1:
            return base[0], base[1], tuple(k)
        da, db = 1e-3, 1e-6
        ra, rb = run((k[0] + da, k[1])), run((k[0], k[1] + db))
        if ra is None or rb is None:
            return None
        ea, eb = miss(ra, z_end), miss(rb, z_end)
        j = ((ea[0] - e[0]) / da, (eb[0] - e[0]) / db, (ea[1] - e[1]) / da, (eb[1] - e[1]) / db)
        det = j[0] * j[3] - j[1] * j[2]
        if det == 0.0:
            return None
        sa = -(e[0] * j[3] - e[1] * j[1]) / det
        sb = -(j[0] * e[1] - j[2] * e[0]) / det
        size, cut = math.hypot(*e), 1.0
        while True:
            trial = (k[0] + cut * sa, k[1] + cut * sb)
            new = run(trial)
            if new is not None and math.hypot(*miss(new, z_end)) < size:
                break
            cut *= 0.4
            if cut < 0.01:
                return None
        k, base = trial, new
    return None


def best(fun, lo, hi, n=9, rounds=2):
    """Largest value of fun by a grid refined around its best point."""
    top = (None, None)
    for _ in range(rounds):
        width = (hi - lo) / (n - 1)
        for i in range(n):
            x = lo + i * width
            f = fun(x)
            if f is not None and (top[0] is None or f > top[0]):
                top = (f, x)
        if top[0] is None:
            return None
        lo, hi = top[1] - width, top[1] + width
    return top


# --------------------------------------------------------- vertical take-off

def first_stage(m0, engine, area, kick, rot, m_end, events=(), drag=1.0, dt=1.0,
                amax=1e9, log=None):
    """Vertical rise to 50 m/s, tilt by kick degrees, then thrust along the speed.
    events = [(time s, share of thrust left)]."""
    y = [RE, 0.0, rot, m0]
    ph = Phase(engine, area, "up", drag=drag, amax=amax)
    out = burn(0.0, y, ph, rot, dt, lambda _, s: s[1] - 50.0, log)
    if out is None:
        return None
    t, y = out
    a = math.radians(kick)
    y = [y[0], y[1] * math.cos(a), y[2] + y[1] * math.sin(a), y[3]]
    for when, share in tuple(events) + ((1e9, None),):
        ph = Phase(engine, area, "along", drag=drag, amax=amax)
        out = burn(t, y, ph, rot, dt, lambda tt, s: max(tt - when, m_end - s[3]), log)
        if out is None:
            return None
        t, y = out
        if share is None or y[3] <= m_end * 1.000001:
            return t, y
        engine = engine.scaled(engine.thrust_vac * share)
    return None


def coast(t, y, seconds, rot):
    """Flight without thrust."""
    idle = Rocket("none", 1e-3, 1e6)
    return burn(t, y, Phase(idle, 0.0, "along"), rot, 1.0, lambda tt, _: tt - t - seconds)


def circular(z):
    return math.sqrt(MU / (RE + z))


def perigee_speed(z_low, z_high):
    """Speed at the low point of an ellipse."""
    a = RE + 0.5 * (z_low + z_high)
    return math.sqrt(MU * (2.0 / (RE + z_low) - 1.0 / a))


# ----------------------------------------------- validation 1: Apollo 11

def saturn_v():
    """Fly AS-506 with its published masses, flow rates and engine cut-off times."""
    rot = earth_speed(28.6, 72.058)                         # azimuth [AP4]
    area = 0.25 * math.pi * 10.06 ** 2                      # diameter [AP5]
    m0 = 2899008.0                                          # release [AP6]
    m_cut = 827292.0                                        # S-IC cut-off [AP6]
    s2 = Rocket("5 J-2", 5141516.0, 423.2, None, "AP6")     # thrust, Isp [AP6]
    s2b = Rocket("4 J-2", 0.8 * 5141516.0, 423.2)           # centre engine out [AP6]
    s2c = Rocket("4 J-2, low ratio", 3.07e6, 427.0)         # after the shift [AP6]
    s4 = Rocket("J-2", 901223.0, 428.7, None, "AP6")        # [AP6]
    m_s2 = 657459.0                                         # mainstage [AP6]
    m_a = m_s2 - s2.flow * (460.6 - 164.5)                  # centre cut-off [AP6]
    m_b = m_a - s2b.flow * (498.0 - 460.6)                  # mixture shift [AP6]
    drop1 = (8910 + 9000) * LB      # escape tower [AP1]; aft ring, most of 11 477 lb [AP1], A
    m_r = m_s2 - s2.flow * 32.0     # both leave about 30 s after ignition [AP6]
    upper = [(s2, area, 1e9, m_r, drop1), (s2, area, 1e9, m_a - drop1, 0.0),
             (s2b, area, 1e9, m_b - drop1, 0.0),
             (s2c, area, 1e9, 213757.0, 213757.0 - 166751.0), (s4, area, 1e9, None, 0.0)]
    v_end, z_end = 7793.1, 191100.0                         # parking orbit [V01]

    def fly(kick, log=None):
        one = first_stage(m0, F1_X5, area, kick, rot, m_cut, ((135.2, 0.8),), log=log)
        if one is None:
            return None
        gap = coast(one[0], one[1], 2.7, rot)
        if gap is None:
            return None
        y = gap[1][:3] + [m_s2]
        two = tangent_ascent(gap[0], y, upper, rot, z_end, v_end, 4.0, (0.5, 1.2e-3))
        return one, two

    def final(kick):
        out = fly(kick)
        return out[1][1][3] if out and out[1] else None

    kick = best(final, 0.2, 5.0, n=13)[1]
    log = []
    one, two = fly(kick, log)
    return rot, kick, one, two, log


def show(name, got, ref, unit, digits=1):
    print(f"  {name:44s}{got:10.{digits}f}{ref:10.{digits}f} {unit:5s}{100*(got/ref-1):+7.1f} %")


def report_saturn():
    rot, kick, one, two, log = saturn_v()
    path = [(t,) + relative(y, rot) for t, y in log]
    sonic = next(p for p in path if p[4] >= 1.0)
    top_q = max(path, key=lambda p: p[5])
    z, v, _, _, _ = relative(one[1], rot)
    print("Saturn V, Apollo 11: calculated, flown, error")
    print(f"  (tilt chosen for the largest mass in orbit: {kick:.2f} degrees)")
    show("first stage cut-off time", one[0], 161.6, "s")
    show("altitude at cut-off [V01, separation]", z / 1000, 66.7, "km")
    show("speed over ground at cut-off [AP4]", v, 7882.9 * 0.3048, "m/s", 0)
    show("time of Mach 1 [AP4]", sonic[0], 66.3, "s")
    show("altitude of Mach 1 [AP4]", sonic[1] / 1000, 7.84, "km", 2)
    show("largest dynamic pressure [AP4]", top_q[5] / 1000, 35.2, "kPa")
    show("its time [AP4]", top_q[0], 83.0, "s")
    show("arrival in parking orbit [V01]", two[0], 699.3, "s")
    show("mass in parking orbit [AP6]", two[1][3] / 1000, 135.4, "t")
    return two[1][3] / 135400.0 - 1.0


# ----------------------------------------------- validation 2: Falcon 9

def falcon9(reserve, prop1, dry1, prop2, dry2, fairing=2400.0):
    """Payload to a 200 km circular orbit from 28.5 degrees, due east.
    reserve = first stage propellant kept for landing."""
    rot = earth_speed(28.5, 90.0)
    area = 0.25 * math.pi * 3.66 ** 2 * 2.0     # the 5.2 m fairing doubles the section
    v_end, z_end = circular(200e3), 200e3

    def leftover(payload, kick):
        m2 = prop2 + dry2 + payload
        m0 = prop1 + dry1 + m2 + fairing
        one = first_stage(m0, MERLIN_X9, area, kick, rot, m0 - prop1 + reserve, amax=4.5 * G0)
        if one is None:
            return None
        gap = coast(one[0], one[1], 8.0, rot)
        if gap is None:
            return None
        y = gap[1][:3] + [m2 + fairing]
        flow = MERLIN_VAC.flow
        ups = [(MERLIN_VAC, area, 1e9, m2 + fairing - 40.0 * flow, fairing),
               (MERLIN_VAC, area, 5 * G0, None, 0.0)]
        two = tangent_ascent(gap[0], y, ups, rot, z_end, v_end, 5.0, (0.6, 1.5e-3))
        return None if two is None else two[1][3] - dry2 - payload

    lo, hi = 5000.0, 35000.0
    for _ in range(9):
        mid = 0.5 * (lo + hi)
        top = best(lambda k: leftover(mid, k), 0.3, 6.3, n=9, rounds=2)
        if top is not None and top[0] > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def report_falcon():
    print("Falcon 9 to low orbit, payload: calculated, published [LV25], error")
    sets = (("masses of [LV25]", 410900, 22200, 107500, 4000),
            ("masses of [LV24]", 418700, 27200, 111500, 4500))
    errors = []
    for name, p1, d1, p2, d2 in sets:
        a = falcon9(0.0, p1, d1, p2, d2)
        b = falcon9(25000.0, p1, d1, p2, d2)      # landing propellant [LV24]
        show(f"expended, {name}", a / 1000, 22.8, "t")
        show(f"first stage landing at sea, {name}", b / 1000, 18.5, "t")
        errors += [a / 22800 - 1, b / 18500 - 1]
    return errors


# ------------------------------------------- winged stage that pulls up

V_MIN_Q = 4000.0        # Pa: below this pressure the wing no longer steers, A


def unit_engine(tw, isp, exit_ratio):
    """Engine for 1 kg of vehicle. exit_ratio = share of vacuum thrust lost at sea level."""
    return Rocket("unit", tw * G0, isp, tw * G0 * (1.0 - exit_ratio))


def release(mach, z0, gamma0, rot):
    """State of 1 kg of vehicle at this Mach number, altitude and path angle."""
    v = mach * air(z0)[2]
    return [RE + z0, v * math.sin(gamma0), v * math.cos(gamma0) + rot, 1.0]


def pull_up(t, y, engine, angle, rot, body, m_min, log=None, load=2.0):
    """Turn up to the path angle with the wing (thrust along the speed), load in g."""
    cda, wing, drag, amax, qmax = body
    target = math.radians(angle)
    if relative(y, rot)[2] >= target:
        return t, y
    ph = Phase(engine, cda, "lift", amax * G0, qmax, wing=wing, load=load, drag=drag)
    return burn(t, y, ph, rot, 1.0,
                lambda _, s: max(relative(s, rot)[2] - target, m_min - s[3]), log)


def climb(t, y, engine, rot, body, m_min, log=None):
    """Constant path angle held by the wing until the air is too thin."""
    cda, wing, drag, amax, qmax = body
    ph = Phase(engine, cda, "hold", amax * G0, qmax, wing=wing, drag=drag)

    def stop(_, s):
        thin = V_MIN_Q - relative(s, rot)[4] if s[0] - RE > 25000.0 else -1.0
        return max(thin, m_min - s[3])
    return burn(t, y, ph, rot, 2.0, stop, log)


def finish(t, y, engine, rot, body, z_end, z_apogee, then=None):
    """From a clear sky to the low point of the transfer ellipse: final mass.
    then = (engine, mass): second way of running the engine below this mass."""
    v_end = perigee_speed(z_end, z_apogee)
    burns = [(engine, body[0], body[3] * G0, None, 0.0)]
    if then and y[3] > then[1] * 1.0001:
        burns = [(engine, body[0], body[3] * G0, then[1], 0.0),
                 (then[0], body[0], body[3] * G0, None, 0.0)]
    elif then:
        burns = [(then[0], body[0], body[3] * G0, None, 0.0)]
    two = tangent_ascent(t, y, burns, rot, z_end, v_end, 6.0, (0.4, 1.2e-3))
    return None if two is None else two[1][3]


@lru_cache(maxsize=None)
def winged_ascent(mach, z0, gamma0, tw, isp, exit_ratio, cda, wing, rot, drag=1.0,
                  z_end=100e3, z_apogee=500e3, amax=3.0, qmax=40e3, load=2.0, second=None):
    """Orbiter released in flight: (final mass / initial mass, climb angle).

    tw = vacuum thrust / weight; cda, wing = body section and wing area in m2/kg.
    load = turn after the release, g. second = (mass share, tw, isp): from this share of
    the initial mass on, the engine runs in another way (three-propellant engine).
    """
    engine = unit_engine(tw, isp, exit_ratio)
    low = second[0] if second else 0.2
    after = unit_engine(second[1], second[2], 0.0) if second else None
    body = (cda, wing, drag, amax, qmax)
    y0 = release(mach, z0, gamma0, rot)

    def to_orbit(angle):
        out = pull_up(0.0, y0, engine, angle, rot, body, 0.3, load=load)
        if out is None or out[1][3] < 0.31:
            return None
        out = climb(out[0], out[1], engine, rot, body, low)
        if second and out is not None and out[1][3] <= low * 1.0001:
            out = climb(out[0], out[1], after, rot, body, 0.2)
        if out is None or out[1][3] < 0.21:
            return None
        return finish(out[0], out[1], engine, rot, body, z_end, z_apogee,
                      (after, low) if second else None)

    top = best(to_orbit, 5.0, 65.0, n=7, rounds=2)
    return (0.0, 0.0) if top is None else top


def ground_range(log, rot):
    """Distance over the ground of a recorded flight, m."""
    x = 0.0
    for (t0, y0), (t1, y1) in zip(log, log[1:]):
        x += (t1 - t0) * 0.5 * (y0[2] + y1[2] - rot * (y0[0] + y1[0]) / RE)
    return x


@lru_cache(maxsize=None)
def boosted_ascent(start, tw1, isp1, exit1, cda1, wing1, m_cut, tw2, isp2, exit2,
                   cda2, rot, drag=1.0, z_end=100e3, z_apogee=500e3, load=2.0):
    """First stage burns down to the mass share m_cut, then the orbiter goes on.

    start = None for a vertical take-off, or (mach, altitude) for a winged one, with the
    path angle in radians as third value when it is not level. load = turn, g.
    Returns (orbiter final mass / initial mass, steering angle, separation state),
    separation = altitude, speed, path angle, Mach, pressure, range.
    """
    one = unit_engine(tw1, isp1, exit1)
    two = unit_engine(tw2, isp2, exit2)
    body1 = (cda1, wing1, drag, 4.0, 45e3)

    def boost(angle, log=None):
        if start is None:
            return first_stage(1.0, one, cda1, angle, rot, m_cut, drag=drag, amax=4 * G0, log=log)
        y0 = release(start[0], start[1], start[2] if len(start) > 2 else 0.0, rot)
        out = pull_up(0.0, y0, one, angle, rot, body1, m_cut, log, load)
        if out is None or out[1][3] <= m_cut + 1e-4:
            return None
        out = climb(out[0], out[1], one, rot, body1, m_cut, log)
        if out is None or out[1][3] <= m_cut + 1e-4:
            return out
        ph = Phase(one, cda1, "along", 4 * G0, drag=drag)
        return burn(out[0], out[1], ph, rot, 2.0, lambda _, s: m_cut - s[3], log)

    def to_orbit(angle):
        out = boost(angle)
        out = coast(out[0], out[1], 5.0, rot) if out else None
        if out is None or relative(out[1], rot)[4] > 8000.0:
            return None                     # too much air for a safe separation
        y = out[1][:3] + [1.0]
        return finish(out[0], y, two, rot, (cda2, 0.0, drag, 3.0, 1e9), z_end, z_apogee)

    lo, hi = (0.3, 8.0) if start is None else (10.0, 70.0)
    top = best(to_orbit, lo, hi, n=9, rounds=2)
    if top is None:
        return 0.0, 0.0, None
    log = []
    out = boost(top[1], log)
    z, v, gamma, mach, q = relative(out[1], rot)
    return top[0], top[1], (z, v, gamma, mach, q, ground_range(log, rot))


# ------------------------------------------------- air-breathing climb

# Lift/drag of a booster carrying its orbiter, and the dynamic pressure of the
# path: read by eye on figure 12 of [BT1], about +-5 %
BT_MACH = (0.3, 0.5, 0.7, 0.9, 1.0, 1.1, 1.5, 2.0, 3.0, 4.0, 5.0, 6.5)
BT_LD = (5.9, 5.9, 4.6, 4.4, 2.5, 1.55, 1.80, 1.95, 2.12, 2.38, 2.27, 1.97)
# Path of this study: Mach, dynamic pressure Pa. Maximum 71.8 kPa [BT2]; climb near
# Mach 0.9 then shallow dive, also [BT2]; values between are A
PATH_MACH = (0.3, 0.5, 0.85, 0.95, 1.1, 1.3, 1.6, 8.0)
PATH_Q = (6.5e3, 12e3, 16e3, 22e3, 45e3, 60e3, 71.8e3, 71.8e3)


def drag_ratio(mach, q):
    """Drag / weight at 1 g. The published value is split in a part that grows
    with q and a lift part that falls with q (share of lift drag: A)."""
    ref = table(mach, PATH_MACH, PATH_Q)
    share = 0.35 if mach < 0.95 else min(0.30, 0.03 + 0.05 * (mach - 1.0))
    k = q / ref
    return ((1.0 - share) * k + share / k) / table(mach, BT_MACH, BT_LD)


# A second set, from an aircraft that flew. XB-70 measured in flight [XBF]: drag
# coefficient 0.016 at Mach 0.93 and 0.028 at Mach 1.06 for a lift coefficient near 0.16,
# largest lift/drag 9.5 near Mach 0.93 and 6.5 near Mach 2.5. Lift drag: 0.31 x CL2 from the
# subsonic pair, then linear theory for a thin wing, sqrt(M2-1)/4 x CL2 (textbook). The
# friction part follows (C), is kept constant after Mach 2.5 (A).
XB_MACH = (0.93, 1.06, 1.2, 2.5)
XB_CD0 = (0.0080, 0.0201, 0.0201, 0.0103)
WING_LOAD = 488.2           # kg/m2 at take-off, as masses.JET_WING_LOAD
ON_BACK = 1.3               # friction drag with the upper stage half buried in the back, A


def flown_drag_ratio(mach, q, mass, on_back=ON_BACK):
    """Drag / weight at 1 g on the XB-70 polar. mass = share of take-off mass left."""
    lift = mass * WING_LOAD * G0 / q
    k = max(0.31, 0.25 * math.sqrt(max(0.0, mach * mach - 1.0)))
    return (on_back * table(mach, XB_MACH, XB_CD0) + k * lift * lift) / lift


@lru_cache(maxsize=None)
def jet_climb(mach_end, tw, ram_area, ram_fuel, q_end=None, drag=1.0, dip=1.0,
              dip_time=0.0, thrust=1.0, ram_isp=1.0, scram_area=0.0, polar="paper",
              scram_gain=1.0, on_back=ON_BACK):
    """Climb of 1 kg of vehicle from Mach 0.3 to mach_end on the fixed path.

    tw: static thrust / weight of the turbojets; ram_area: intake m2 per kg.
    scram_area: intake of the separate hydrogen scramjet duct, lit at Mach 5.
    polar: "paper" = Beta II, "flown" = XB-70 measurements.
    The thrust is multiplied by dip during dip_time at the hand-over (Mach 3).
    Returns jet fuel, ramjet fuel, time, range, smallest thrust/drag and its Mach,
    altitude, scramjet fuel, or None when the thrust cannot pass the drag.
    """
    m, t, x, jp, rf, sf = 1.0, 0.0, 0.0, 0.0, 0.0, 0.0
    worst, where = 1e9, 0.0
    hand = min(mach_end, TJ_MACH_MAX)
    dm, mach = 0.02, 0.3
    dipped = mach_end <= TJ_MACH_MAX or dip_time == 0.0 or ram_area == 0.0
    path = lambda mm: table(mm, PATH_MACH, PATH_Q) if q_end is None or mm < mach_end - 0.5 \
        else table(mach_end, PATH_MACH, PATH_Q) + (mm - mach_end + 0.5) / 0.5 * \
        (q_end - table(mach_end, PATH_MACH, PATH_Q))
    z = altitude_for_q(mach, path(mach))
    while mach < mach_end - 1e-9:
        q = path(mach)
        p, _, a = air(z)
        v = mach * a
        tj = thrust * tw * G0 * turbojet_ratio(mach, p) if mach < hand else 0.0
        rj, isp = ramjet_thrust(mach, z, ram_area * thrust, ram_fuel) if ram_area else (0.0, 1.0)
        z2 = altitude_for_q(mach + dm, path(mach + dm))
        v2 = (mach + dm) * air(z2)[2]
        sj, s_isp = scramjet_thrust(mach, q, v, scram_area * thrust) if scram_area else (0.0, 1.0)
        sj, s_isp = sj * scram_gain, s_isp * scram_gain
        d = drag * m * G0 * (drag_ratio(mach, q / m) if polar == "paper"
                             else flown_drag_ratio(mach, q, m, on_back))
        if not dipped and mach >= hand - 1e-9:
            dipped = True                     # thrust lost at constant speed and height:
            lost = (1.0 - dip) * (tj + rj) * dip_time       # impulse to be paid again
            extra = lost / max(1e-3, rj - d) if rj > d else None
            if extra is None:
                return None
            burnt = rj / (G0 * isp * ram_isp) * extra
            m, rf, t, x = m - burnt, rf + burnt, t + extra, x + extra * v
        ratio = (tj + rj + sj) / d
        if ratio < worst:
            worst, where = ratio, mach
        if ratio <= 1.02:
            return None
        gain = 0.5 * (v2 * v2 - v * v) + G0 * (z2 - z)      # energy per kg
        dt = gain * m / ((tj + rj + sj - d) * 0.5 * (v + v2))
        fj = tj / (G0 * turbojet_isp(mach)) * dt
        fr = rj / (G0 * isp * ram_isp) * dt
        fs = sj / (G0 * s_isp * ram_isp) * dt
        m, jp, rf, sf = m - fj - fr - fs, jp + fj, rf + fr, sf + fs
        t, x = t + dt, x + v * dt
        mach, z = mach + dm, z2
    return jp, rf, t, x, worst, where, z, sf


def main():
    err_s = report_saturn()
    print()
    err_f = report_falcon()
    print()
    worst = max([abs(err_s)] + [abs(e) for e in err_f])
    print(f"Mass in orbit, Saturn V: {100*err_s:+.1f} %. Payload, Falcon 9: "
          + ", ".join(f"{100*e:+.0f} %" for e in err_f))
    print("Criterion set before the run: 5 % on Saturn V, 15 % on Falcon 9:",
          "PASS" if abs(err_s) < 0.05 and worst < 0.15 else "FAIL")


if __name__ == "__main__":
    main()
