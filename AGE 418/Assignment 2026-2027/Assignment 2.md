<div align="center">

<img src="../../SUA.png" alt="Sokoine University of Agriculture Logo" width="110"/>

# SOKOINE UNIVERSITY OF AGRICULTURE
## School of Engineering and Technology (SoET)
### Department of Agricultural Engineering
**Academic Year 2026/2027**

# AGE 418: SENSORS AND CONTROLS FOR PRECISION AGRICULTURE
## PRACTICAL ASSIGNMENT 2

**PDF Version:** [Download Assignment 2 PDF](Assignment%202.pdf)

</div>

**Assignment title:** Farm-Level Assessment of Seasonal Cropping Systems and Vegetation Performance in Morogoro Region, Tanzania

**Target programmes:** BSc Agricultural Engineering and BSc Irrigation and Water Resources Engineering, Year 4

**Study area:** One district and at least three wards in Morogoro Region, Tanzania

**Submission:** Individual GitHub repository and technical report; deadline and submission channel as communicated by the instructor.

## Research context and objective

Extend the regional analysis in Assignment 1 to an advanced, reproducible **farm-level** investigation. Use Google Earth hybrid imagery to select and manually delineate farms, then combine satellite time series and supporting evidence to investigate cropping systems and vegetation performance during Masika and Vuli over five years. Explain what can and cannot be inferred at the scale of individual farms.

## 1. Assignment question and study design

1. In Google Earth, locate **Morogoro Region**, select **one district**, and select **at least three wards within that district**. Verify administrative names and ward membership using a cited, dated administrative boundary source, such as an appropriate National Bureau of Statistics dataset. Google Earth labels alone are not proof of ward boundaries.
2. Use Google Earth **hybrid imagery** (satellite imagery with place labels and boundaries where available) to visually identify **at least two distinct farms in each selected ward**: at least six farms in total. Each selected farm must have an estimated area **greater than or equal to 5 acres** (approximately 2.023 hectares or 20,234 square metres). Do not combine disconnected fields merely to meet the threshold.
3. Manually trace a closed polygon around each apparent farm boundary in Google Earth. Use stable, visible field edges, avoid overlaps and non-farm features, and document uncertainty where boundaries are unclear. These are interpreted field boundaries, not verified legal ownership boundaries.
4. Export the polygons as KML/KMZ and retain a reproducible GIS-compatible copy. Give each farm a unique ID and record its district, ward, coordinates, area in acres and hectares, imagery date if available, and selection rationale. Calculate area with an appropriate projected or geodesic method; state the method and conversion (1 acre = 4,046.856 m²). Verify the minimum area for every polygon.
5. Produce a location map showing Morogoro Region, the selected district and wards, and labelled farm polygons. Provide a farm inventory and imagery evidence of each delineation, with source, imagery date where available, scale, legend and coordinate reference system. Respect data-provider attribution and usage terms.

## 2. Five-year seasonal investigation

1. Analyse the **five most recent completed calendar years** at the time of analysis; for example, use **2021-2025** if analysing during 2026. State the exact inclusive dates and acquisition date. If a season crosses a calendar-year boundary, assign it to the year in which it starts, include the adjacent months needed to complete it, and document the full seasonal dates. Report unavailable or incomplete observations rather than treating them as zero.
2. Investigate **Masika and Vuli for every farm in every study year**. Establish and justify locally appropriate seasonal windows using rainfall information and cited local agricultural calendars or other credible evidence. Do not assume both seasons or two cropping cycles are present everywhere: if a season is weak, absent, or crops are not detectable, report the evidence and uncertainty.
3. Use historical imagery where available, seasonal vegetation profiles and credible supporting information to investigate apparent crop cycles, fallow periods, crop rotation or other cropping-system changes. Record the evidence and confidence for each interpretation. Do not identify crop species, intercropping, irrigation or management solely from a vegetation index; label unsupported cases as unknown. Report any field evidence or independent validation and its source.
4. For each farm and season, estimate vegetation establishment, peak and decline where observations support them. Compare Masika and Vuli, years, farms within wards, and wards, while recognising that the selected farms are a small purposive sample and do not represent the whole district.

## 3. Satellite data and vegetation indices

