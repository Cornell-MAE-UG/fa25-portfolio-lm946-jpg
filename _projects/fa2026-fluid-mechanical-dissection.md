---
layout: project
title: "Fluid Mechanical Dissection"
subtitle: "How a cross-flow tower fan moves air: teardown, CAD reconstruction and fluid-mechanics analysis"
image: /assets/images/exploded_cad.png
imagealt: "Exploded CAD model of the cross-flow tower fan"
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
</style>

<div class="fmd" markdown="1">

<div class="fmd-meta" markdown="1">

**Course:** MAE 3230 Introduction to Fluid Mechanics, Cornell University (Fall 2026)<br>
**Team:** Josie Chong (jc3663), Labhya Mehta (lm946), Lisa Isuka (lai23), Olivia Mei (ojm25) <br>
**My role:** Hands-on disassembly (with the team), CAD reconstruction of the fan in Autodesk Fusion, the CAD and Flow-Path Sections of the Video, and the Control Volume and Streamline Explanation<br>
**Tools:** #1 Phillips Screwdriver, Nose Pliers, Cut Resistant Gloves, Autodesk Fusion

</div>

## Project Overview

For the Fluid Mechanical Dissection, our group disassembled a portable tower fan to investigate how a cross-flow impeller moves air and how the surrounding housing influences the internal flow field. Unlike an axial fan, in which the flow is aligned with the axis of rotation, a cross-flow fan takes in air across the full span of the cylindrical rotor and passes it through a series of blades, then discharges an approximately two-dimensional jet of air normal to the axis of the rotor. We documented the fan through a hands-on teardown and a CAD model of its parts, studied how air flows through it, and explained how it works in a teardown and five-minute technical video. 

## Teardown video

<div class="ratio ratio-16x9 mb-3">
  <iframe src="https://www.youtube.com/embed/fBF0usqdl60" title="Teardown: cross-flow tower fan" allowfullscreen></iframe>
</div>

## The Fluid Mechanical Dissection video

<div class="ratio ratio-16x9 mb-3">
  <iframe src="https://www.youtube.com/embed/FUiYrONr2lo" title="Fluid-Mechanical Dissection: cross-flow tower fan" allowfullscreen></iframe>
</div>

---

## Division of Work

The final script for the video was written collaboratively by all four team members. Beyond that, each member was responsible for the tasks described below.

### Individual Contributions

**CAD Reconstruction (Autodesk Fusion):** Using measurements and photographs of the disassembled parts, I modeled the fan as a five-part assembly.

- **Cross Flow Impeller:** A drum with a 1.75 in outer diameter and 9 in length, carrying 24 curved blades (chord = 0.43 in), divided into six bays by five support rings, along with an end hub and a steel shaft.
- **Rear Housing:** A 12 in body with a rounded triangular cross section and 60 inlet slots, each 0.55 x 0.14 in
- **Front Housing:** A frame that forms the outlet opening and holds the grille
- **Inner Casing:** A half cylinder, 3 in in diameter and 9 in long, that surrounds the impeller and forms the rear wall of the flow passage
- **Outlet Grille:** A 10 x 2.25 x 0.6 in grille with six horizontal slats and three vertical ribs

I presented the CAD model in the video and walked through the components of the assembled fan, an exploded view, the impeller, the inlet slots, and the mid-length cross section.

<figure>
<video controls muted playsinline preload="metadata">
  <source src="{{ '/assets/videos/fmd-cad-intro.mp4' | relative_url }}" type="video/mp4">
</video>
</figure>

| Part | Value |
|---|---|
| Impeller | 1.75 in outer diameter, 8.88 in long, inner-to-outer radius ratio ≈ 0.73 |
| Blades | 24 curved blades, chord ≈ 0.43 in, 0.04 in thick, 6 bays separated by support rings |
| Housing | 12 in long, rounded-triangular cross-section about 4.5 × 3.9 in |
| Inner casing | Half-cylinder, 3 in diameter, 9 in long; forms the rear wall that guides flow around the rotor |
| Inlet | 60 rear slots, each 0.55 × 0.14 in, about 4.6 in² of open area |
| Outlet | Grille 10 × 2.25 × 0.6 in with 6 slats and 3 ribs, about 15.8 in² of open area |
| Motor | SUFAN SUBL3725SH brushless DC motor, rated 12 V, 0.12 A (1.44 W) |
{: .table .table-striped .table-bordered}

