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

## Sample Output

Real output generated on Termux:

    [H[2J[3J◣ IA 3 // NEXUS 17K+ // RECOLECTA POR PAGINAS ◥
    [IA3] Recolectando Ivan por paginas...
      Ivan pag 1: +20 | total 20
      Ivan pag 2: +20 | total 40
      Ivan pag 3: +20 | total 60
      Ivan pag 4: +20 | total 80
      Ivan pag 5: +20 | total 100
      Ivan pag 6: +20 | total 120
      Ivan pag 7: +20 | total 140
      Ivan pag 8: +19 | total 159
      Ivan pag 9: +19 | total 178
      Ivan pag 10: +20 | total 198
      Ivan pag 11: +20 | total 218
      Ivan pag 12: +20 | total 238
      Ivan pag 13: +19 | total 257
      Ivan pag 14: +20 | total 277
      Ivan pag 15: +18 | total 295
      Ivan pag 16: +20 | total 315
      Ivan pag 17: +20 | total 335
      Ivan pag 18: +19 | total 354
      Ivan pag 19: +15 | total 369
      Ivan pag 20: +20 | total 389
      Ivan pag 21: +19 | total 408
      Ivan pag 22: +14 | total 422
      Ivan pag 23: +20 | total 442
      Ivan pag 24: +18 | total 460
      Ivan pag 25: +15 | total 475
      Ivan pag 26: +19 | total 494
      Ivan pag 27: +19 | total 513
      Ivan pag 28: +20 | total 533
      Ivan pag 29: +20 | total 553
      Ivan pag 30: +19 | total 572
      Ivan pag 31: +20 | total 592
      Ivan pag 32: +18 | total 610
      Ivan pag 33: +19 | total 629
      Ivan pag 34: +20 | total 649
      Ivan pag 35: +17 | total 666
      Ivan pag 36: +19 | total 685
      Ivan pag 37: +17 | total 702
      Ivan pag 38: +19 | total 721
