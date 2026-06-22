# Data sources & licensing

All data here is **open or prototype** and used for **training only — not official RTA data.**

| Asset | Source | License / note |
|---|---|---|
| `figures/dubai_network.png` | OpenStreetMap extract (Al Barsha / Sheikh Zayed Road area, lat 25.09–25.14, lon 55.10–55.16) | © OpenStreetMap contributors, **ODbL** |
| `figures/dubai_grid2demand.png`, `dubai_demand_heat.png` | grid2demand output on the OSM area (121 zones, 531 OD pairs, ~46k trips) | derived from OSM (ODbL) + grid2demand |
| `data/Dubai_Lab_data.json` | a single probe-vehicle GPS trip (28 Feb 2024) + map-matched route with per-segment delay | prototype probe data; map-matching & safety flags are **illustrative** |
| Map tiles in the GPS lab | OpenStreetMap tile server via Leaflet | © OpenStreetMap contributors |

## Attribution to include when publishing
> Base map and network data © OpenStreetMap contributors, available under the Open Database License (ODbL). Demand generated with grid2demand. Probe GPS and dashboards are prototypes for training; they do not represent official Dubai RTA data.

## Safety-flag thresholds (GPS lab)
stop < 5 km/h · hard brake Δ > 18 km/h between consecutive points · sharp turn heading-change > 50° at > 15 km/h. Tune in `scripts/make_dubai_lab.py`.

## Dubai innovation reference
- Dubai Airshow — Future of UAM: https://www.dubaiairshow.aero/usefulinfo/info/news/future-of-uam/ — https://www.dubaiairshow.aero/
