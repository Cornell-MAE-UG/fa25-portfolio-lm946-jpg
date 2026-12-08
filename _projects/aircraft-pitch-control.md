---
layout: project
title: "MAE 3270 Design Project"
subtitle: "Horizontally Indicating Torque Wrench"
image: /assets/images/torque_wrench.png
imagealt: "Fusion CAD model of the horizontally indicating torque wrench"
---

<style>
main.container { max-width: 1080px; }
main.container > h1:first-child { display: none; }
main.container .project-image {
  float: none; display: block; width: 100%; max-width: 100%; height: auto;
  margin: 0 0 1.75rem; background: #fff; border: 1px solid #e3e6ed;
  border-radius: 12px; box-shadow: 0 6px 18px rgba(0,0,0,0.08);
}
main.container {
  font-size: 1.02rem;
  color: #333;
  /* Hero image: full width, text starts below it */
  /* Headings */
  /* Tables: full borders, header band, zebra rows */
  /* Figures and captions */
  /* Equations */
  /* Key results cards */
  /* Contents box */
}
main.container p, main.container li {
  line-height: 1.7;
}
main.container .report-hero {
  margin: 0 0 1.75rem;
  background: #fff;
  border: 1px solid #e3e6ed;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}
main.container .report-hero img {
  display: block;
  width: 100%;
  height: auto;
}
main.container .report-header {
  border-bottom: 3px solid #3a3f58;
  padding-bottom: 1rem;
  margin-bottom: 2rem;
}
main.container .report-header h1 {
  font-size: 2.3rem;
  margin: 0 0 0.35rem;
  color: #3a3f58;
}
main.container .report-subtitle {
  font-family: 'Merriweather', serif;
  font-size: 1.25rem;
  color: #5b6070;
  margin: 0;
}
main.container h2 {
  font-size: 1.6rem;
  color: #3a3f58;
  margin: 3rem 0 1rem;
  padding-bottom: 0.4rem;
  border-bottom: 1px solid #d5d9e2;
  scroll-margin-top: 1rem;
}
main.container h3 {
  font-size: 1.2rem;
  color: #3a3f58;
  margin: 2rem 0 0.75rem;
  scroll-margin-top: 1rem;
}
main.container h4 {
  font-family: 'Montserrat', sans-serif;
  font-size: 1.02rem;
  font-weight: 700;
  color: #5b6070;
  margin: 1.5rem 0 0.5rem;
}
main.container hr {
  display: none;
}
main.container table {
  width: 100%;
  border-collapse: collapse;
  margin: 1rem 0 1.75rem;
  font-size: 0.95rem;
  background: #fff;
  border: 1px solid #bfc5d2;
}
main.container th, main.container td {
  border: 1px solid #bfc5d2;
  padding: 0.55rem 0.8rem;
  vertical-align: top;
  text-align: left;
}
main.container thead th {
  background: #3a3f58;
  color: #fff;
  font-weight: 600;
  white-space: nowrap;
}
main.container tbody tr:nth-child(even) {
  background: #f3f4f8;
}
main.container figure {
  margin: 1.5rem 0 2rem;
  text-align: center;
}
main.container figure img {
  max-width: 100%;
  height: auto;
  background: #fff;
  border: 1px solid #e3e6ed;
  border-radius: 8px;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.06);
}
main.container figure.fig-narrow img {
  max-width: 65%;
}
main.container figcaption {
  font-size: 0.9rem;
  color: #5b6070;
  margin: 0.6rem auto 0;
  max-width: 900px;
  line-height: 1.5;
  font-style: normal;
}
main.container .fig-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.25rem;
  margin: 1.5rem 0 2rem;
}
main.container .fig-row figure {
  margin: 0;
}
main.container .eq {
  font-family: 'Cambria Math', 'STIX Two Math', 'Times New Roman', serif;
  font-size: 1.1rem;
  background: #fff;
  border: 1px solid #e3e6ed;
  border-left: 4px solid #3a3f58;
  border-radius: 6px;
  padding: 0.6rem 1rem;
  margin: 0.6rem 0;
  overflow-x: auto;
}
main.container .metric-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin: 1.25rem 0 2rem;
}
main.container .metric {
  background: #fff;
  border: 1px solid #d5d9e2;
  border-top: 4px solid #3a3f58;
  border-radius: 8px;
  padding: 0.9rem 1rem;
}
main.container .metric-value {
  font-family: 'Merriweather', serif;
  font-size: 1.6rem;
  font-weight: 700;
  color: #3a3f58;
  line-height: 1.2;
}
main.container .metric-label {
  font-size: 0.95rem;
  margin-top: 0.25rem;
}
main.container .metric-req {
  font-size: 0.85rem;
  color: #2e7d32;
  margin-top: 0.15rem;
}
main.container .report-toc {
  background: #fff;
  border: 1px solid #d5d9e2;
  border-radius: 8px;
  padding: 1rem 1.5rem;
  margin: 1.5rem 0 2rem;
}
main.container .report-toc .toc-title {
  font-family: 'Merriweather', serif;
  font-weight: 700;
  color: #3a3f58;
  margin-bottom: 0.4rem;
}
main.container .report-toc ol {
  columns: 2;
  margin: 0;
  padding-left: 1.2rem;
}
main.container .report-toc a {
  color: #3a3f58;
  text-decoration: none;
}
main.container .report-toc a:hover {
  text-decoration: underline;
}
main.container code {
  color: #8a3c5a;
  font-size: 0.9em;
}
@media (max-width: 768px) {
  main.container .metric-grid {
    grid-template-columns: 1fr 1fr;
  }
  main.container .fig-row {
    grid-template-columns: 1fr;
  }
  main.container .report-toc ol {
    columns: 1;
  }
  main.container figure.fig-narrow img {
    max-width: 100%;
  }
  main.container table {
    display: block;
    overflow-x: auto;
  }
  main.container .report-header h1 {
    font-size: 1.8rem;
  }
}
</style>

