# IRF3 — Traffic Signal Design, ITS & Emerging Mobility
## Overall Teaching Plan, Timetable, Practice & Student Know-How

**Format:** 3-day in-person professional training (RTA Training Cycle 2026).
**Daily window:** 08:30–14:00 (Day 1 ends with a hands-on lab; breaks: coffee + lunch).
**Teaching model:** *creative hook → classical signal concept → engineering rule → participant action → next.*
Letter files (0A, 1A…) = creative interleave slides; "Session N" = the classical decks; HTML labs = applied practice.

---

## 1. Audience & student know-how

**Audience:** transportation engineers, traffic-signal designers, ITS professionals, planners, TMC/agency staff (mixed levels).

**Entry (assumed):** basic traffic engineering vocabulary; comfort reading a map; no coding required.

**Exit competencies — by the end, a participant can:**
| Level | Can do |
|---|---|
| Define | phase, cycle, split, offset, clearance, saturation flow, v/c, LOS, SPaT/MAP, ATSPM |
| Recognize | read a ring-barrier, a time-space diagram, a Purdue/ATSPM chart, a dashboard |
| Compute / diagnose | Webster cycle & green split, v/c, pedestrian clearance; diagnose a corridor |
| Explain the policy | "phase = safe action", "timing plan = basic policy", "queue/delay = consequence", "ATSPM = feedback" |
| Apply to a scenario | build a Dubai signal inventory; tune a corridor in the digital twin; sketch a TMC/digital-twin deployment roadmap |

**Three take-home artifacts:** (1) a digital **signal inventory** (Day 1), (2) a corridor **green-wave / ATSPM diagnosis** (Day 2), (3) an **agency deployment roadmap** (Day 3).

---

## 2. Three-day timetable

### Day 1 — Architecture of Signal Control (logic of safe policy)
| Time | Block | Type |
|---|---|---|
| 08:30 | **0A** Opening spine — "a signal is a right-of-way policy system" | creative |
| 08:40 | **1A** Falcon/nature → why signalize, warrants (Priority-Stack vote) | creative → Session 1 |
| 09:10 | **1B** Human body → yellow/all-red/ped clearance (Stop-or-Go) | creative → Session 1 |
| 09:30 | **1C** AlphaGo/DP/RL → state/action/policy (Legal-action quiz) | creative → Session 1 |
| 10:00 | *coffee* | — |
| 10:15 | **2A** Phase = safe action; ring-barrier grammar (movement cards) | creative → Session 2 |
| 10:45 | **2B** GMNS inventory = machine-readable policy (build-the-object) | creative → Session 2 |
| 11:00 | **2C** Timing plan = basic policy (Green-Time Budget Game) | creative → Session 2 |
| 11:20 | **2D** Hands-on: a typical **Dubai intersection in Sigma-X** | hands-on |
| 11:30 | *lunch* | — |
| 12:30 | **3A-0** Afternoon opener — Dubai RTA projects (signal AI/digital-twin, 67 measures, Vision Zero) + UAM future | context |
| 12:45 | **3A** Lab — **ASU example first** (Apache/Tempe), then **Dubai adapted** (GPS + Digital-Twin); role missions, Dashboard Detective | lab |
| 13:55 | Bridge to Day 2 (ATSPM = feedback) | — |

**Lab principle:** learn each tool on the proven **ASU complete example** first, then apply it to the **Dubai-adapted** version — so the method is clear before the local data. RTA's own UTC-UX Fusion upgrade uses **AI + digital twin** (up to 37% flow gain), which is exactly the loop these labs practice.

### Day 2 — Corridor Coordination, ATSPM & the Green Wave → Intro to ITS
| Time | Block |
|---|---|
| 08:30 | Coordination: offsets, bandwidth, time-space; GMNS/Sigma-X/UTDF inventory |
| 09:30 | **ATSPM** — Purdue Coordination Diagram, split monitor, arrivals-on-green; each measure ↔ a Day-1 building block |
| 10:15 | *coffee* |
| 10:30 | **Green wave & GreenSync** — survival functions, Ray Road case; dashboards |
| 11:30 | *lunch* |
| 12:30 | Detection, AI & computer vision (CNN → FCN → transformers); data fusion |
| 13:45 | Bridge to Day 3 |

### Day 3 — Connected Vehicles, TMCs, LiFi & Emerging Mobility
| Time | Block |
|---|---|
| 08:30 | Connected-vehicle readiness — SPaT/MAP, TSP, I2X safety; CV dashboard |
| 09:45 | Traffic Management Centers (TMC) + LiFi vs DSRC/C-V2X |
| 10:15 | *coffee* |
| 10:30 | MaaS & emerging mobility — digital infrastructure (Japan), SFAz AV/ZEV |
| 11:30 | *lunch* |
| 12:30 | Capstone: agency deployment roadmap + city-scale digital twin |
| 13:30 | Closing assessment |

---

## 3. Practice (hands-on & activities)

**Recurring activities (every ~10–15 min there is a vote/build/discuss):**
1. **Dubai Priority Stack** (1A) — rank hard-constraint → efficiency.
2. **Stop or Go?** (1B) — dilemma-zone vote on yellow onset.
3. **Legal Action Quiz** (1C/2A) — legal / illegal / conditional phases.
4. **Green-Time Budget Game** (2C) — allocate 100 s of green; who complains?
5. **Signal Policy Card** (before lab) — state/action/policy/safety/feedback.
6. **Dashboard Detective** (3A) — worst movement, cause, one safe fix.

**Hands-on tools (browser, no install):**
- **Sigma-X** workbook → a typical Dubai intersection → UTDF/GMNS export (Day 1, 2D).
- **Dubai_GPS_Safety_Lab.html** — real probe GPS: map-matching + safety study.
- **Dubai_DigitalTwin_Lab.html** — change cycle/offset/split, watch queue/delay/AoG vs a saved baseline; role missions.
- **Dubai_UAM_3D.html** — 3D scene of eVTOL air taxis flying between vertiports over the Dubai network (future / emerging-mobility).
- Existing ASU dashboards (timing explorer, CV, corridor sim, compare) — used as the **complete example first**, then reframed Dubai-style.

**Role missions (afternoon, same twin):** G1 signal engineer · G2 safety · G3 TMC · G4 transit · G5 data.

---

## 4. Assessment (100 points)
| Component | Pts |
|---|---:|
| Day 1 quiz (fundamentals) | 20 |
| Day 2 quiz (coordination & ATSPM) | 20 |
| Day 3 quiz (CV/TMC/LiFi/mobility) | 15 |
| Hands-on worksheets | 25 |
| Final integrated case | 20 |

Pass 70 · Distinction 85 · advanced AI/RL questions are **bonus only**, never a pass/fail barrier.
Tiers on every concept: **Must Know** (exam) / **Should Know** (practice) / **Future Ready** (concept, not code).

---

## 5. Materials & tools
- **Creative interleave decks:** `IRF3_D1_00_Methodology_Flow`, `0A, 1A, 1B, 1C, 2A, 2B, 2C, 2D, 3A` (PDF + LaTeX).
- **Classical decks (existing):** Day 1 session_1 (123 slides), session_2 GMNS, section_3 AI (144 slides); Day 2 & Day 3 integrated decks.
- **HTML labs + data:** see the `github_dubai-signal-digital-twin-lab/` package.
- **Teaching guide:** `IRF3_Day1_Teaching_Guide.html`; flow index `DAY1_FLOW_INDEX.md`; image credits `IMAGE_CREDITS.md`.

> Dubai scenarios use open/prototype data (OpenStreetMap + grid2demand) — **not official RTA data**.
