# Challenge 01 — Optimizing Urban Heat Mitigation and Cooling Strategies via AI/ML

## Description
Develop a geospatial AI/ML-based system, backed with physics-informed decision making to identify urban heat stress hotspots, quantify key drivers of urban heating, and generate optimized, scenario-based cooling interventions for mitigating urban heat impacts.

---

## Objectives
Participants are expected to develop a framework to:

1. **Identify Urban Heat Hotspots**
   - Generate heat stress maps using satellite and meteorological data

2. **Analyze Drivers of Urban Heating**
   - Quantify the influence of factors such as land use/land cover, urban morphology, vegetation, and atmospheric conditions

3. **Model Heat Dynamics using AI/ML**
   - Establish relationships between land surface temperature (LST) and contributing factors using physics-informed ML approaches

4. **Generate and Optimize Cooling Scenarios**
   - Simulate interventions (e.g., urban greening, cool roofs, albedo changes, water bodies) and evaluate their effectiveness in reducing heat stress

---

## Input Datasets

### Remote Sensing Data
| Dataset | Description |
|---------|-------------|
| Landsat 8 | Land Surface Temperature (LST) |
| ECOSTRESS | Land Surface Temperature |
| Sentinel-2 / Landsat | Land Use / Land Cover (LULC) |

### Meteorological Data
| Dataset | Description |
|---------|-------------|
| ERA5 | Atmospheric variables (air temperature, humidity, wind speed) |
| Central Pollution Control Board (CPCB) | Ground-level atmospheric data |

### Urban Form & Infrastructure
| Dataset | Description |
|---------|-------------|
| OpenStreetMap | Urban morphology |
| Global Human Settlement Layer | Urban structure |
| UT-GLOBUS | Urban morphology (if available) |

### Optional Modeling Tools
- **SOLWEIG** — Solar and Long-Wave Environmental Irradiance Geometry
- **InVEST** — Integrated Valuation of Ecosystem Services and Tradeoffs

---

## Expected Outcomes
- Heat Stress Maps identifying urban hotspots
- Quantitative assessment of key drivers contributing to urban heat
- Validated AI/ML model capturing urban heat dynamics
- Scenario-based evaluation of cooling interventions
- Optimal intervention strategy including:
  - Type of intervention (e.g., green roofs, tree cover)
  - Spatial placement
  - Estimated temperature reduction (°C)

---

## Project Status
- [x] Research & Ideation
- [x] Dataset Collection
- [x] Data Preprocessing
- [x] Model Development
- [x] Scenario Simulation
- [x] Validation & Evaluation
- [ ] Final Submission

---

## Folder Structure
```
Challenge 01/
├── src/          # Source code (models, preprocessing, simulation)
├── data/         # Raw and processed datasets
├── docs/         # Documentation, reports, references
├── notebooks/    # Jupyter notebooks for EDA, modeling, visualization
└── README.md
```