<div class="report-header">
  <h1>MAE 3270 Design Project</h1>
  <p class="report-subtitle">Horizontally Indicating Torque Wrench</p>
</div>


## Overview {#overview}

### Design goal

Design a 3/8 in drive, beam-type torque wrench rated for 600 in-lbf. At the rated torque it must deflect at least 1 in, and it must meet three safety factors: X<sub>o</sub> ≥ 2 against yielding, X<sub>K</sub> ≥ 2 against crack growth from a 0.04 in edge crack, and X<sub>S</sub> ≥ 1.5 against fatigue over 10⁵ fully reversed cycles. It should also be recyclable, corrosion resistant, light, inexpensive and easy to machine.

### Result

The final design is a one-piece 17-4PH stainless steel (H900) beam. Its 0.25 in wide blade tapers in thickness from 1.10 in to 0.50 in, and a pivoting grip applies the load exactly at L = 16 in. It deflects 1.14 in by hand calculation and 1.19 in in ANSYS, and it meets every requirement using Granta's minimum material properties.

<div class="metric-grid">
  <div class="metric"><div class="metric-value">1.19 in</div><div class="metric-label">Load-point deflection (ANSYS)</div><div class="metric-req">Required ≥ 1.0 in</div></div>
  <div class="metric"><div class="metric-value">3.38</div><div class="metric-label">Yield safety factor X<sub>o</sub></div><div class="metric-req">Required ≥ 2</div></div>
  <div class="metric"><div class="metric-value">2.15</div><div class="metric-label">Crack growth safety factor X<sub>K</sub></div><div class="metric-req">Required ≥ 2</div></div>
  <div class="metric"><div class="metric-value">1.54</div><div class="metric-label">Fatigue safety factor X<sub>S</sub></div><div class="metric-req">Required ≥ 1.5</div></div>
  <div class="metric"><div class="metric-value">1.18 lb</div><div class="metric-label">Beam weight</div><div class="metric-req">Baseline 1.04 lb</div></div>
  <div class="metric"><div class="metric-value">$3.76</div><div class="metric-label">Material cost</div><div class="metric-req">Baseline $6.26</div></div>
</div>

<div class="report-toc">
  <div class="toc-title">Contents</div>
  <ol>
    <li><a href="#baseline">Original (baseline) design analysis</a></li>
    <li><a href="#comparison">Comparison of hand calculations and FEM</a></li>
    <li><a href="#improved">Improved design and justification</a></li>
    <li><a href="#cad-fem">Final CAD and FEM model</a></li>
    <li><a href="#reflection">Reflection</a></li>
    <li><a href="#appendix">Appendix: equations and files</a></li>
  </ol>
</div>

### Requirements and results

| Quantity | Requirement | Baseline (M42) | Final design (17-4PH H900) |
|---|---|---|---|
| Load-point deflection, hand calculation | ≥ 1.0 in | 0.421 in ✗ | 1.136 in ✓ |
| Load-point deflection, FEM | ≥ 1.0 in | 0.470 in ✗ | 1.187 in ✓ |
| Maximum normal stress in handle (hand) | — | 35.56 ksi | 50.3 ksi |
| Yield safety factor X<sub>o</sub> | ≥ 2 | 10.4 ✓ | 3.38 ✓ |
| Crack growth safety factor X<sub>K</sub> | ≥ 2 | 1.06 ✗ | 2.15 ✓ |
| Fatigue safety factor X<sub>S</sub> | ≥ 1.5 | 4.22 ✓ | 1.54 ✓ |
| Weight | low | 1.04 lb | 1.18 lb |
| Material cost | low | $6.26 | $3.76 |
| Fresh-water corrosion | resistant | acceptable | excellent |
| Recyclable | yes | yes | yes |

## 1. Original (Baseline) Design Analysis {#baseline}

### 1.1 Model and assumptions

The baseline is a uniform M42 tool-steel bar with L = 16 in, width h = 0.45 in in the bending plane, and thickness b = 0.50 in. The user's hand applies a sideways force P = T/L at the load point, and the drive is clamped in the socket. The hand calculation assumes:

- The handle is an Euler–Bernoulli cantilever, rigidly built in at the drive centre (x = 0).
- Bending is about the axis normal to the width h, so I = b h³/12.
- The material is linear elastic and isotropic. Shear deformation and the drive's own flexibility are ignored.
- Loading is fully reversed (±600 in-lbf), so σ<sub>a</sub> = σ<sub>max</sub>.
- The edge crack is a = 0.04 in with geometry factor Y = 1.12. M42 is brittle, so X<sub>o</sub> uses S<sub>u</sub>.

