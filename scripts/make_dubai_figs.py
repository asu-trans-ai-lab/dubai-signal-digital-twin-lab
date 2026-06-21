# -*- coding: utf-8 -*-
"""Build real Dubai figures from the grid2demand / OSM dataset (Al Barsha / SZR area)."""
import os, csv, xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np

SRC = r"C:/Users/xzhou/ASU Dropbox/Xuesong Zhou/grid2demandlite_dubai 1"
OUT = "LaTeX_Slides/figures/dubai"
os.makedirs(OUT, exist_ok=True)
ASUM = "#8C1D40"; GOLD = "#FFC627"; TEAL = "#0F6E78"

# ---- parse OSM ways (Dubai network) ----
nodes = {}
ways = []   # (highway_type, [(lon,lat),...])
MAJOR = {"motorway","trunk","primary","motorway_link","trunk_link","primary_link"}
cur = None
for ev, el in ET.iterparse(os.path.join(SRC, "dubai_area1.osm"), events=("start","end")):
    if ev == "end":
        if el.tag == "node":
            try: nodes[el.get("id")] = (float(el.get("lon")), float(el.get("lat")))
            except: pass
        elif el.tag == "way":
            refs = [nd.get("ref") for nd in el.findall("nd")]
            hw = None
            for t in el.findall("tag"):
                if t.get("k") == "highway": hw = t.get("v")
            if hw and len(refs) > 1:
                pts = [nodes[r] for r in refs if r in nodes]
                if len(pts) > 1: ways.append((hw, pts))
            el.clear()
print("ways:", len(ways), "nodes:", len(nodes))

minor = [p for hw,p in ways if hw not in MAJOR]
major = [p for hw,p in ways if hw in MAJOR]
BB = dict(xlim=(55.1047,55.1560), ylim=(25.0948,25.1425))

def base_network(ax, title):
    ax.add_collection(LineCollection(minor, colors="#b9c2c9", linewidths=0.5))
    ax.add_collection(LineCollection(major, colors=ASUM, linewidths=2.0))
    ax.set_xlim(*BB['xlim']); ax.set_ylim(*BB['ylim'])
    ax.set_aspect(1/np.cos(np.radians(25.12)))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, color=ASUM, fontsize=13, fontweight="bold", loc="left")
    for s in ax.spines.values(): s.set_edgecolor("#ccc")

# ---- Fig 1: Dubai network (major vs minor) ----
fig, ax = plt.subplots(figsize=(7,5.2))
base_network(ax, "Dubai study area  -  Al Barsha / Sheikh Zayed Road (OSM)")
ax.plot([],[],color=ASUM,lw=2,label="major roads (motorway/trunk/primary)")
ax.plot([],[],color="#b9c2c9",lw=1,label="local streets")
ax.legend(loc="lower right", fontsize=8, frameon=True)
fig.tight_layout(); fig.savefig(f"{OUT}/dubai_network.png", dpi=160); plt.close(fig)

# ---- zones + demand ----
zc = {}
for r in csv.DictReader(open(os.path.join(SRC,"zone.csv"),encoding="utf-8")):
    try: zc[r["activity_zone_id"]] = (float(r["centroid_x"]), float(r["centroid_y"]))
    except: pass
od = []
for r in csv.DictReader(open(os.path.join(SRC,"demand.csv"),encoding="utf-8")):
    try: v=float(r["volume"])
    except: v=0
    if v>0 and r["o_zone_id"]!=r["d_zone_id"]:
        o=zc.get(r["o_zone_id"]); d=zc.get(r["d_zone_id"])
        if o and d: od.append((o,d,v))
print("OD desire lines:", len(od))
vmax = max(v for *_ ,v in od) if od else 1

# ---- Fig 2: grid2demand zones + OD desire lines ----
fig, ax = plt.subplots(figsize=(7,5.2))
ax.add_collection(LineCollection(minor, colors="#d6dde2", linewidths=0.4))
ax.add_collection(LineCollection(major, colors="#9aa7af", linewidths=1.2))
# zone grid centroids
xs=[p[0] for p in zc.values()]; ys=[p[1] for p in zc.values()]
ax.scatter(xs, ys, s=10, color=TEAL, zorder=4, label="grid2demand zones (121)")
# OD lines
segs=[[o,d] for o,d,v in od]; lw=[0.2+3.0*(v/vmax) for *_ ,v in od]
cols=[(0.55,0.11,0.25,0.15+0.5*(v/vmax)) for *_ ,v in od]
ax.add_collection(LineCollection(segs, colors=cols, linewidths=lw, zorder=3))
ax.set_xlim(*BB['xlim']); ax.set_ylim(*BB['ylim'])
ax.set_aspect(1/np.cos(np.radians(25.12))); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("grid2demand on Dubai  -  zones + OD desire lines (531 pairs, ~46k trips)",
             color=ASUM, fontsize=12, fontweight="bold", loc="left")
ax.plot([],[],color=ASUM,lw=2,label="OD desire line (width ~ volume)")
ax.legend(loc="lower right", fontsize=8, frameon=True)
for s in ax.spines.values(): s.set_edgecolor("#ccc")
fig.tight_layout(); fig.savefig(f"{OUT}/dubai_grid2demand.png", dpi=160); plt.close(fig)

# ---- Fig 3: attraction heatmap by zone (grid) ----
attr={}
for o,d,v in od: attr[d]=attr.get(d,0)+v
fig, ax = plt.subplots(figsize=(7,5.2))
ax.add_collection(LineCollection(minor, colors="#e3e9ec", linewidths=0.3))
av=[attr.get(z,0) for z in zc];
sc=ax.scatter([zc[z][0] for z in zc],[zc[z][1] for z in zc], c=av, s=120, cmap="YlOrRd",
              edgecolors="#888", linewidths=0.4, marker="s", zorder=3)
ax.set_xlim(*BB['xlim']); ax.set_ylim(*BB['ylim'])
ax.set_aspect(1/np.cos(np.radians(25.12))); ax.set_xticks([]); ax.set_yticks([])
ax.set_title("Dubai trip attraction by zone (grid2demand)", color=ASUM, fontsize=13, fontweight="bold", loc="left")
cb=fig.colorbar(sc, ax=ax, shrink=0.8); cb.set_label("attracted trips", fontsize=8)
for s in ax.spines.values(): s.set_edgecolor("#ccc")
fig.tight_layout(); fig.savefig(f"{OUT}/dubai_demand_heat.png", dpi=160); plt.close(fig)

print("saved:", sorted(os.listdir(OUT)))
