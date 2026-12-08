---
layout: project
title: "Pitch Perfect"
subtitle: "Aircraft Pitch Control of a North American Navion"
image: /assets/images/apc.png
imagealt: "Aircraft pitch control of a North American Navion"
---

<style>
  /* Page-specific layout for this project page only */
  .project-image { float: none; display: block; width: 100%; max-width: 100%; margin: 0 0 2rem 0; }
  .fmd-meta { font-size: 0.95rem; line-height: 1.75; padding: 0.9rem 0; margin-bottom: 2rem;
              border-top: 1px solid #d9dbe1; border-bottom: 1px solid #d9dbe1; }
  .fmd-meta p { margin: 0; }
  .fmd h2 { font-size: 1.45rem; margin-top: 2.75rem; margin-bottom: 0.9rem; }
  .fmd h3 { font-size: 1.15rem; margin-top: 2rem; margin-bottom: 0.7rem; }
  .fmd hr { margin: 2.75rem 0 0; opacity: 0.15; }
  .fmd p, .fmd li { text-align: left; }
  .fmd ul { padding-left: 1.2rem; }
  .fmd li { margin-bottom: 0.35rem; }
  .fmd figure { margin: 1.25rem 0 1.75rem; }
  .fmd figure img, .fmd figure video { display: block; width: 100%; border-radius: 6px; }
  .fmd figcaption { font-size: 0.85rem; color: #6c757d; margin-top: 0.45rem; }
  .fmd .ratio { margin-bottom: 0.5rem; }
  .fmd table { font-size: 0.9rem; margin: 1.25rem 0 1.75rem; }
  .fmd table td:first-child { white-space: nowrap; }
  .fmd blockquote { margin: 0.75rem 0 1rem; padding: 0.5rem 0.9rem; border-left: 3px solid #3a3f58;
                    background: #eef0f4; font-family: Georgia, serif; }
  .fmd blockquote p { margin: 0; }

  /* Additions for this page: bordered tables, centered figures, embedded PDF */
  .fmd table { border-collapse: collapse; width: 100%; }
  .fmd th, .fmd td { border: 1px solid #d9dbe1; padding: 6px 10px; text-align: left; vertical-align: top; }
  .fmd th { background: #f2f4f7; }
  .fmd figure img { margin: 0 auto; height: auto; }
  .fmd figcaption, .fmd .pp-caption { text-align: center; }
  .fmd .pp-caption { font-size: 0.85rem; color: #6c757d; margin: -1.25rem 0 1.75rem; }
  .pp-pdf { display: block; width: 100%; height: 900px; border: 1px solid #d9dbe1; border-radius: 6px; }
</style>

<div class="fmd" markdown="1">

<div class="fmd-meta" markdown="1">

**Course:** MAE 3260: System Dynamics, Cornell University (Fall 2026)<br>
**Team:** Labhya Mehta, Katelyn Fu, and Timothy Duffy<br>
**My role:** Nonlinear model of the aircraft<br>
**Tools:** MATLAB, GNU Octave

</div>

## Overview

### Project goal

Find out how a pitch controller keeps an airplane in straight, level flight despite gusts and noisy sensors, using the North American Navion as the example aircraft. This was the MAE 3260: System Dynamics final group project, completed with Katelyn and Timothy.

### My role

I built the nonlinear model of the aircraft. That meant deriving the pitch-plane equations of motion from a free-body diagram, solving for the trim (equilibrium) condition, linearizing the model into the state-space matrices A, B, and E that my teammates used, and testing where that linear model stops being trustworthy.

### Result

The linear model is accurate to within 1% for small elevator inputs and stays within 8% up to a 10° elevator input. It predicts the steady-state angle of attack exactly, but overpredicts the steady-state speed change by 18%. The team's pitch controller was designed on the linear model and also worked when flown on my nonlinear model.

| Quantity | Value |
|---|---|
| Aircraft and flight condition | North American Navion, level flight at sea level, V₀ = 176 ft/s (≈ 104 knots) |
| Trim (solved with Newton's method) | α₀ = −0.055°, δe₀ = +0.040°, thrust T₀ = 336.7 lb |
| Short-period mode | λ = −2.50 ± 2.56i, ωn = 3.57 rad/s, ζ = 0.70, period 2.5 s |
| Phugoid mode | λ = −0.017 ± 0.214i, ωn = 0.214 rad/s, ζ = 0.079, period 29.4 s |
| Linear-model error (peak pitch angle) | 0.8% for a 1° doublet; 7.8% for a 10° doublet |
| Steady state after a held −1° elevator step | Δα = +1.351° in both models; speed drop 21.6 ft/s (linear) vs. 18.4 ft/s (nonlinear) |

### MAE 3260 concepts used

State space, block diagrams, steady-state behavior (final-value theorem), and stability from eigenvalues. Across the whole team project: feedback control law, command following, and disturbance rejection.

---

## 1. The System

Pitch control keeps an aircraft's nose where the pilot or autopilot wants it. Deflecting the elevator on the horizontal tail changes the pitching moment about the center of gravity (CG); the aircraft rotates, and its angle of attack, speed, and flight path follow.

We chose the North American Navion, a four-seat general-aviation airplane from the late 1940s, because it is one of the best-documented aircraft in flight dynamics. It flew as a research aircraft, its stability derivatives were measured in flight tests [2], and a complete data set appears in Nelson's textbook [1]. Every number in the model has a published source, so the results can be checked.

The team split the work as a chain:

1. Me (Labhya): nonlinear model → trim → linearization → A, B, E matrices, plus validation.
2. Katelyn: state-space model with disturbance and sensor-noise inputs, built on my matrices.
3. Tim: sensor and actuator models, a feedback controller, and the closed-loop simulation.

Because the controller is designed on the linear model, the key question in my section was: how far from trim can the linear model be trusted?

---

## 2. Free-Body Diagram and Assumptions

<figure class="pp-fig">
  <img src="{{ "/assets/images/navion_fbd.png" | relative_url }}" alt="Free-body diagram of the Navion in the pitch plane" style="max-width: 700px;">
  <figcaption>Figure 1: Free-body diagram of the Navion in the pitch plane, drawn in MATLAB (<code>navion_fbd.m</code>). All forces act at the CG; angles are exaggerated for clarity.</figcaption>
</figure>

Lift L acts perpendicular to the flight velocity V, drag D acts opposite V, thrust T acts along the body axis x<sub>b</sub>, and weight W acts straight down. The elevator δe changes the pitching moment M. The body axes (x<sub>b</sub> forward, z<sub>b</sub> down) are fixed at the CG and aligned with the relative wind at trim, so the trim angle of attack α and pitch angle θ are both close to zero.

### Assumptions

- Rigid body, flat non-rotating Earth, and constant air density (short, low-altitude flight).
- Longitudinal motion only: in symmetric flight, pitch does not couple into roll or yaw.
- Fixed thrust at its trim value, acting through the CG.
- Linear aerodynamic coefficients: lift never stalls. This is the model's main limit (Section 5.3).

---

## 3. Nonlinear Equations of Motion

### 3.1 Rigid-body equations

Newton's second law in the rotating body frame gives four first-order equations for the state x = [u w q θ]ᵀ (forward velocity, vertical velocity, pitch rate, pitch angle):

| Eq. | Equation |
|---|---|
| (1) | m(u̇ + qw) = X − mg sin θ |
| (2) | m(ẇ − qu) = Z + mg cos θ |
| (3) | Iyy q̇ = M |
| (4) | θ̇ = q |

The qw and qu terms appear because the axes rotate with the aircraft.

### 3.2 Aerodynamics

The forces and moment depend on the airspeed V = √(u² + w²), the angle of attack α = tan⁻¹(w/u), and the dynamic pressure q̄ = ½ρV²:

| Eq. | Equation |
|---|---|
| (5) | X = T − D cos α + L sin α |
| (6) | Z = −D sin α − L cos α |
| (7) | L = q̄ S CL, D = q̄ S CD, M = q̄ S c̄ Cm |
| (8) | CL = CL0 + CLα α + CLq (q c̄ / 2V) + CLδe δe |
| (9) | CD = CD0 + K CL², with K = CDα / (2 CL0 CLα) = 0.0906 and CD0 = 0.0348 |
| (10) | Cm = Cmα α + Cmα̇ (α̇ c̄ / 2V) + Cmq (q c̄ / 2V) + Cmδe δe |

I fitted the drag polar (9) so that it matches both the tabulated trim drag coefficient and its slope CDα.

Cm depends on α̇, and α̇ depends on ẇ, so the equations look implicit (an algebraic loop). Because the lift equation has no α̇ term, I solved equation (2) for ẇ first, then computed α̇ = (u ẇ − w u̇)/V², then evaluated equation (3). A vertical gust w<sub>g</sub> (positive up) enters only through the aerodynamics, which see the air-relative velocity w + w<sub>g</sub>.

| Parameter | Value | Parameter | Value | Parameter | Value |
|---|---|---|---|---|---|
| W (weight) | 2750 lb | CL0 (trim) | 0.41 | Cmα | −0.683 rad⁻¹ |
| S (wing area) | 184 ft² | CLα | 4.44 rad⁻¹ | Cmα̇ | −4.36 rad⁻¹ |
| c̄ (mean chord) | 5.7 ft | CLq | 3.8 rad⁻¹ | Cmq | −9.96 rad⁻¹ |
| Iyy | 3000 slug·ft² | CLδe | 0.355 rad⁻¹ | Cmδe | −0.923 rad⁻¹ |
| V₀, ρ | 176 ft/s, 0.002377 slug/ft³ | CD (trim) | 0.05 | CDα | 0.33 rad⁻¹ |

<p class="pp-caption">Table 1: Navion data at sea-level cruise, from Nelson [1, Table B.1].</p>

<figure class="pp-fig">
  <img src="{{ "/assets/images/fig2_block.png" | relative_url }}" alt="Block diagram of the nonlinear model" style="max-width: 760px;">
  <figcaption>Figure 2: Block diagram of the nonlinear model. The feedback path is not a controller: it is the physics feeding the states back into the aerodynamics.</figcaption>
</figure>

---

## 4. Trim and Linearization

### 4.1 Trim

For steady, level flight, u̇ = ẇ = q̇ = 0 with q = 0 and θ = α. I solved these three equations for the trim angle of attack, elevator angle, and thrust with Newton's method (written by hand, so no Optimization Toolbox is needed). It converged in 4 iterations:

- α₀ = −0.055°
- δe₀ = +0.040°
- T₀ = 336.7 lb

### 4.2 Linearization

Writing the model as ẋ = f(x, δe, w<sub>g</sub>), the state-space matrices are the Jacobians at trim:

- A = ∂f/∂x
- B = ∂f/∂δe
- E = ∂f/∂w<sub>g</sub>

I computed them with central finite differences, then changed variables from w to α (Δα ≈ Δw/V₀):

<figure class="pp-fig">
  <img src="{{ "/assets/images/eq11_matrices.png" | relative_url }}" alt="Linearized state-space model" style="max-width: 760px;">
  <figcaption>Figure 3: Linearized model about trim (units: ft/s, rad, rad/s). Entries have physical meaning: −32.17 = −g (pitching nose-up tilts weight backward), −6.954 is mostly static stability (Cmα &lt; 0), and −11.73 is elevator effectiveness.</figcaption>
</figure>

| Mode | Eigenvalues | ωn (rad/s) | ζ | Period (s) | What the airplane does |
|---|---|---|---|---|---|
| Short period | −2.50 ± 2.56i | 3.57 | 0.70 | 2.5 | Fast nose bobbing at nearly constant speed |
| Phugoid | −0.017 ± 0.214i | 0.214 | 0.079 | 29.4 | Slow exchange of speed and altitude |

<p class="pp-caption">Table 2: Open-loop longitudinal modes of the linearized model. Both are stable; the phugoid is very lightly damped.</p>

### Hand-off to the team

The two mode frequencies differ by a factor of about 17, so speed barely changes during a quick pitch maneuver. Dropping u gives the reduced model used for controller design, with x = [α q θ]ᵀ:

- A₃ = [−2.021 0.9723 0; −6.954 −2.959 0; 0 1 0]
- B₃ = [−0.1599; −11.73; 0]

Its eigenvalues are −2.49 ± 2.56i and 0, because θ is the integral of q. Katelyn derived the same coefficients by hand to four significant figures, which independently checked both derivations.

---

## 5. Validating the Linear Model

### 5.1 Transient response

<figure class="pp-fig">
  <img src="{{ "/assets/images/fig3_validation.png" | relative_url }}" alt="Nonlinear vs linear response to elevator doublets" style="max-width: 800px;">
  <figcaption>Figure 4: Response to elevator doublets of amplitude a (−a for 1 s, then +a for 1 s). (a, b) Nonlinear vs. linear pitch angle. (c) Peak pitch-angle error of the linear model vs. doublet size.</figcaption>
</figure>

- For a 1° doublet, the models are indistinguishable (0.8% peak error).
- At 6°, the short-period spike still matches, but the slower phugoid drifts apart. A larger maneuver changes the speed, and the forces scale with V², which the linear model treats as a straight line.
- The error grows by about 0.8% per degree of elevator and reaches 7.8% at 10°, where α swings by almost 10°.

### 5.2 Steady-state behavior

<figure class="pp-fig">
  <img src="{{ "/assets/images/fig4_step.png" | relative_url }}" alt="Response to a held elevator step" style="max-width: 800px;">
  <figcaption>Figure 5: Response to a held −1° (trailing-edge-up) elevator step: nonlinear model, full linear model, and reduced 3-state model.</figcaption>
</figure>

For a held step, the final-value theorem gives the linear model's new equilibrium: x<sub>ss</sub> = −A⁻¹ B Δδe. For Δδe = −1°:

- Angle of attack rises 1.351° in both models, exactly. Zero pitching moment requires Δα = −(Cmδe/Cmα) Δδe at any speed.
- Speed: the linear model predicts a 21.6 ft/s drop; re-trimming the nonlinear model gives 18.4 ft/s. The 18% overestimate is because a 10% speed change is too large to linearize V².
- Flight path: with thrust fixed, the slower airplane has less drag and settles into a slow climb (flight-path angle +0.46° nonlinear, +0.70° linear).

In steady state, the elevator sets angle of attack and speed, not pitch angle. Open loop, a held step causes a slow 30-second pitch oscillation, and the reduced model predicts θ ramping at 1.77°/s forever (its pole at zero). The reduced model matches the full model only for about 5 s, which is the time scale the pitch controller works on. This is why pitch needs a feedback control law.

### 5.3 Limits

Because CL is linear in α, the model never stalls. Results with α perturbations much beyond ~10° should not be trusted, and the model is valid only near this trim point (sea level, 176 ft/s). Adding a measured CL(α) curve with stall would be the next step.

---

## 6. How the Model Was Used by the Team

<figure class="pp-fig">
  <img src="{{ "/assets/images/figT_results.png" | relative_url }}" alt="Closed-loop simulation" style="max-width: 800px;">
  <figcaption>Figure 6: Closed-loop simulation from Tim's section, flown on both Katelyn's linear model and my nonlinear model, with sensor noise.</figcaption>
</figure>

Tim designed a pitch controller with integral action and pitch-rate damping on the linear model, then flew it on my nonlinear model as a check:

- Command following: a 5° pitch command reaches 90% in 0.45 s with 9.8% overshoot.
- Disturbance rejection: a 10 ft/s upward gust causes only about a 0.4° pitch error.
- Steady state: without the integral term, the nonlinear model holds only 4.14° instead of 5° (a 17% error), because the airplane slows as it climbs. The reduced linear model alone would have missed this.

---

## 7. Reflection

- Linearize, then check the linearization. The linear model looked convincing on its own. Comparing it against the nonlinear model showed exactly where it fails: speed changes and large inputs.
- Small modeling details matter. The α̇ term in the pitching moment creates an algebraic loop if handled naively. Ordering the calculation correctly removed it without iterating.

---

## Appendix A: Files

{% assign report_pdf = "/assets/Pitch_Perfect_Final_Report.pdf.pdf" | relative_url %}

<object class="pp-pdf" data="{{ report_pdf }}#view=FitH" type="application/pdf">
  <iframe class="pp-pdf" src="{{ report_pdf }}#view=FitH" title="Pitch Perfect final report">
    <p>Your browser can't show the PDF here. <a href="{{ report_pdf }}">Open the final report (PDF)</a>.</p>
  </iframe>
</object>

<p class="pp-caption">If the report doesn't appear above (some phone browsers don't show embedded PDFs), <a href="{{ report_pdf }}">open the PDF directly</a>.</p>

## Appendix B: Tools

MATLAB (scripts verified to run in GNU Octave as well). Generative AI (Claude) was used, as permitted for this project, to help draft code; all equations, numbers, and figures were checked by running the scripts.

## References

[1] R. C. Nelson, *Flight Stability and Automatic Control*, 2nd ed. New York, NY, USA: McGraw-Hill, 1998.

[2] G. F. Kline and J. J. Morris, "The stability derivatives of the Navion aircraft estimated by various methods and derived from flight test data," Federal Aviation Administration, Washington, DC, USA, Rep. FAA-RD-71-6, Jan. 1971.

</div>