### 1.2 Hand calculations

<div class="eq">P = T/L = 600/16 = 37.5 lbf</div>
<div class="eq">I = b h³/12 = 0.5 (0.45)³/12 = 3.797 × 10⁻³ in⁴</div>
<div class="eq">σ<sub>max</sub> = M c / I = 600 (0.225) / 3.797 × 10⁻³ = 35.56 ksi at the root (x = 0)</div>
<div class="eq">δ = P L³ / (3 E I) = 37.5 (16)³ / [3 (32 × 10⁶)(3.797 × 10⁻³)] = 0.421 in</div>

| Check | Calculation | Result |
|---|---|---|
| Yield (brittle) | X<sub>o</sub> = S<sub>u</sub>/σ = 370/35.56 | 10.4 ✓ |
| Crack growth | K<sub>I</sub> = 1.12 σ √(πa) = 14.12 ksi√in; X<sub>K</sub> = 15/14.12 | 1.06 ✗ |
| Fatigue | X<sub>S</sub> = S<sub>f</sub>/σ<sub>a</sub> = 150/35.56 | 4.22 ✓ |
| Deflection | 0.421 in vs 1 in required | ✗ |
| Weight and cost | ρ L b h = 0.29 (16)(0.5)(0.45) = 1.04 lb at $6/lb | 1.04 lb, $6.26 |

These values match the project handout exactly, which validates the Python hand-calculation script. The baseline fails two requirements: it is too stiff to give a readable deflection (0.42 in), and M42 is too brittle (K<sub>IC</sub> = 15 ksi√in) to tolerate a 0.04 in crack.

### 1.3 FEM of the baseline

#### Setup

| Setting | Value |
|---|---|
| Geometry | Baseline bar with the 3/8 in square drive (0.50 in tall) on the handle |
| Mesh | Quadratic (27-node) hexahedra, refined near the drive |
| Boundary condition | Fixed support on the drive's four side faces over its upper 0.40 in, where the socket grips it |
| Load | 37.5 lbf in +y on the end face at x = 16 in |
| Material | E = 32 Msi, ν = 0.29 |

The baseline was analysed with an independent 3D FEM I wrote in Python (scikit-fem). I verified it against beam theory and ran it at two mesh densities to check convergence. The same model reproduces the final design's ANSYS deflection to within 0.3% (Section 4.3), which validates it for the baseline.

| Output | Coarse mesh | Fine mesh |
|---|---|---|
| Load-point deflection | 0.4697 in | 0.4698 in |
| Bending stress σ<sub>xx</sub> at x = 1 in (beam theory 33.3 ksi) | 32.6 ksi | 32.6 ksi |
| Bending stress σ<sub>xx</sub> at x = 8 in (beam theory 17.8 ksi) | 17.6 ksi | 17.6 ksi |
| Maximum principal stress anywhere (drive, clamp edge) | 78.0 ksi | 83.2 ksi |

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig01_baseline_crosscheck_stress.png" | relative_url }}" alt="Baseline FEM maximum principal stress" />
  <figcaption>Figure 1. Baseline FEM: maximum principal stress on the tension face. Bending stress falls linearly from the drive to the load point, as beam theory predicts, with a local hot spot where the drive joins the handle (x ≈ 0.2 in).</figcaption>
</figure>

## 2. Comparison of Hand Calculations and FEM {#comparison}

### 2.1 Stress

Away from the drive, FEM and beam theory agree to within 2% (32.6 vs 33.3 ksi at x = 1 in, and 17.6 vs 17.8 ksi at x = 8 in), which confirms the beam model for the handle. The maximum normal stress anywhere in the model is much higher, 78–83 ksi versus 35.6 ksi by hand, and it sits in the drive at the edge of the clamped region. There are three reasons:

1. The drive is in torsion, which the beam model ignores. The 3/8 in square drive carries the full 600 in-lbf as a twisting moment. For a square bar, τ<sub>max</sub> = T/(0.208 a³) = 600/(0.208 × 0.375³) = 54.7 ksi, and in pure shear the maximum principal stress equals τ. The drive is therefore more highly stressed than the handle.
2. The idealized geometry and boundary condition create a stress singularity. The fixed support ends abruptly next to a sharp re-entrant corner where the drive meets the handle. In linear elasticity the stress at such a corner is theoretically infinite, which is why the FEM peak keeps rising as the mesh is refined (78 → 83 ksi). A real socket spreads contact over the drive faces, and a real drive has a root fillet.
3. Three-dimensional (Saint-Venant) effects. The moment enters the handle through a small 0.375 in footprint, creating a local 3D stress field (the hot spot in Figure 1) that one-dimensional beam theory cannot represent.

### 2.2 Deflection

FEM gives 0.470 in versus 0.421 in by hand, 12% more. The hand calculation assumes the handle is perfectly built in at x = 0, but in reality it is supported only through the drive:

| Source of extra flexibility | Estimate |
|---|---|
| Twist of the 0.1 in unclamped drive: θ = T l/(0.141 a⁴ G) = 1.73 × 10⁻³ rad, multiplied by L = 16 in | +0.028 in |
| Local rotation and warping of the handle where the moment enters through the drive footprint | ≈ +0.02 in |
| Shear deformation of the handle (L/h = 36) | +0.0003 in |
| Total | ≈ +0.049 in, matching the FEM |

