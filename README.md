# dubai-signal-digital-twin-lab

Browser-based teaching labs for **traffic-signal policy, coordination, and a city digital twin**, built for the IRF3 course (Traffic Signal Design, ITS & Emerging Mobility). Everything runs locally in the browser — **no install** — and is based on **open data** (OpenStreetMap + grid2demand), framed as a Dubai-style training scenario.

> Training material only — **not official RTA data**.

## Contents
```
index.html                      # landing page (GitHub Pages friendly)
labs/
  Dubai_GPS_Safety_Lab.html     # real probe GPS: map-matching + safety study (Leaflet)
  Dubai_DigitalTwin_Lab.html    # 3-signal corridor twin: policy -> consequence, baseline compare
  Dubai_UAM_3D.html             # 3D eVTOL / vertiport scene (Three.js)
  IRF3_Day1_Teaching_Guide.html # instructor guide: creative + classical signal logic
data/
  Dubai_Lab_data.json           # embedded GPS/route data for the GPS lab
figures/                        # Dubai network, grid2demand OD, attraction heatmap (PNG)
docs/
  IRF3_Teaching_Plan.md         # plan, timetable, practice, student know-how
  day1_sigmax_dubai_intersection.md
scripts/
  make_dubai_lab.py             # rebuild Dubai_Lab_data.json from GPS CSVs
  make_dubai_figs.py            # rebuild the Dubai figures from OSM + grid2demand
DATA_SOURCES.md                 # data provenance & licensing
```

## Run it
- **Open any file in `labs/` by double-click** — the GPS lab and digital twin need internet only for the map tiles / Leaflet CDN.
- Or serve locally: `python -m http.server` then open `http://localhost:8000/`.
- Or publish with **GitHub Pages** (Settings → Pages → deploy from `main` / root); `index.html` is the landing page.

## The three labs
| Lab | What it teaches |
|---|---|
| **GPS Map-Matching & Safety** | raw GPS → map-matched route; per-segment delay; safety events (stops, hard-brakes, sharp turns) |
| **Corridor Digital Twin** | change cycle/offset/split/demand → watch avg delay, arrival-on-green, stops, queue, throughput vs a saved baseline; "Auto green-wave"; 5 role missions |
| **Day-1 Teaching Guide** | the creative mini-sessions (0A–3A) + classical signal logic + activities + assessment |
| **Urban Air Mobility (3D)** | eVTOL air taxis between vertiports over the Dubai network (Three.js); future multimodal layer |

## Rebuild the data/figures
```
python scripts/make_dubai_lab.py    # -> data/Dubai_Lab_data.json
python scripts/make_dubai_figs.py   # -> figures/*.png   (needs the source OSM + grid2demand CSVs)
```

## License
Code/labs: MIT (suggested). Data: see `DATA_SOURCES.md` — OpenStreetMap is © OpenStreetMap contributors (ODbL).
