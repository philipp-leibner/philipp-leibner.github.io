---
title: Research
description: Philipp Leibner's research on smartphone-based track monitoring, generated track irregularities and railway signal detection at RWTH Aachen University.
---
My research sits between rail vehicle dynamics, measurement and machine learning. These are the three topics I have worked on most.

## Track monitoring from vehicles in service
{: #track-monitoring}

Tram and light rail operators usually check their track by hand or with measuring vehicles that run only every few years. In [Smart.TRAM](https://ifs-rwth-aachen.github.io/smarttram/), a joint project with Siemens Mobility, we placed smartphones in trams and light rail vehicles in Frankfurt to record vibration and position during normal operation. A digital twin based on open map data links the measurements to the track, so that changes become visible over time.

The project was funded through the German transport ministry's mFUND programme and planned to run from October 2023 to September 2026.

<figure class="plate">
  <img src="/assets/img/track-quality-frankfurt.png" width="1724" height="548" loading="lazy" alt="Heat map with distance from 5,000 to 10,000 metres on the horizontal axis and dates from January 2024 to July 2025 on the vertical axis. A section near 6,900 metres gets clearly worse.">
  <figcaption>Longitudinal track quality over about a year and a half. The arrows mark a section at 6,900 m where the quality changes. Figure from <a href="https://doi.org/10.36001/phmconf.2025.v17i1.4336">Goersch et al. (2025)</a>, <a href="https://creativecommons.org/licenses/by/3.0/us/">CC BY 3.0 US</a>.</figcaption>
</figure>

Related papers: [review of smartphone accelerometers](https://doi.org/10.1109/mim.2025.11198885), [digital twin for tram and light rail infrastructure](https://doi.org/10.36001/phmconf.2025.v17i1.4336), [large-scale monitoring with smartphone data](https://doi.org/10.4203/ccc.15.8.13)

## Track irregularities and vehicle dynamics
{: #track-irregularities}

Simulations of rail vehicles need realistic track irregularities as input. Measured data is often unavailable, and irregularities generated from standardised power spectral densities miss many features of real track. We adapted a diffusion model to time series so that it generates irregularities that look and behave more like measured ones.

Related papers: [diffusion model for track irregularities](https://doi.org/10.1080/00423114.2025.2509774), [vehicle dynamics and irregularity monitoring using AI](https://doi.org/10.1007/978-3-032-42822-6_6)

## Signal and obstacle detection
{: #signal-detection}

Automated trains on existing lines have to recognise the signals that drivers see today. GERALD is a dataset of 5,000 images from cab view recordings with 33,554 annotated objects, mainly German light signals. It is openly available for research.

<figure>
  <img src="/assets/img/gerald-example.jpg" width="1280" height="720" loading="lazy" alt="View from a driver's cab onto a station throat, with light signals and signs marked by red boxes">
  <figcaption>Annotated example from the <a href="https://github.com/ifs-rwth-aachen/GERALD">GERALD dataset</a>.</figcaption>
</figure>

Related papers: [GERALD dataset](https://doi.org/10.1177/09544097231166472), [obstacle detection on rail tracks](https://doi.org/10.1016/j.trpro.2023.11.498)
