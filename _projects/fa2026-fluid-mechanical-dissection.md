---
layout: project
title: "Fluid-Mechanical Dissection"
subtitle: "How a cross-flow tower fan moves air: teardown, CAD reconstruction and fluid-mechanics analysis"
image: /assets/images/fmd/fmd-cad-exploded.jpg
imagealt: "Exploded CAD model of the cross-flow tower fan"
---

**Course:** MAE 3230 Introduction to Fluid Mechanics, Cornell University (Fall 2026)<br>
**Team:** Josie Chong( jc3663), Labhya Mehta (lm946), Olivia Mei (ojm25), Lisa Isuka (lai23) <br>
**My role:** hands-on disassembly (with the team), CAD reconstruction of the fan in Autodesk Fusion, the CAD and flow-path sections of the video, and the control-volume and streamline explanation<br>
**Tools:** Autodesk Fusion, hand measurements of the disassembled parts, whiteboard<br>
**Deliverables:** a 5-minute fluid-mechanical dissection video (below) and a teardown video

---

## The Fluid-Mechanical Dissection video

<div class="ratio ratio-16x9 mb-3">
  <iframe src="https://www.youtube.com/embed/FMD_VIDEO_ID" title="Fluid-Mechanical Dissection: cross-flow tower fan" allowfullscreen></iframe>
</div>

### Teardown video

<div class="ratio ratio-16x9 mb-3">
  <iframe src="https://www.youtube.com/embed/TEARDOWN_VIDEO_ID" title="Teardown: cross-flow tower fan" allowfullscreen></iframe>
</div>

The assignment was to take apart a real fluid-mechanical device and explain, to an audience of fluid mechanicians, how it works using the governing equations, the modeling assumptions and quantitative arguments for why it is designed the way it is. Everything had to fit in 5 minutes, and every claim had to be defensible under questioning.

---

## What I did, and what the team did

The project did not assign fixed roles, so this is a plain account of who did what.

**What I did myself:**

- **Built the CAD model.** I modeled all five main parts in Autodesk Fusion from our measurements and photos: the cross-flow impeller, the rounded-triangular housing, the front housing, the half-cylinder inner casing and the louvered outlet grille. I then assembled them. The impeller has its real 24-blade pattern, its 6 bays separated by support rings, and the hub and shaft. The housing has the 60 inlet slots, and the grille has its 6 slats and 3 ribs.
- **Made the CAD walkthrough** that opens the analysis: assembly, exploded view, impeller and blade section, inlet slots, cutaway, and a 2-D cross-section. I also narrated it.
- **Drew and presented the flow explanation on the whiteboard.** This covered the control volume around the fan, the time-averaged streamlines through the rotor, the eccentric vortex next to the tongue, the diffuser-like outlet and the separated wakes behind the grille bars.
- **Pulled numbers from the CAD for the analysis.** I took the impeller diameter, length, blade chord and the inlet and outlet open areas from the model and used them in the calculations.

**What I did with teammates:**

- **Disassembled the fan** together with Josie, Olivia and Lisa: opening the housing, separating the front housing and grille, and removing the impeller and inner casing. In the teardown video, Olivia and I take out the impeller. [CONFIRM: add any specific steps you did yourself, e.g. removing the motor or the control board, or bagging and labeling parts]
- Reviewed and corrected the group script. For example, we fixed the device type (a tower fan, not an air conditioner), corrected which opening is the inlet and which is the outlet, and tightened vague explanations into ones tied to equations.

**What my teammates did** (not my work):

- [CONFIRM: who wrote the first draft of the analysis script, e.g. Josie / Olivia / Lisa]
- [CONFIRM: who presented the Reynolds-number, Euler-equation, power and affinity-law sections]
- [CONFIRM: who edited the final FMD video and who edited the teardown video]
- [CONFIRM: who made the slides]

---

## The device

<div class="row g-3 mb-3">
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-cad-assembly.jpg' | relative_url }}" class="img-fluid rounded" alt="Assembled CAD model"></div>
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-cad-cutaway.jpg' | relative_url }}" class="img-fluid rounded" alt="Cutaway showing the impeller inside the housing"></div>
</div>

The device is a battery-powered portable tower fan built around a **cross-flow (tangential) impeller**. An axial fan pushes air along its shaft. A cross-flow fan draws air in across the full length of the rotor and pushes it out the other side as a wide, flat jet. That's why tower fans and air-conditioner indoor units use them.

**Key geometry (measured, then taken from my CAD model):**

| Part | Value |
|---|---|
| Impeller | Outer Ø 44.5 mm (1.75 in), 226 mm long, inner/outer radius ratio ≈ 0.73 |
| Blades | 24 curved blades, chord ≈ 10.8 mm, 1 mm thick, 6 bays separated by support rings |
| Housing | 12 in long, rounded-triangular cross-section about 4.5 × 3.9 in |
| Inner casing | Half-cylinder, Ø 3 in, 9 in long. It forms the rear wall that guides flow around the rotor |
| Inlet | 60 rear slots, each 14 × 3.6 mm, for about **2,980 mm²** of open area |
| Outlet | Grille 10 × 2.25 × 0.6 in, 6 slats and 3 ribs, for about **10,200 mm²** of open area |
| Motor | SUFAN SUBL3725SH brushless DC motor, rated 12 V, 0.12 A (1.44 W) |

<video class="w-100 rounded mb-2" controls muted playsinline preload="metadata">
  <source src="{{ '/assets/videos/fmd-cad-intro.mp4' | relative_url }}" type="video/mp4">
</video>
*My CAD walkthrough: assembly, exploded view, impeller and blade section, inlet slots, cutaway and mid-length cross-section.*