The hand calculation therefore slightly underestimates deflection, which makes it conservative for the ≥ 1 in requirement. The redesign also needs a smooth, wide transition and a root fillet at the drive.

## 3. Improved Design and Justification {#improved}

### 3.1 Design strategy

For a bar of width h, the deflection can be written in terms of the stress:

<div class="eq">δ = 2 σ L² / (3 E h)</div>

This gives three levers:

1. Choose a material with a high allowable stress relative to its modulus. The allowable is set by the governing failure mode: σ<sub>allow</sub> = min(S<sub>y</sub>/2, K<sub>IC</sub>/(2 × 1.12 √(πa)), S<sub>f</sub>/1.5).
2. Make the blade thin in the bending direction (small h), and add thickness b in the other direction to bring the stress back down to σ<sub>allow</sub>. A thin, tall blade bends easily under the user's sideways push but stays stiff vertically.
3. Taper the thickness b(x) to follow the bending moment, which falls linearly to zero at the load point. The whole blade then works near the allowable stress, giving about 15% more deflection than a uniform bar with the same peak stress while saving weight.

For a target deflection, weight scales with ρE/σ²<sub>allow</sub>, which I used as a screening index.

### 3.2 Material selection

#### The drive constraint

The 3/8 in square drive size is fixed by the socket standard. At 600 in-lbf it carries τ = 54.7 ksi (von Mises 94.7 ksi) regardless of material, which rules out materials that would yield in the drive even if they make good beams.

| Candidate | σ<sub>allow</sub> (ksi) | Governing mode | Drive safety factor (S<sub>y</sub> / 94.7 ksi) | Verdict |
|---|---|---|---|---|
| 17-4PH H900 stainless (Granta) | 51.5 | fatigue | 1.79 | Chosen: meets all handle requirements, excellent corrosion resistance, recyclable, moderate cost |
| 17-4PH H1025 stainless | ≈ 63 | fatigue | ≈ 1.6 | Tougher, but weaker in the drive |
| AISI 4340 Q&T steel | ≈ 57 | crack growth | ≈ 2.4 | Strong, but rusts without plating |
| Ti-6Al-4V | ≈ 57 | fatigue | ≈ 1.35 | Lightest, but about 3× the cost and poor machinability |
| Al 7075-T6 | ≈ 23 | fatigue | 0.77 | Drive yields; unusable as a one-piece wrench |
| M42 tool steel (baseline) | 18.9 | crack growth | 3.9 | Brittle (K<sub>IC</sub> = 15 ksi√in) |

Values for the other candidates are typical handbook values used only for screening; the 17-4PH row uses Granta data.

#### Why 17-4PH H900

- It is a precipitation-hardened martensitic stainless steel with high strength (S<sub>y</sub> 170–188 ksi) and good toughness for that strength (K<sub>IC</sub> 43–52.6 ksi√in).
- Granta rates it excellent in fresh and salt water, and it is recyclable, so it meets the environmental requirement without plating.
- Its price ($2.99–3.36/lb) is about half that of M42 ($6/lb).
- It can be machined in the soft, solution-annealed condition (Condition A) and then aged at 900 °F (482 °C) to H900 with very little distortion, which suits a precise beam.

#### Material properties used

Source: Granta EduPack Level 3, "Stainless steel, martensitic, 17-4PH, H900, wrought". All strength values are Granta's lower bounds, so the safety factors hold for any bar of this material, not just an average one.

| Property | Granta range | Value used | Basis |
|---|---|---|---|
| Young's modulus E | 28.6–30 Msi | 29.3 Msi | Room-temperature value; deflection also checked at 30 Msi |
| Poisson's ratio ν | 0.27–0.281 | 0.275 | Mid-range |
| Yield strength S<sub>y</sub> | 170–188 ksi | 170 ksi | Minimum |
| Tensile strength S<sub>u</sub> | 190–210 ksi | — | Ductile, so S<sub>y</sub> is used |
| Fracture toughness K<sub>IC</sub> | 43–52.6 ksi√in | 43 ksi√in | Minimum |
| Fatigue strength, 10⁵ cycles, R = −1 | 77–106 ksi (S-N model) | 77.3 ksi | Minimum |
| Density | 0.281–0.283 lb/in³ | 0.282 lb/in³ | Mid-range |
| Price | $2.99–3.36/lb | $3.18/lb | Mid-range |
| Fresh water durability / recyclable | Excellent / yes | — | — |

<figure class="fig-narrow">
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig10_granta_mechanical.png" | relative_url }}" alt="Granta mechanical properties of 17-4PH H900" />
  <figcaption>Figure 2. Granta EduPack Level 3, 17-4PH H900: mechanical properties.</figcaption>
</figure>

<div class="fig-row">
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig12_granta_fracture_thermal.png" | relative_url }}" alt="Granta fracture toughness" />
  <figcaption>Figure 3. Granta: fracture toughness (43–52.6 ksi√in).</figcaption>
</figure>
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig13_granta_durability.png" | relative_url }}" alt="Granta durability" />
  <figcaption>Figure 4. Granta: durability, with fresh and salt water rated excellent.</figcaption>