**Parametric Flow Model (MATLAB):** I developed a MATLAB model of the flow through the cross-section of the fan using geometrical input parameters, and used it in the video to explain the fluid mechanics of the fan. This model was presented on a projector.

<figure>
<img src="{{ '/assets/fmd-matlab-model.png' | relative_url }}" alt="MATLAB flow model of the fan cross-section">
<figcaption><em>Parametric MATLAB model of the flow through the fan's cross-section.</em></figcaption>
</figure>

**On-Camera Presentation:** I presented my section of the video on camera and explained the fluid mechanics behind the fan. I talked about the control volume and conservation of mass across the fan, the flow path through both passes of the blade row, how the housing tongue pins the eccentric vortex in place, how loss occurs, the deceleration in the widening passage, and the flow separation near the grilles.

<figure>
<img src="{{ '/assets/fmd-presenting.jpg' | relative_url }}" alt="Presenting the fluid mechanics of the fan in the video">
<figcaption><em>Presenting the flow physics section of the video.</em></figcaption>
</figure>

### Collaborative Work

**Disassembled (with Olivia):** Olivia and I removed the cross flow impeller from the housing, separated the brushless DC motor from the impeller, removed the electronics (control board and wiring), and unclipped the grille from the front housing. We then bagged and labeled all the screws and components we disassembled.

### Contributions of Other Team Members

- **Josie:** Opened the housing at the start of the teardown, removed the exterior screws, separated the front and rear housings, and edited the teardown and FMD videos
- **Olivia:** Disassembled the fan with me, carried out the calculations for the analysis and produced the graphs used in the videos
- **Lisa:** Wrote the first draft of the analysis script, which the team then developed into the final script together

---

## System Description

<div class="row g-3 mb-4">
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-cad-assembly.jpg' | relative_url }}" class="img-fluid rounded" alt="Assembled CAD model"></div>
  <div class="col-md-6"><img src="{{ '/assets/images/fmd/fmd-cad-cutaway.jpg' | relative_url }}" class="img-fluid rounded" alt="Cutaway view of the impeller inside the housing"></div>
</div>

The fan is a battery-powered device driven by a SUFAN SUBL3725SH brushless DC motor (rated 12 V, 0.12 A). Air drawn through slots in the rear housing passes through the cross-flow impeller, which sits inside the half cylinder inner casing, and exits through the grille in the front housing. The fan produces a tall and narrow sheet of air from a compact body because the impeller extends almost the full length of the housing.

<figure>
<video controls playsinline preload="metadata">
  <source src="{{ '/assets/videos/fmd-cad-explanation.mp4' | relative_url }}" type="video/mp4">
</video>
<figcaption><em>Explaining the CAD model in the Fluid-Mechanical Dissection video.</em></figcaption>
</figure>

## Flow Path and Internal Flow Structure

The impeller is rotationally symmetric, so the blades alone do not determine where the air enters or leaves. The housing decides where air enters or leaves. As the impeller spins, the air inside the drum is driven into a single concentrated eccentric vortex. This vortex is held in place by the tongue, which sits close to the rotor. The main flow crosses the rotor as a fast jet on the side of the vortex where the vortex swirl reinforces it. Air on the opposite side recirculates through the blades, which counts as a loss. This recirculation absorbs energy without contributing to the delivered flow, and is why cross flow fans are generally less efficient than axial or centrifugal fans. Downstream of the rotor, the passage widens and acts as a diffuser. In this region, Bernoulli applies because no work is being done on the fluid. The flow decelerates and the static pressure rises before the air is discharged through the grille, where it accelerates through the gaps and separates behind each slat.

