# IA 3 — Satellite Tracking System

Real-time satellite tracking system written in Python, designed to run on Android through Termux and on Linux.

IA 3 downloads public Two-Line Element (TLE) data, deduplicates objects by NORAD catalog ID, and computes which satellites are currently above the observer horizon.

## Features

- Public TLE data ingestion with multiple fallback sources
- Deduplication by NORAD catalog ID
- Real-time altitude, azimuth, and range calculation
- Observer-based visibility filtering
- Lightweight execution on mobile hardware via Termux
- Modular structure prepared for catalog scaling

## Data Sources

- AMSAT TLE distribution
- CelesTrak public catalog
- Ivan Stanojevic TLE API

All orbital data comes from public sources. IA 3 is the tracking software, not the owner of the satellites or the orbital data.

## Requirements

- Python 3
- requests
- skyfield
- colorama

## Installation

    pip install requests skyfield colorama

## Usage

    python ia3_nexus_17k.py

## Output

For each visible satellite, IA 3 reports:

- Satellite name
- Altitude in degrees
- Azimuth in degrees
- Range in kilometers

## Architecture

    TLE Sources -> Ingestion -> Deduplication -> Orbital Propagation -> Observer Visibility -> Terminal Report

## Roadmap

- [x] Public TLE ingestion with fallback sources
- [x] NORAD-based deduplication
- [x] Real-time visibility calculation
- [ ] Full active catalog scaling (17,000+ objects)
- [ ] Next-pass prediction
- [ ] CSV / JSON report export
- [ ] Configurable observer location

## Limitations

- Accuracy depends on the freshness of public TLE data
- Results are for educational and observational use
- Not certified for operational, navigation, or collision-avoidance use

## Author

Carlos Damian Ruiz Resendiz
Independent developer — IA 3 Project
GitHub: @StDamian6

## License

MIT License. See LICENSE file for details.