</figure>
</div>

<figure class="fig-narrow">
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig11_granta_fatigue_SN.png" | relative_url }}" alt="Granta fatigue strength model" />
  <figcaption>Figure 5. Granta fatigue strength model, R = −1. At 10⁵ cycles the band runs from 77 to 106 ksi; the design uses the lower bound.</figcaption>
</figure>

### 3.3 Geometry and design iteration

| Choice | Reason |
|---|---|
| L = 16 in | Same as the baseline and a comfortable wrench length. Since δ ∝ L², it is also the cheapest source of deflection. |
| Blade width h = 0.25 in (bending direction) | Thin enough for more than 1 in of deflection at σ<sub>allow</sub>, while remaining practical to machine |
| Round head, Ø 0.75 in | Gives the drive a solid base. The wide head keeps the junction stress low: 5.8 ksi, versus 35.6 ksi in the baseline. |
| Cosine width blend from 0.75 to 0.25 in over x = 0.375 → 1.50 in | Smooth, tangent transition; FEM shows K<sub>t</sub> ≈ 1.04–1.06 |
| Linear thickness taper b₀ → b₁ = 0.50 in | Follows the falling moment; stress is highest at x = 1.5 in and drops toward the tip |

#### Sizing the root thickness b₀

Hand calculation with Granta minimum values and K<sub>t</sub> = 1.06:

| b₀ (in) | δ (in) | σ<sub>max</sub> (ksi) | X<sub>o</sub> | X<sub>K</sub> | X<sub>S</sub> | Weight (lb) |
|---|---|---|---|---|---|---|
| 1.000 | 1.230 | 55.3 | 3.07 | 1.96 ✗ | 1.40 ✗ | 1.09 |
| 1.050 | 1.181 | 52.7 | 3.23 | 2.05 | 1.47 ✗ | 1.13 |
| 1.075 | 1.158 | 51.5 | 3.30 | 2.10 | 1.50 (at the limit) | 1.15 |
| 1.100 | 1.136 | 50.3 | 3.38 | 2.15 | 1.54 | 1.17 |
| 1.125 | 1.115 | 49.2 | 3.46 | 2.20 | 1.57 | 1.19 |

I chose b₀ = 1.10 in, the smallest round value that meets every requirement with margin. Fatigue is the active constraint. An earlier draft with b₀ = 1.00 in, based on typical rather than minimum properties, would have failed X<sub>K</sub> and X<sub>S</sub>; designing to Granta's minimum values changed the design.

### 3.4 Final hand calculations

The critical section is at the end of the blend, x = 1.5 in:

<div class="eq">M = P (L − x) = 37.5 (16 − 1.5) = 543.75 in-lbf</div>
<div class="eq">I = b₀ h³ / 12 = 1.10 (0.25)³ / 12 = 1.432 × 10⁻³ in⁴</div>
<div class="eq">σ<sub>nom</sub> = M (h/2) / I = 543.75 (0.125) / 1.432 × 10⁻³ = 47.5 ksi;  σ<sub>max</sub> = K<sub>t</sub> σ<sub>nom</sub> = 1.06 × 47.5 = 50.3 ksi</div>

Because b(x) and h(x) vary, the deflection comes from integrating M/(EI) along the bar (unit-load method), evaluated numerically in the script:

<div class="eq">δ = ∫₀ᴸ M(x)(L − x) / [E I(x)] dx = 1.136 in</div>

This is 1.110 in with the stiffest Granta modulus (30 Msi) and 1.166 in including drive twist.

| Check | Calculation | Result | Required |
|---|---|---|---|
| Yield | X<sub>o</sub> = 170 / 50.3 | 3.38 ✓ | ≥ 2 |
| Crack growth | K<sub>I</sub> = 1.12 (50.3) √(π × 0.04) = 19.97 ksi√in; X<sub>K</sub> = 43 / 19.97 | 2.15 ✓ | ≥ 2 |
| Fatigue | X<sub>S</sub> = 77.3 / 50.3 | 1.54 ✓ | ≥ 1.5 |
| Deflection | 1.136 in (1.110 in at the stiffest E) | ✓ | ≥ 1 in |
| Drive torsion (additional check) | τ = 54.7 ksi; von Mises 94.7 ksi; X = 170 / 94.7 | 1.79 | See note below |

The project's failure criteria apply to the handle, and the handle meets all of them. The drive check is an additional one: it gives 1.79 at minimum yield strength and 1.98 at Granta's upper value. Because the 3/8 in drive size is fixed by the socket standard, no handle design can change this number; a production wrench would raise it by induction-hardening the drive tang or using a hardened tool-steel drive insert, as commercial wrenches do.

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig09_stress_along_handle.png" | relative_url }}" alt="Stress along the handle" />
  <figcaption>Figure 6. Stress along the final handle: hand calculation versus FEM, with the 51.5 ksi fatigue-governed allowable. The peak is at the end of the blend (x = 1.5 in) and stays below the allowable everywhere.</figcaption>
</figure>

### 3.5 Environmental and economic summary