1. Use Google Earth Engine (GEE) or an equivalent reproducible workflow to acquire **Sentinel-2 Level-2A surface reflectance**, preferably the harmonized collection, for the study period. Report collection ID, dates, bands, spatial resolutions, reflectance scaling, cloud and cloud-shadow masking, compositing interval and valid observation counts. Inspect quality and document missing or contaminated periods.
2. Calculate and justify **at least eight optical vegetation indices**, including NDVI, EVI or EVI2, SAVI, NDRE and NDMI. Select the remaining indices to cover complementary greenness, soil-background, chlorophyll or canopy-moisture information. Provide each formula, band choice, units or dimensionless status, interpretation and limitations; apply reflectance scaling before indices with additive constants.
3. Extract a consistent farm-level time series for each index and provide seasonal statistics, including mean and peak values and peak timing where supported. Specify whether the index is calculated before or after compositing, the spatial reducer, analysis scale, resampling and treatment of mixed boundary pixels. Note that red-edge and SWIR bands have coarser native resolution than 10 m; resampling does not add detail. Check whether each small polygon has enough valid pixels and report excluded or uncertain estimates.
4. Use index profiles and maps as **proxies for vegetation condition and seasonal performance**, not direct measurements of yield, crop health or causal effects. Discuss soil background, clouds, saturation, mixed pixels, canopy differences and missing data. Compare indices and identify those most informative for the selected farms.
5. For an advanced comparison, integrate Sentinel-1 VV and VH time series using a consistent orbit and acquisition geometry, and describe preprocessing. If reporting VV/VH or VH/VV ratios, calculate ratios in linear backscatter units, not by dividing decibel values. Explain how radar complements cloudy-season optical observations and its limitations.

## 4. Analysis and interpretation

1. Create a farm-by-year-by-season table for **all** selected farms and both seasons, including farm ID, ward, year, season dates, index summaries, valid observation counts, interpreted cropping activity, evidence, confidence and explicit missing-data flags. Include a separate farm inventory with areas.
2. Compare seasonal and interannual patterns using appropriate descriptive statistics, time-series plots and maps. Explain any normalisation or anomaly baseline and any differences in observation coverage. Where justified, compare climate or rainfall patterns with vegetation response, recognising the coarse resolution of climate products and avoiding unsupported causal claims.
3. Identify contrasting farm trajectories and discuss practical implications for precision agriculture and farm monitoring. Explain boundary uncertainty, imagery dates, temporal and spatial resolution, potential changes in farm boundaries, season definitions, missing observations, lack of ground truth and the limits of generalising from the sample.
4. Make analyses reproducible: document data sources, access dates, scripts, parameters, coordinate systems, masks, compositing, and any manual decisions. Cite all datasets, imagery and supporting literature.

## 5. Expected outputs and deliverables

1. A labelled study-area map and farm-level maps or annotated imagery showing all manually traced boundaries.
2. KML/KMZ and a GIS-compatible polygon dataset, with a farm inventory documenting ward, location and area for every farm.
3. Reproducible GEE and other processing scripts, with instructions for importing the polygons and rerunning the analysis.
4. A machine-readable farm-by-year-by-season table and vegetation-index time series, including observation counts and missing-data flags.
5. Maps, charts and tables showing farm-level seasonal and interannual patterns, index comparisons and the supporting evidence for cropping-system interpretations.
6. A technical report in PDF: introduction and objectives; study area and selection; datasets and methods; results; discussion and limitations; conclusions and recommendations; references; and an appendix of farm inventory and season definitions. Give every figure and table a caption and source.

## 6. GitHub repository and submission

Create an individual repository, preferably named `AGE418_Practical_Assignment_2`, containing the report, scripts, polygon files, tables, figures and a README. The README must identify the student and registration number, study area, data sources, repository structure and step-by-step reproduction instructions. Do not include private landowner information.

Make the repository public or invite **`kadefue`** as a collaborator with access to a private repository. Submit the actual repository URL through the instructor's designated submission channel; mentioning the instructor alone is not submission. Email submissions are not accepted. The instructor will communicate the deadline.

## 7. Assessment expectations

Assessment will consider defensible farm selection and manual delineation; accurate area and administrative checks; quality of preprocessing and index calculations; completeness of the five-year, two-season farm analysis; evidence-based interpretation and uncertainty; radar integration; quality of maps and reporting; and reproducibility and repository organisation.