---

## How it works: the fluid mechanics

### 1. Flow path and the eccentric vortex

<div class="row g-3 mb-3">
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-whiteboard.jpg' | relative_url }}" class="img-fluid rounded" alt="Whiteboard control volume and streamline diagram"></div>
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-cad-section.jpg' | relative_url }}" class="img-fluid rounded" alt="CAD cross-section at mid-length"></div>
</div>

The air takes this path:

1. It enters through the rear slots and crosses the blade row **inward**.
2. It crosses the impeller interior.
3. It crosses the blade row a **second time** on the way out.

A cross-flow rotor is a symmetric drum, so nothing in the blades themselves decides where air enters or leaves. The housing decides that:

- The spinning blades drag the air inside the drum into one concentrated **eccentric vortex**.
- The tongue, which sits only a small gap from the rotor, pins that vortex in place.
- The main flow passes as a fast jet on the side where the vortex swirl adds to it.
- Air on the other side recirculates through the blades. That recirculation is a loss, and it is one reason cross-flow fans are less efficient than other fan types.

Past the tongue's stagnation point, the outlet widens like a diffuser. No blades do work there, so Bernoulli applies along a streamline: the air slows down and static pressure rises. Finally, the air speeds up through the grille gaps and separates behind each bar.

### 2. Models and conservation of mass

Our model treats air as a continuum, Newtonian and incompressible. The incompressible assumption holds because the tip Mach number is at most 0.02, so density changes are under 0.1%. We also treat the flow as statistically steady and nearly two-dimensional along the span.

For a control volume around the whole fan:

> ∫<sub>CS</sub> ρ(**V**·**n**) dA = 0  →  A<sub>in</sub>V<sub>in</sub> = A<sub>out</sub>V<sub>out</sub> = Q

From the CAD open areas, A<sub>out</sub>/A<sub>in</sub> ≈ 10,200 / 2,980 ≈ 3.4. So the average air speed through the inlet slots is about **3.4 times** the average speed through the grille. **The inlet slots, not the grille, are the main flow restriction.**

The flow is two-dimensional, so Q = φ·U<sub>tip</sub>·D·L. Flow rate therefore scales with impeller length at a fixed tip speed. That is why the rotor is long and slim: it moves more air without spinning faster, which would add noise and losses.

### 3. Reynolds number: two length scales

We couldn't measure the operating speed after disassembly, so we ran the analysis over 500–3,000 RPM. That range is consistent with commercial cross-flow fans of the same diameter.

- **Blade tip speed:** U<sub>tip</sub> = πDN/60 ≈ 0.00233·N m/s, which gives 1.2–7.0 m/s.
- **Impeller scale:** Re<sub>D</sub> = ρU<sub>tip</sub>D/μ ≈ 6.9·N, which gives **3.4×10³ to 2.1×10⁴**. Inertia dominates at this scale, so pressure scales as ρU<sub>tip</sub>².
- **Blade scale:** Re<sub>c</sub> = Re<sub>D</sub>(c/D) ≈ 0.24·Re<sub>D</sub>, which gives **840 to 5,000**. At these values the blade boundary layers are laminar and separate easily. That explains part of the low efficiency, and it means performance would drop further if the fan were made smaller or run slower.

### 4. Energy transfer, power and losses

- **Euler turbomachinery equation, applied to both blade passes:** w<sub>total</sub> = (U<sub>i</sub>V<sub>θ,I,exit</sub> − U<sub>o</sub>V<sub>θ,I,entry</sub>) + (U<sub>o</sub>V<sub>θ,II,exit</sub> − U<sub>i</sub>V<sub>θ,II,entry</sub>). The ideal total-pressure rise is Δp<sub>t</sub> = ρ·w<sub>total</sub>.
- **Motor input:** P<sub>elec</sub> = VI = 12 × 0.12 = 1.44 W (rated). The useful air power is P<sub>fluid</sub> = QΔp<sub>t</sub>, so QΔp<sub>t</sub> < 1.44 W.
- **Grille and housing losses:** Δp<sub>L</sub> = KρV²/2. If the flow is modeled as contracting into the gaps between bars and then expanding suddenly (a Borda–Carnot loss), K ≈ (1/σ − 1)², where σ is the grille's open-area fraction. A grille that is 40% open has roughly 36 times the loss coefficient of one that is 80% open. This is the safety-versus-performance trade-off in the grille design.
- **Fan affinity laws** (constant geometry, Re-independent coefficients): Q ∝ N, Δp ∝ N², P ∝ N³. A 20% speed increase gives 20% more flow and 44% more pressure, but costs about 73% more shaft power.

---

## What I learned

- **Turning real hardware into a usable engineering model.** Measuring a part by hand, modeling it in CAD, and then using the CAD geometry as the source of numbers for the analysis (open areas, blade chord, radius ratio) instead of rough estimates.
- **Choosing the right Reynolds number.** The "obvious" impeller-scale Reynolds number (~10⁴) and the blade-scale one (~10³) lead to different conclusions about viscous effects. Picking the length scale that matches the physics you're asking about matters.
- **How cross-flow fans actually work.** The rotor alone doesn't decide where air goes; the housing and the vortex it traps do. This changed how I think about where performance comes from: tongue clearance and rear-wall shape matter as much as the blades.
- **Defensible technical communication.** Every statement in the video had to tie to an equation or a measurement. Cutting a long draft to 5 minutes forced us to decide which explanations actually carry the engineering argument.
- **Working on a team with clear ownership.** I owned the CAD and the flow-path explanation and coordinated with teammates who owned the other analysis sections so that the video read as one argument.