| Item | Final design |
|---|---|
| Weight | 1.18 lb for the 17-4PH beam (Fusion volume 4.190 in³; the hand calculation gives 1.17 lb before the pin boss and fillets) |
| Material cost | $3.76 (1.18 lb × $3.18/lb; range $3.53–3.97), about 40% less than the baseline's $6.26 |
| Recyclability | Recyclable; scrap stainless has high value, and current supply contains 34% recycled material |
| Corrosion | Excellent in fresh and salt water; no plating, so no hexavalent-chromium plating step |
| Machinability | Granta machining speed 40 sfm, slow but typical of high-strength stainless; mitigated by machining in Condition A, then aging to H900 |
| CO₂ (recycling route) | 1.55–1.71 lb CO₂ per lb |

## 4. Final CAD and FEM Model {#cad-fem}

### 4.1 CAD model

The CAD model (Autodesk Fusion, "MAE3270 Torque Wrench - 17-4PH H900") is a complete product assembly of seven components, modelled on a commercial beam-type wrench. Only the beam carries the bending load, and it is a separate component so it can be analysed on its own.

| Component | Description |
|---|---|
| Beam (FEA body), 17-4PH H900 | Head, cosine blend, tapered blade, pivot-pin boss and integral 3/8 in drive |
| Grip yoke | Stainless clevis that straddles the beam tip |
| Pivot pin | Ø 3/16 in shoulder pin, centred exactly at x = L = 16 in |
| Grip | Revolved TPE grip with three finger grooves (x = 17.05 → 21.45 in) |
| Pointer | Ø 0.08 in rod fixed to a post on the head (x = 0.55 in), ending in a needle at x = 14.95 in |
| Scale | Arc plate centred on the pointer post, graduated 0–600 in-lbf in both directions |
| Detent ball | Ø 5/32 in spring ball that retains the socket |

#### Pivoting grip

A pin transmits force but no moment, so the user's hand force always enters the beam at x = L wherever they hold the grip. This keeps the torque reading accurate and matches the load assumption in both the hand calculation and the FEM.

#### Key dimensions (inches)

| Feature | Dimension |
|---|---|
| L, drive centre to pivot-pin centre (load point) | 16.00 |
| Drive | 0.375 × 0.375 square, 0.50 tall; 0.02 corner chamfers, 0.03 tip chamfer, R0.03 root fillet; Ø 0.156 ball detent |
| Head | Ø 0.75, 1.10 thick |
| Width blend | x = 0.375 → 1.50, cosine profile, 0.75 → 0.25 |
| Blade width h | 0.25, constant from x = 1.50 to 16.00 |
| Blade thickness b | 1.10 at x = 1.50, linear to 0.50 at x = 16.00 |
| Pivot-pin boss | R 0.25 at x = 16.00, R0.10 tangent blends, Ø 0.1875 pin bore |
| Edge breaks | R0.015 on all perimeter edges (about 0.3% change in bending stiffness) |
| Scale calibration | 1.680 in of arc per 1000 in-lbf (1.008 in at 600 in-lbf), ticks every 50 in-lbf |

The model is fully parametric (user parameters L, h, b0, b1, D_head, x_t, a_drive, H_drive, clamp and D_pin). Measured at seven stations, its width and thickness match the design to within 0.0001 in, and Fusion reports no interference between parts and no unhealthy features.

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig02_final_design_dimensions.png" | relative_url }}" alt="Final beam key dimensions" />
  <figcaption>Figure 7. Final beam: top view (bending plane) and side view (thickness taper), with key dimensions.</figcaption>
</figure>

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig03_cad_assembly.png" | relative_url }}" alt="Fusion assembly of the torque wrench" />
  <figcaption>Figure 8. Fusion assembly, seen from the user's side. The red pointer is fixed to the head and carries no load; the beam bends beneath it and the scale moves with the beam, so the needle reads torque directly.</figcaption>
</figure>

<div class="fig-row">
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig04_cad_drive_head.png" | relative_url }}" alt="Drive head detail" />
  <figcaption>Figure 9. Drive head: chamfered 3/8 in drive, R0.03 root fillet, edge breaks and the smooth blend into the blade. The line around the drive marks its upper 0.40 in, split off as a separate face for the FEM fixed support.</figcaption>
</figure>
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig05_cad_detent.png" | relative_url }}" alt="Ball detent on the drive" />
  <figcaption>Figure 10. Ball detent that retains the socket, as on commercial 3/8 in drives.</figcaption>
</figure>
</div>

<figure class="fig-narrow">
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig06_cad_scale.png" | relative_url }}" alt="Graduated scale and needle" />
  <figcaption>Figure 11. The scale as seen from the grip, with the needle at zero. Tick spacing comes from the hand-calculated beam deflection at the needle tip (1.008 in at 600 in-lbf).</figcaption>
</figure>

#### How the scale works

The pointer is attached at the head, where the beam barely moves, so it stays straight while the beam bends sideways and carries the scale with it. The needle's position on the scale therefore measures beam deflection, which is proportional to torque. Because the beam is linear elastic, the scale is linear: 50 in-lbf per 0.084 in. The pointer rotates with the head, so drive and head flexibility cancel out of the reading; a production wrench would still be calibrated against a torque standard.

### 4.2 FEM setup (final design)

