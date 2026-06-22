# -*- coding: utf-8 -*-
"""Extract a compact normalized major-road network + vertiport points for the 3D UAM scene."""
import os, json, xml.etree.ElementTree as ET
SRC = r"C:/Users/xzhou/ASU Dropbox/Xuesong Zhou/grid2demandlite_dubai 1/dubai_area1.osm"
MAJOR = {"motorway","trunk","primary","secondary","motorway_link","trunk_link","primary_link"}
MINOR = {"tertiary","residential","unclassified"}
nodes={}; major=[]; minor=[]
for ev,el in ET.iterparse(SRC, events=("end",)):
    if el.tag=="node":
        try: nodes[el.get("id")]=(float(el.get("lon")),float(el.get("lat")))
        except: pass
    elif el.tag=="way":
        hw=None
        for t in el.findall("tag"):
            if t.get("k")=="highway": hw=t.get("v")
        refs=[nd.get("ref") for nd in el.findall("nd")]
        if hw and len(refs)>1:
            pts=[nodes[r] for r in refs if r in nodes]
            if len(pts)>1:
                if hw in MAJOR: major.append(pts)
                elif hw in MINOR: minor.append(pts)
        el.clear()

xs=[p[0] for w in major+minor for p in w]; ys=[p[1] for w in major+minor for p in w]
x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
def norm(p):
    X=(p[0]-x0)/(x1-x0)*20-10
    Z=(p[1]-y0)/(y1-y0)*14-7
    return [round(X,2),round(Z,2)]
def simp(ways, step):
    out=[]
    for w in ways:
        pl=[norm(p) for i,p in enumerate(w) if i%step==0 or i==len(w)-1]
        if len(pl)>1: out.append(pl)
    return out
mj=simp(major,2); mn=simp(minor,4)
# vertiports: spread points (use bounding spots + center)
verts=[
  {"n":"Vertiport Alpha (SZR)","p":norm((x1-0.004, y0+0.004))},
  {"n":"Vertiport Bravo (Al Barsha)","p":norm(((x0+x1)/2,(y0+y1)/2))},
  {"n":"Vertiport Charlie (North)","p":norm(((x0+x1)/2, y1-0.004))},
  {"n":"Vertiport Delta (West)","p":norm((x0+0.004,(y0+y1)/2))},
  {"n":"Vertiport Echo (SE Hub)","p":norm((x1-0.006, y0+0.010))},
  {"n":"Vertiport Foxtrot (NW)","p":norm((x0+0.006, y1-0.008))},
]
json.dump({"major":mj,"minor":mn,"verts":verts}, open("uam_net.json","w"))
print("major",len(mj),"minor",len(mn),"verts",len(verts))
