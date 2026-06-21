# Day 1 (end of morning) — Sigma-X: a typical Dubai intersection

**Goal:** turn the morning's policy logic into a *relatable Dubai design* and a machine-readable inventory that the afternoon digital twin can run.

**Tool:** `IRF 13 - Traffic Signal_Day_1/Day_1/Hands_on/Sigma-X-master/` (Sigma-X workbook + UTDF/GMNS export).
**Data:** Dubai grid2demand / OSM (Al Barsha / Sheikh Zayed Road area) — `dubai_network.png`, `dubai_grid2demand.png`, `dubai_demand_heat.png`.

## Dubai context (so it's relatable)
- **Freeway corridors:** Sheikh Zayed Rd (E11), Al Khail Rd (E44), Sheikh Mohammed bin Zayed Rd (E311), Emirates Rd (E611).
- **Surface arterials (signalized):** Umm Suqeim St, Al Wasl St, Al Safa St, Hessa / Jumeirah Streets.
- **Typical complexity to model:** 3–4 through lanes/dir · **dual left-turn** bays · **free-right slip lanes** (yield to pedestrians) · **dedicated U-turn slots** (indirect left) · **wide crossings → long pedestrian clearance (heat)** · metro/bus stops · strong AM/PM directional peaks · nearby grade separation.

## The exercise intersection (Dubai-style)
| Approach | Lanes |
|---|---|
| Major (e.g. Umm Suqeim St) EB/WB | 3 through + **dual left** + free-right slip + U-turn slot |
| Minor (side arterial) NB/SB | 2 through + single left + right |

Assume an AM peak heavy on the major street, and a wide (~30 m) pedestrian crossing on the major.

## Steps in Sigma-X
1. **Lane groups** — set them, including the dual-left and the free-right slip.
2. **Volumes** — enter peak-hour movement volumes (use grid2demand OD as a guide).
3. **Phasing** — choose a sequence; protected **dual** left turns? lead/lag? U-turn handling.
4. **Timing** — compute cycle, splits, yellow/all-red.
5. **Pedestrian check** — FDW = crossing length / 3.5 ft/s for the **wide** crossing; does it control the minimum green?
6. **Export** — UTDF → GMNS (`SigmaX2GMNS` / `UTDF2GMNS`).

## Deliverable (morning artifact)
- One Dubai intersection as a **machine-readable signal inventory** (GMNS/UTDF).
- One sentence: *"the timing plan as a basic policy"* (what action, how long, under what safety constraint).

## Bridge to the afternoon
Load this corridor into **`Dubai_DigitalTwin_Lab.html`** → change cycle/offset/split → watch queue, delay, and arrival-on-green respond. Then **`Dubai_GPS_Safety_Lab.html`** shows the same corridor with real probe GPS (map matching + safety).

> Dubai scenario uses prototype / open data (OSM + grid2demand) — not official RTA data.
