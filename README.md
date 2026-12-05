# GeoSpatial-OpenKit

Open-source collection of Python and Google Earth Engine (GEE) workflows for accessible geophysical, terrain, and environmental spatial modeling.

## Overview
`GeoSpatial-OpenKit` provides lightweight, reproducible scripts for students and researchers working with Digital Elevation Models (DEM), slope/aspect derivation, and environmental suitability mapping without relying on expensive proprietary GIS suites.

## Features
- **Terrain & DEM Processing (`terrain_analysis.py`):** Computes slope, aspect, and elevation statistics from GeoTIFF rasters (e.g., DEMNAS / SRTM).
- **Reproducible Workflows:** Built on standard open-source geospatial libraries (`numpy`, `rasterio`).

## Quick Start
```bash
pip install numpy rasterio
python terrain_analysis.py
