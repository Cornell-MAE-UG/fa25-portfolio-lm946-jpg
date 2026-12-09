"""
MAE 3270 - Horizontally indicating torque wrench (3/8 in drive, 600 in-lbf)
Hand-calculation design script: baseline check + final design + material comparison.

Run:  python torque_wrench_design.py

Model: the handle is a cantilever clamped at the drive (x = 0). The user's force P = T/L acts
sideways (y) at x = L, so the handle bends in the plane of its width h:
    I(x) = b(x) h(x)^3 / 12,   M(x) = P (L - x),   sigma(x) = M(x) (h/2) / I(x)
Load-point deflection (unit-load / virtual work, valid for any b(x), h(x)):
    delta = integral_0^L  M(x) (L - x) / (E I(x)) dx      (uniform bar -> P L^3 / 3EI)
Failure checks at the rated torque (fully reversed +/-600 in-lbf, 1e5 cycles):
    yield        X_o = S_y / sigma_max                       (ductile; brittle -> S_u)
    crack growth X_K = K_IC / K_I,  K_I = 1.12 sigma sqrt(pi a),  a = 0.04 in edge crack
    fatigue      X_S = S_f(1e5, R = -1) / sigma_a,  sigma_a = sigma_max (R = -1)
Extra check (not in the handout's hand-calc model): torsion of the 3/8 in square drive,
    tau = T / (0.208 a^3) (Roark),   von Mises = sqrt(3) tau,   X_drive = S_y / von Mises
"""
import numpy as np

_trapz = getattr(np, "trapezoid", None) or np.trapz   # numpy 2.x / 1.x

T_RATED = 600.0        # in-lbf
A_CRACK = 0.04         # in
Y_EDGE = 1.12          # edge-crack geometry factor
REQ = dict(delta=1.0, X_o=2.0, X_K=2.0, X_S=1.5)

# ------------------------------------------------------------------ materials
# Units: psi, psi*sqrt(in), lb/in^3, $/lb.
# 17-4PH H900 values: Granta EduPack Level 3, "Stainless steel, martensitic, 17-4PH, H900, wrought".
# Strengths use the LOW end of Granta's range (design to minimum properties); E uses Granta's
# room-temperature value (29.3 Msi); the deflection is also checked at the stiffest E (30 Msi).
MATERIALS = {
    "M42 Steel (baseline)": dict(E=32.0e6, nu=0.29, sy=370e3, KIC=15e3, sf=150e3, rho=0.29,
                                 cost=6.0, recyclable="yes", fresh_water="acceptable",
                                 machinability="average"),
    "Stainless 17-4PH H900": dict(E=29.3e6, nu=0.275, sy=170e3, KIC=43e3, sf=77.3e3, rho=0.282,
                                  cost=3.18, recyclable="yes", fresh_water="excellent",
                                  machinability="machining speed 40 sfm (rough in Cond. A, age to H900)"),
}
# Granta ranges: E 28.6-30 Msi (29.3 at 73 F), nu 0.27-0.281, Sy 170-188 ksi, Su 190-210 ksi,
# KIC 43-52.6 ksi*sqrt(in), fatigue model (R=-1): 77-106 ksi at 1e5 cycles (51.8-80.1 ksi at 1e7),
# density 0.281-0.283 lb/in^3, price 2.99-3.36 USD/lb, fresh water: excellent, recycle: yes.

# ------------------------------------------------------------------ geometry
BASELINE = dict(kind="uniform", L=16.0, h=0.45, b=0.5)

# Final design (inches). Round head around the drive, smooth (cosine) width blend from the
# head to the blade, then a blade of constant width h whose thickness tapers b0 -> b1.
DESIGN = dict(kind="tapered", L=16.0, W_head=0.75, x_head=0.375, x_t=1.50,
              h=0.25, b0=1.10, b1=0.50)
KT_BLEND = 1.06        # estimated stress concentration at the end of the smooth width blend
                       # (conservative: the ANSYS path stress showed Kt close to 1.0)


def profile(g, n=8001):
    x = np.linspace(0.0, g["L"], n)
    if g["kind"] == "uniform":
        return x, np.full_like(x, g["h"]), np.full_like(x, g["b"])
    h = np.full_like(x, g["h"])
    h[x < g["x_head"]] = g["W_head"]
    s_mask = (x >= g["x_head"]) & (x < g["x_t"])
    s = (x[s_mask] - g["x_head"]) / (g["x_t"] - g["x_head"])
    h[s_mask] = g["h"] + (g["W_head"] - g["h"]) * 0.5 * (1 + np.cos(np.pi * s))
    b = np.full_like(x, g["b0"])
    t = x > g["x_t"]
    b[t] = g["b0"] + (g["b1"] - g["b0"]) * (x[t] - g["x_t"]) / (g["L"] - g["x_t"])
    return x, h, b