---

## Fluid Mechanical Analysis

The analysis below was presented in the video. The calculations and graphs were produced by Olivia, and the script was developed by the team.

**Modeling assumptions.** Air is treated as a continuum, Newtonian and incompressible fluid (the blade-tip Mach number is far below 0.3), in statistically steady flow at constant rotational speed. The inlet and outlet are analyzed with a quasi-one-dimensional model based on average velocities.

**Conservation of mass.** For a control volume enclosing the fan, steady incompressible flow gives

> A<sub>in</sub>V<sub>in</sub> = A<sub>out</sub>V<sub>out</sub> = Q

so the ratio of the effective inlet and outlet areas, after accounting for grille blockage, sets the ratio of the average inlet and outlet velocities.

**Reynolds number.** Because the operating speed could not be measured after disassembly, the Reynolds number was evaluated parametrically across a range of rotational speeds, using the blade-tip speed U<sub>tip</sub> = πDN/60 and the impeller diameter D as the characteristic scales:

> Re<sub>D</sub> = ρU<sub>tip</sub>D/μ = ρπD²N/(60μ)

**Energy transfer.** The work done on the air follows from conservation of angular momentum through the Euler turbomachinery equation, applied to both passes through the blade row:

> w = U<sub>2</sub>V<sub>θ2</sub> − U<sub>1</sub>V<sub>θ1</sub>,  w<sub>total</sub> = w<sub>first pass</sub> + w<sub>second pass</sub>

**Power and losses.** The motor's rated input is P = VI = 12 V × 0.12 A = 1.44 W. The useful power delivered to the air is P<sub>fluid</sub> = QΔp<sub>t</sub>, and losses at the grilles and housing are modeled as Δp<sub>L</sub> = KρV²/2, which illustrates the trade-off between finger protection and flow resistance in grille design.

**Fan affinity laws.** For geometrically similar operation, Q ∝ N, Δp ∝ N² and P ∝ N³. A 20% increase in speed therefore raises flow rate by 20% and pressure rise by 44%, but requires about 73% more shaft power.

---

## Reflection

Before this project, my understanding of cross-flow fans was mainly based on textbook diagrams and theoretical explanations. Having the opportunity to take one apart, examine its components and recreate it in CAD gave me a much better understanding of how the fan is designed and operates. One of the more challenging aspects was measuring the impeller accurately. With 24 thin, curved blades, capturing every detail was difficult, so I had to focus on the dimensions most relevant to the fan's performance, such as the outer diameter, blade chord and number of bays.

I found the role of the housing in controlling airflow very interesting. I initially assumed that the impeller was responsible for most of the fan's operation, but I came to understand how important the inner casing and tongue are in determining the position of the vortex and, consequently, the direction of airflow through the fan. Developing the MATLAB model helped me understand this relationship further, as I had to describe the fan's geometry using a number of parameters like inlet and outlet areas and velocities. This made it easier to see how relatively small changes in the housing geometry could influence the overall flow pattern.

Another challenge was communicating the engineering behind the fan within a five-minute presentation. Our initial script was considerably too long, so we had to work together to decide which information was essential to explaining our analysis. Working alongside Josie, Olivia and Lisa also gave me experience in dividing technical tasks between team members while ensuring that the individual sections came together as one clear explanation. Overall, the project helped me develop my practical CAD and modelling skills while giving me a better understanding of the relationship between fan geometry and aerodynamic performance.

---

## Conclusion

This project combined hands-on reverse engineering, CAD modeling and fluid-mechanical analysis to explain how a compact cross-flow fan produces a directed sheet of air. My contributions were the disassembly of the impeller, motor, electronics and grille with Olivia, the five-part Fusion reconstruction of the fan, and the MATLAB flow model used to explain the flow path in the video. Together with my teammates' calculations, graphs, script and editing, the final video shows how the impeller, the housing and the flow they create work together, and what that design costs in efficiency.

</div>
