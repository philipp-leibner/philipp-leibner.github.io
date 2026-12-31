---
title: Projects
description: Research projects by Philipp Leibner at RWTH Aachen University, including smartphone-based track monitoring in Smart.TRAM and the GERALD dataset of German railway signals.
---
<p class="standfirst">Three topics I have worked on at the Institute for Rail Vehicles, with the papers behind them.</p>

<article id="smart-tram" markdown="1">

## <span class="kicker">Smart.TRAM</span> What a tram ride reveals about the track

Tram and light rail operators usually check their track by hand or with measuring vehicles that run only every few years. In Smart.TRAM, a joint project with Siemens Mobility, we placed smartphones in trams and light rail vehicles in Frankfurt to record vibration and position during normal operation. A digital twin based on open map data links the measurements to the track, so that changes become visible over time.

<figure>
  <div class="chart">
    <div class="y"><span>July 2025</span><span>January 2024</span></div>
    {% include heatmap.html %}
    <div class="x"><span>5 km</span><span>6</span><span>7</span><span>8</span><span>9</span><span>10 km</span></div>
  </div>
  <figcaption>Longitudinal track quality along five kilometres. Larger squares mean larger height errors, and blue marks values of 6 mm and more. Redrawn from figure 8 in <a href="https://doi.org/10.36001/phmconf.2025.v17i1.4336">Goersch et al. (2025)</a>, <a href="https://creativecommons.org/licenses/by/3.0/us/">CC BY 3.0 US</a>.</figcaption>
</figure>

The project was funded through the German transport ministry's mFUND programme and planned to run from October 2023 to September 2026.

<div class="related" markdown="1">
Read more

- [Project website](https://ifs-rwth-aachen.github.io/smarttram/) (in German)
- [Review of smartphone accelerometers](https://doi.org/10.1109/mim.2025.11198885), 2025
- [Digital twin for tram and light rail infrastructure](https://doi.org/10.36001/phmconf.2025.v17i1.4336), 2025
- [Large-scale monitoring with smartphone data](https://doi.org/10.4203/ccc.15.8.13), 2026
</div>
</article>

<article id="track-irregularities" markdown="1">

## <span class="kicker">Track irregularities</span> From noise to realistic track irregularities

Simulations of rail vehicles need realistic track irregularities as input. Measured data is often unavailable, and irregularities generated from standardised power spectral densities miss many features of real track. We adapted a diffusion model to time series so that it generates irregularities that resemble measured ones more closely.

<figure class="narrow">
  <img src="/assets/img/noise-to-track.svg" width="720" height="480" loading="lazy" alt="Drawing: scattered squares gather into two wavy lines from left to right">
  <figcaption>Drawing of the idea: a diffusion model turns random noise into a track irregularity step by step.</figcaption>
</figure>

We also work in the other direction and use machine learning to estimate track irregularities and wheel/rail forces from accelerations measured at the axle box.

<div class="related" markdown="1">
Read more

- [Diffusion model for track irregularities](https://doi.org/10.1080/00423114.2025.2509774), 2025
- [Vehicle dynamics and irregularity monitoring using AI](https://doi.org/10.1007/978-3-032-42822-6_6), 2026
</div>
</article>

<article id="gerald" markdown="1">

## <span class="kicker">GERALD</span> 5,000 images for recognising German signals

Automated trains on existing lines have to recognise the signals that drivers see today. GERALD is a dataset of 5,000 images from cab view recordings with 33,554 annotated objects, mainly German light signals. It is openly available for research.

<figure>
  <img src="/assets/img/gerald-example.jpg" width="1280" height="720" loading="lazy" alt="View from a driver's cab onto a station throat, with light signals and signs marked by red boxes">
  <figcaption>Annotated example from the <a href="https://github.com/ifs-rwth-aachen/GERALD">GERALD dataset</a>.</figcaption>
</figure>

<div class="related" markdown="1">
Read more

- [Dataset download](https://doi.org/10.18154/RWTH-2024-02040)
- [GERALD dataset paper](https://doi.org/10.1177/09544097231166472), 2023
- [Obstacle detection on rail tracks](https://doi.org/10.1016/j.trpro.2023.11.498), 2023
</div>
</article>
