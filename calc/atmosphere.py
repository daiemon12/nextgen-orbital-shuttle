"""US Standard Atmosphere 1976, 0 to 86 km, then an isothermal tail.

Source of every constant: D01 (see calc/README.md).
Level reached: calculated. Above 86 km the tail is an approximation; the drag
there is below 0.1 % of the weight of every vehicle studied.
"""
import math

G0 = 9.80665            # m/s2, standard gravity (D01)
R_AIR = 287.053         # J/(kg K), dry air (D01)
GAMMA = 1.4             # ratio of specific heats (D01)
R_GEO = 6356766.0       # m, radius used for the geopotential altitude (D01)
P_SL = 101325.0         # Pa (D01)
T_SL = 288.15           # K (D01)
H_TOP = 84852.0         # m, geopotential altitude at 86 km (D01)

# base geopotential altitude m, temperature gradient K/m (D01)
LAYERS = ((0.0, -0.0065), (11000.0, 0.0), (20000.0, 0.001), (32000.0, 0.0028),
          (47000.0, 0.0), (51000.0, -0.0028), (71000.0, -0.002))

STEP = 100.0            # m, spacing of the fast table (numerical choice)
Z_MAX = 200000.0        # m, no air above (numerical choice)


def _layer(t0, p0, lapse, dh):
    """Temperature and pressure at dh above the base of one layer."""
    t = t0 + lapse * dh
    if lapse == 0.0:
        return t, p0 * math.exp(-G0 * dh / (R_AIR * t0))
    return t, p0 * (t / t0) ** (-G0 / (R_AIR * lapse))


def exact(z):
    """Temperature K, pressure Pa, density kg/m3, speed of sound m/s at z metres."""
    h = R_GEO * z / (R_GEO + z)
    t, p = T_SL, P_SL
    for i, (base, lapse) in enumerate(LAYERS):
        top = LAYERS[i + 1][0] if i + 1 < len(LAYERS) else H_TOP
        dh = min(h, top) - base
        if dh <= 0.0:
            break
        t, p = _layer(t, p, lapse, dh)
    if h > H_TOP:
        p *= math.exp(-G0 * (h - H_TOP) / (R_AIR * t))
    return t, p, p / (R_AIR * t), math.sqrt(GAMMA * R_AIR * t)


_TABLE = [exact(i * STEP) for i in range(int(Z_MAX / STEP) + 2)]


def air(z):
    """Pressure, density, speed of sound: linear interpolation in the table."""
    if z <= 0.0:
        _, p, rho, a = _TABLE[0]
        return p, rho, a
    if z >= Z_MAX:
        return 0.0, 0.0, _TABLE[-1][3]
    x = z / STEP
    i = int(x)
    f = x - i
    lo, hi = _TABLE[i], _TABLE[i + 1]
    return (lo[1] + f * (hi[1] - lo[1]), lo[2] + f * (hi[2] - lo[2]),
            lo[3] + f * (hi[3] - lo[3]))


def altitude_for_pressure(p):
    """Altitude in metres where the static pressure is p (bisection)."""
    lo, hi = 0.0, Z_MAX
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if air(mid)[0] > p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def altitude_for_q(mach, q):
    """Altitude where flight at this Mach number has the dynamic pressure q."""
    return altitude_for_pressure(2.0 * q / (GAMMA * mach * mach))


# Published check values of the 1976 standard: geometric altitude m, Pa, kg/m3 (D01)
CHECKS = ((0.0, 101325.0, 1.2250), (11019.0, 22632.0, 0.36392),
          (20063.0, 5474.9, 0.088035), (32162.0, 868.02, 0.013225),
          (47350.0, 110.91, 0.0014275), (71802.0, 3.9564, 6.4211e-5))


def main():
    print("US Standard Atmosphere 1976, check against the published table (D01)")
    print("   z km        p Pa   error %     rho kg/m3   error %")
    worst = 0.0
    for z, p_ref, rho_ref in CHECKS:
        _, p, rho, _ = exact(z)
        ep, er = 100 * (p / p_ref - 1), 100 * (rho / rho_ref - 1)
        worst = max(worst, abs(ep), abs(er))
        print(f"{z/1000:7.3f} {p:11.4g} {ep:9.3f} {rho:13.5g} {er:9.3f}")
    print(f"largest error {worst:.3f} %:", "pass" if worst < 0.1 else "FAIL")


if __name__ == "__main__":
    main()