def analyze(name, mat, g, Kt=1.0, T=T_RATED):
    L = g["L"]
    P = T / L
    x, h, b = profile(g)
    I = b * h**3 / 12
    Mx = P * (L - x)
    sig = Mx * (h / 2) / I
    i = int(sig.argmax())
    s_nom = sig[i]
    s_max = Kt * s_nom
    delta = _trapz(Mx * (L - x) / (mat["E"] * I), x)
    # drive twist adds to the load-point deflection (0.1 in of unclamped drive)
    G = mat["E"] / (2 * (1 + mat["nu"]))
    a = 0.375
    twist = T * 0.1 / (0.141 * a**4 * G)
    tau = T / (0.208 * a**3)
    # weight: handle + head behind the drive + drive
    vol = _trapz(b * h, x)
    if g["kind"] == "tapered":
        vol += np.pi * (g["W_head"] / 2) ** 2 / 2 * g["b0"]      # half-disc behind drive
        vol += a**2 * 0.5                                          # the drive itself
    # (baseline: handle bar only, to match the handout's 1.04 lb)
    W = mat["rho"] * vol
    K = Y_EDGE * s_max * np.sqrt(np.pi * A_CRACK)
    r = dict(P=P, delta=delta, delta_twist=delta + twist * L, s_nom=s_nom, s_max=s_max,
             x_max=x[i], X_o=mat["sy"] / s_max, K=K, X_K=mat["KIC"] / K, X_S=mat["sf"] / s_max,
             W=W, cost=W * mat["cost"], tau=tau, X_drive=mat["sy"] / (np.sqrt(3) * tau))

    ok = lambda v, req: "OK" if v >= req else "FAILS"
    print(f"\n=== {name} ===")
    print(f"P = T/L = {P:.2f} lbf")
    print("Stress and deflection")
    print(f"  load point deflection = {delta:.3f} in  ({ok(delta, 1.0)})"
          f"   [+ drive twist: {r['delta_twist']:.3f} in]")
    kt_txt = f" (nominal {s_nom/1e3:.2f} ksi x Kt {Kt})" if Kt != 1.0 else ""
    print(f"  max normal stress     = {s_max/1e3:.2f} ksi at x = {x[i]:.2f} in{kt_txt}")
    print("Safety factors")
    print(f"  strength   X_o = {r['X_o']:.2f} ({ok(r['X_o'], 2.0)})")
    print(f"  crack      X_K = {r['X_K']:.2f} ({ok(r['X_K'], 2.0)})   K_I = {K/1e3:.2f} ksi*sqrt(in)")
    print(f"  fatigue    X_S = {r['X_S']:.2f} ({ok(r['X_S'], 1.5)})")
    print(f"  drive torsion: tau = {tau/1e3:.1f} ksi, von Mises {np.sqrt(3)*tau/1e3:.1f} ksi,"
          f" X = {r['X_drive']:.2f}")
    print("Environmental and economic")
    print(f"  weight = {W:.2f} lb, material cost = ${r['cost']:.2f}")
    print(f"  recyclable: {mat['recyclable']}, fresh water: {mat['fresh_water']},"
          f" machinability: {mat['machinability']}")
    return r


if __name__ == "__main__":
    analyze("BASELINE - M42 Steel", MATERIALS["M42 Steel (baseline)"], BASELINE)
    r = analyze("FINAL DESIGN - 17-4PH H900", MATERIALS["Stainless 17-4PH H900"], DESIGN, Kt=KT_BLEND)
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        r30 = analyze("", dict(MATERIALS["Stainless 17-4PH H900"], E=30.0e6), DESIGN, Kt=KT_BLEND)
    print(f"  deflection with the stiffest Granta modulus (30 Msi) = {r30['delta']:.3f} in")

    # Sizing study: root thickness b0 (all other dimensions fixed)
    print("\n=== Root thickness sweep (17-4PH H900) ===")
    print(" b0 (in)  delta (in)  sigma (ksi)   X_o    X_K    X_S   W (lb)")
    for b0 in (1.000, 1.050, 1.075, 1.100, 1.125):
        with contextlib.redirect_stdout(io.StringIO()):
            s = analyze("", MATERIALS["Stainless 17-4PH H900"], dict(DESIGN, b0=b0), Kt=KT_BLEND)
        print(f"  {b0:.3f}    {s['delta']:.3f}      {s['s_max']/1e3:5.1f}      {s['X_o']:.2f}   "
              f"{s['X_K']:.2f}   {s['X_S']:.2f}   {s['W']:.2f}")