| Setting | Value |
|---|---|
| Software | ANSYS Mechanical 2026 R1, static structural |
| Geometry | Beam component only; the grip, pin, pointer and scale carry no bending and are excluded |
| Material | 17-4PH H900: E = 29.3 Msi, ν = 0.275, linear elastic and isotropic |
| Mesh | Quadratic tetrahedra, 0.05 in element size (about five elements across the 0.25 in blade); convergence checked with the Python FEM (deflection changed by less than 0.1% on refinement) |
| Fixed support | Drive side faces above the split line (upper 0.40 in: four flats and four corner chamfers), where the socket engages |
| Load | 37.5 lbf in +y on the pivot-pin bore at x = 16 in, where the grip pin applies the hand force |
| Outputs | Directional deformation (y) with probes on both sides of the pin hole; maximum principal stress |

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig07_fem_loads_bcs.png" | relative_url }}" alt="FEM loads and boundary conditions schematic" />
  <figcaption>Figure 12. FEM loads and boundary conditions (side view).</figcaption>
</figure>

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig14_ansys_supports_loads.png" | relative_url }}" alt="ANSYS fixed support and force" />
  <figcaption>Figure 13. ANSYS setup: (A) fixed support on the drive faces above the split line; (B) the 37.5 lbf force on the pin-hole bore at the tip.</figcaption>
</figure>

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig15_ansys_mesh_full.png" | relative_url }}" alt="ANSYS mesh of the beam" />
  <figcaption>Figure 14. ANSYS mesh: quadratic tetrahedra, 0.05 in element size.</figcaption>
</figure>

<div class="fig-row">
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig16_ansys_mesh_head.png" | relative_url }}" alt="ANSYS mesh at the head" />
  <figcaption>Figure 15. Mesh at the head, drive and width blend.</figcaption>
</figure>
<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig17_ansys_mesh_tip_probes.png" | relative_url }}" alt="ANSYS mesh at the tip with probe values" />
  <figcaption>Figure 16. Mesh at the pin-boss tip, with the deflection probes on the pin-hole rim listed below the view (1.1774 in at x = 15.91 in; 1.1964 in at x = 16.05 in).</figcaption>
</figure>
</div>

### 4.3 FEM results and conclusions

| Output | Hand calculation | ANSYS | Python FEM |
|---|---|---|---|
| Load-point deflection (pin, x = 16 in) | 1.136 in | 1.187 in (average of the two pin-hole probes) | 1.191 in |
| Maximum deflection (tip end, x = 16.25 in) | — | 1.222 in | — |
| Maximum principal stress in handle (end of blend) | 50.3 ksi | 45.8–55.2 ksi (contour band) | ≈ 50 ksi at the surface |
| Maximum principal stress anywhere | 54.7 ksi (nominal drive torsion) | 83.4 ksi at the drive's clamp edge | 74.5 ksi, same location, grows with mesh |
| X<sub>o</sub> / X<sub>K</sub> / X<sub>S</sub> | 3.38 / 2.15 / 1.54 | Consistent: the stress band contains the hand value | 3.5 / 2.2 / 1.59 |

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig18_ansys_deformation_Y.png" | relative_url }}" alt="ANSYS directional deformation" />
  <figcaption>Figure 17. ANSYS directional deformation (y): zero at the drive, rising to 1.222 in at the tip end. The pin (load point) deflects 1.187 in.</figcaption>
</figure>

<figure class="fig-narrow">
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig19_ansys_probe_tip.png" | relative_url }}" alt="ANSYS deflection probe at the pin hole" />
  <figcaption>Figure 18. Deflection probe on the pin-hole rim (1.1964 in on the outer side).</figcaption>
</figure>

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig20_ansys_max_principal_stress.png" | relative_url }}" alt="ANSYS maximum principal stress" />
  <figcaption>Figure 19. ANSYS maximum principal stress on the tension side of the blade. Stress peaks in the 45.8–55.2 ksi band where the blend ends, then falls steadily along the tapered blade. The 83.4 ksi maximum sits at the edge of the idealized fixed support on the drive.</figcaption>
</figure>

<figure>
  <img onerror="this.parentNode.style.display='none'" src="{{ "/assets/images/torque_wrench/fig08_final_crosscheck_stress.png" | relative_url }}" alt="Python FEM maximum principal stress for the final design" />
  <figcaption>Figure 20. Python FEM of the final design: maximum principal stress on the tension face, matching the ANSYS distribution. The head region stays below 10 ksi.</figcaption>
</figure>

#### Conclusions

1. Deflection: ANSYS gives 1.187 in at the load point, 4.5% more than the hand calculation (1.136 in) and within 0.3% of the Python FEM (1.191 in). As in the baseline, FEM is slightly more flexible because it includes drive twist and local flexibility at the head. The 1 in requirement is met with a 14–19% margin.
2. Handle stress: ANSYS and the Python FEM both place the peak handle stress at the end of the blend, in a 45.8–55.2 ksi band that contains the hand value of 50.3 ksi, confirming the K<sub>t</sub> = 1.06 used in the hand calculation. The blade stress follows beam theory along its length (Figure 6), and all three safety factors are met.
3. The wide head moved the critical location. In the baseline, the highest handle stress (≈ 76 ksi at the singular corner) sat at the drive junction. In the final design the head is three times wider there and carries only 5.8 ksi nominal, so the critical location is now the smooth blend, where it can be calculated and controlled.
4. The drive peak is a singularity. ANSYS reports 83.4 ksi at the edge of the clamped region, and in the Python FEM that peak grows with mesh refinement. It is an artefact of the idealized fixed support (Section 2.1); the meaningful drive stress is the nominal torsion value of 54.7 ksi (safety factor 1.79, Section 3.4).

## 5. Reflection {#reflection}

### What other environmental, economic, safety or aesthetic factors would you consider for a product to manufacture and sell?

On safety and function, I would design for misuse and certification: overload past 600 in-lbf (a proof-torque margin on the drive, which my analysis showed is the weakest point), drops, and impact on the pointer. The wrench would also need to meet the accuracy and marking requirements of the torque-tool standards (ASME B107 and ISO 6789), including calibration drift over its life. Ergonomics matter too: grip size, the force a small hand can apply at L, and a scale that is easy to read at arm's length.

On cost, the real figure is part cost rather than raw material: forging versus machining from bar, heat treatment, finishing, scrap rate, tooling amortized over volume, and packaging. 17-4PH's slow machining speed (40 sfm) would push me toward near-net-shape forging at volume.

Environmentally, I would weigh embodied energy and CO₂, design for disassembly so the stainless beam can be recycled separately from the rubber grip, and avoid hexavalent-chromium plating, which 17-4PH does not need. Aesthetically, a satin stainless finish and a high-contrast laser-marked scale signal quality without extra coatings.

### What additional information, knowledge and skills would you need to fully design, cost and manufacture the wrench?

- Design-for-manufacture knowledge: forging and machining tolerances, heat-treat distortion, and how surface finish and residual stress affect fatigue life.
- Better material data: measured fatigue and fracture data for the specific heat-treated condition (Granta's fatigue band spans 77–106 ksi), plus notch sensitivity at the blend.
- Better models: contact mechanics between socket and drive, and the effect of the detent-ball pocket on the drive's strength.
- Testing: the indicator's accuracy and repeatability.
- Costing inputs: supplier quotes, process-cost models and volume forecasts.
- Standards: the applicable torque-tool standards and the test methods used to certify a calibrated tool.

### Beyond Google and AI, if your job depended on it, how would you acquire that knowledge, and where would you find the information?

- Primary sources: the ASME and ISO torque-tool standards, ASM Handbooks (forging, heat treating, fatigue), MMPDS-style design allowables, and producer datasheets for 17-4PH.
- People who make parts: machinists, heat treaters, a forging supplier's applications engineer, and the quality engineers who calibrate torque tools. During my manufacturing internship at Collins Aerospace, designing a production fixture taught me that the shop floor catches problems no model shows.
- Building and testing: a small batch of prototypes, a strain-gauged calibration rig, and fatigue tests to 10⁵ cycles. Building an engine test stand at Skygear taught me that measured data beats assumed data.
- Ongoing learning: courses, professional societies (ASME, ASM) and mentors in industry.

### Why is lifelong learning essential for engineers, and how will you approach it?

This project showed that a correct textbook calculation is only the starting point. Using Granta's minimum properties instead of typical ones changed my design, and the FEM revealed stress concentrations that beam theory cannot see. Materials, manufacturing methods, software and standards keep changing, and an engineer's judgement depends on current practice, not just what was taught.

Safety-critical work makes this an obligation. As CU AIR's Safety Lead, I have seen that the hazards you don't know about are the ones that hurt people. I plan to keep learning deliberately:

- pursue graduate study in aerospace engineering;
- keep doing hands-on research, as in my ASTRA Lab work;
- pick up at least one new tool or method per project (in this project, Python FEM and Fusion API scripting);
- read standards and failure investigations in my field;
- seek mentors who will tell me what I am missing.

Through WoAA and ASME, I also want to teach what I learn, since explaining something is the fastest way to find the gaps in my own understanding.

## Appendix: Equations and Files {#appendix}

### Equations

| Quantity | Expression |
|---|---|
| Moment and section | M(x) = P (L − x); I(x) = b(x) h(x)³ / 12 |
| Bending stress | σ(x) = 6 M(x) / [b(x) h(x)²] |
| Deflection (unit-load method) | δ = ∫₀ᴸ M(x)(L − x) / [E I(x)] dx; for a uniform bar, δ = P L³ / (3 E I) |
| Safety factors | X<sub>o</sub> = S<sub>y</sub> / σ<sub>max</sub>; X<sub>K</sub> = K<sub>IC</sub> / [1.12 σ<sub>max</sub> √(πa)]; X<sub>S</sub> = S<sub>f</sub>(10⁵, R = −1) / σ<sub>a</sub> |
| Drive torsion (square bar) | τ = T / (0.208 a³); twist θ = T l / (0.141 a⁴ G) |
| Uniform-bar design relations | δ = 2σL² / (3Eh); weight ∝ ρE / σ²<sub>allow</sub> |

### Files

- <a href="{{ "/assets/files/torque_wrench_design.py" | relative_url }}">torque_wrench_design.py</a>: hand calculations for the baseline and final design, with the Granta values and all safety factors.
- Autodesk Fusion model: "MAE3270 Torque Wrench - 17-4PH H900".
