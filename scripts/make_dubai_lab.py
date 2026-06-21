# -*- coding: utf-8 -*-
"""Generate the self-contained Dubai GPS map-matching + safety lab HTML."""
import json, os

DATA = open('Dubai_Lab_data.json', encoding='utf-8').read()

HTML = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Dubai GPS Map-Matching & Safety Lab - IRF3 Day 1 PM</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
:root{--maroon:#8C1D40;--gold:#FFC627;--grey:#595959;}
html,body{margin:0;height:100%;font-family:Segoe UI,Arial,sans-serif;}
#map{position:absolute;top:62px;bottom:0;left:0;right:0;}
#bar{position:absolute;top:0;left:0;right:0;height:62px;background:var(--maroon);color:#fff;z-index:1000;display:flex;align-items:center;padding:0 14px;box-sizing:border-box;}
#bar h1{font-size:16px;margin:0;font-weight:700;}
#bar .tag{background:var(--gold);color:#000;font-size:10px;font-weight:700;border-radius:4px;padding:2px 6px;margin-left:10px;}
#bar .sub{font-size:11px;opacity:.85;margin-left:12px;}
.panel{position:absolute;z-index:1000;background:rgba(255,255,255,.96);border:1px solid #ccc;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.2);font-size:12px;}
#ctrl{top:74px;right:10px;width:212px;padding:8px 10px;}
#ctrl h3{margin:.2em 0 .4em;color:var(--maroon);font-size:13px;border-bottom:2px solid var(--gold);padding-bottom:2px;}
#ctrl label{display:block;margin:3px 0;cursor:pointer;}
#stats{bottom:14px;left:10px;width:210px;padding:8px 10px;}
#stats h3{margin:.2em 0 .4em;color:var(--maroon);font-size:13px;}
#stats .row{display:flex;justify-content:space-between;margin:2px 0;}
#stats .row b{color:var(--maroon);}
#tasks{bottom:14px;right:10px;width:244px;padding:8px 10px;max-height:44%;overflow:auto;}
#tasks h3{margin:.2em 0 .4em;color:var(--maroon);font-size:13px;}
#tasks ol{margin:.2em 0 .4em 1.1em;padding:0;}
#tasks li{margin:3px 0;}
.disc{font-size:10px;color:var(--grey);font-style:italic;margin-top:6px;border-top:1px dashed #ccc;padding-top:4px;}
.legend i{width:12px;height:12px;display:inline-block;margin-right:5px;border-radius:2px;vertical-align:middle;}
button{background:var(--maroon);color:#fff;border:none;border-radius:5px;padding:4px 8px;cursor:pointer;font-size:11px;}
button:hover{background:#6f1733;}
</style></head><body>
<div id="bar">
  <h1>Dubai Arterial - GPS Map-Matching &amp; Safety Lab</h1>
  <span class="tag">IRF3 - DAY 1 - PM LAB</span>
  <span class="sub">Base map - raw GPS - map matching - safety study</span>
</div>
<div id="map"></div>

<div id="ctrl" class="panel">
  <h3>Layers</h3>
  <label><input type="checkbox" id="L_raw" checked> Raw GPS trace (by speed)</label>
  <label><input type="checkbox" id="L_match" checked> Map-matched route</label>
  <label><input type="checkbox" id="L_conn"> Map-matching links</label>
  <label><input type="checkbox" id="L_delay"> Delay heat (matched)</label>
  <label><input type="checkbox" id="L_safe" checked> Safety events</label>
  <hr style="border:none;border-top:1px solid #eee;">
  <div class="legend" style="font-size:11px;">
    <div><i style="background:#2ecc71"></i>fast &gt;50 <i style="background:#f1c40f"></i>25-50 <i style="background:#e74c3c"></i>&lt;25 km/h</div>
    <div style="margin-top:3px"><i style="background:#e67e22"></i>stop <i style="background:#c0392b"></i>hard brake <i style="background:#8e44ad"></i>sharp turn</div>
  </div>
  <div style="margin-top:6px"><button id="play">&#9658; Play vehicle</button></div>
</div>

<div id="stats" class="panel">
  <h3>Trip statistics</h3>
  <div class="row"><span>GPS points</span><b id="s_pts"></b></div>
  <div class="row"><span>Matched segments</span><b id="s_seg"></b></div>
  <div class="row"><span>Avg speed</span><b id="s_spd"></b></div>
  <div class="row"><span>Max speed</span><b id="s_max"></b></div>
  <div class="row"><span>Total delay</span><b id="s_del"></b></div>
  <div class="row"><span>Stops</span><b id="s_stop"></b></div>
  <div class="row"><span>Hard brakes</span><b id="s_brake"></b></div>
  <div class="row"><span>Sharp turns</span><b id="s_turn"></b></div>
</div>

<div id="tasks" class="panel">
  <h3>&#9733; Participant tasks</h3>
  <ol>
    <li>Toggle <b>Raw GPS</b> vs <b>Map-matched</b> - where do they diverge most?</li>
    <li>Turn on <b>Map-matching links</b> - what causes the largest snap distances?</li>
    <li>Turn on <b>Delay heat</b> - which segment carries the most delay, and why?</li>
    <li>Inspect <b>Safety events</b> - are stops/brakes near intersections?</li>
    <li>Define the <b>state</b> a controller would read here (queue, arrivals, delay).</li>
    <li>What field feedback (Day 2 ATSPM) would confirm a retiming fix?</li>
  </ol>
  <div class="disc">Dubai-style training scenario using prototype GPS data (single probe trip, 28 Feb 2024). Not official RTA data. Map matching &amp; safety flags are illustrative.</div>
</div>

<script>
const DATA = __DATA__;
const map = L.map('map');
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
  {maxZoom:19, attribution:'(c) OpenStreetMap'}).addTo(map);

function spdColor(v){return v>=50?'#2ecc71':v>=25?'#f1c40f':'#e74c3c';}
function delayColor(d){return d>120?'#c0392b':d>30?'#e67e22':d>0?'#f1c40f':'#2ecc71';}
const evColor={stop:'#e67e22',brake:'#c0392b',turn:'#8e44ad'};

const rawLayer=L.layerGroup();
for(let i=1;i<DATA.pts.length;i++){
  const a=DATA.pts[i-1],b=DATA.pts[i];
  L.polyline([[a.lat,a.lon],[b.lat,b.lon]],{color:spdColor(b.spd),weight:4,opacity:.85}).addTo(rawLayer);
}
const matchLayer=L.layerGroup(), delayLayer=L.layerGroup();
DATA.segs.forEach(s=>{
  L.polyline(s.c,{color:'#2456b8',weight:5,opacity:.8}).bindPopup(
    'Segment '+s.f+'->'+s.t+'<br>Length '+s.len+' m<br>Free-flow '+s.fftt+'s - <b>Delay '+s.delay+'s</b>').addTo(matchLayer);
  L.polyline(s.c,{color:delayColor(s.delay),weight:7,opacity:.85}).bindPopup(
    'Delay '+s.delay+'s on '+s.f+'->'+s.t).addTo(delayLayer);
});
const connLayer=L.layerGroup();
DATA.conn.forEach(c=>{
  L.polyline([c[0],c[1]],{color:'#888',weight:1,dashArray:'3,3',opacity:.7})
   .bindPopup('snap '+c[2]+' m').addTo(connLayer);
});
const safeLayer=L.layerGroup();
DATA.pts.forEach(p=>{if(p.ev){L.circleMarker([p.lat,p.lon],{radius:p.ev==='stop'?4:6,
  color:evColor[p.ev],fillColor:evColor[p.ev],fillOpacity:.9,weight:1})
  .bindPopup(p.ev+' - '+p.spd+' km/h').addTo(safeLayer);}});

rawLayer.addTo(map); matchLayer.addTo(map); safeLayer.addTo(map);
const bounds=L.latLngBounds(DATA.pts.map(p=>[p.lat,p.lon])); map.fitBounds(bounds.pad(.1));

function bind(id,layer){const el=document.getElementById(id);
  el.onchange=()=>{el.checked?layer.addTo(map):map.removeLayer(layer);};}
bind('L_raw',rawLayer);bind('L_match',matchLayer);bind('L_conn',connLayer);
bind('L_delay',delayLayer);bind('L_safe',safeLayer);

const sp=DATA.pts.filter(p=>p.spd>0).map(p=>p.spd);
const sum=a=>a.reduce((x,y)=>x+y,0);
document.getElementById('s_pts').textContent=DATA.pts.length;
document.getElementById('s_seg').textContent=DATA.segs.length;
document.getElementById('s_spd').textContent=(sum(sp)/sp.length).toFixed(1)+' km/h';
document.getElementById('s_max').textContent=Math.max.apply(null,sp).toFixed(1)+' km/h';
document.getElementById('s_del').textContent=sum(DATA.segs.map(s=>s.delay)).toFixed(0)+' s';
document.getElementById('s_stop').textContent=DATA.pts.filter(p=>p.ev==='stop').length;
document.getElementById('s_brake').textContent=DATA.pts.filter(p=>p.ev==='brake').length;
document.getElementById('s_turn').textContent=DATA.pts.filter(p=>p.ev==='turn').length;

let veh=null,timer=null;
document.getElementById('play').onclick=()=>{
  if(timer){clearInterval(timer);timer=null;document.getElementById('play').innerHTML='&#9658; Play vehicle';return;}
  document.getElementById('play').innerHTML='&#10073;&#10073; Pause';
  let i=0; if(veh)map.removeLayer(veh);
  veh=L.circleMarker([DATA.pts[0].lat,DATA.pts[0].lon],{radius:7,color:'#000',fillColor:'#FFC627',fillOpacity:1,weight:2}).addTo(map);
  timer=setInterval(()=>{ if(i>=DATA.pts.length){clearInterval(timer);timer=null;document.getElementById('play').innerHTML='&#9658; Play vehicle';return;}
    const p=DATA.pts[i]; veh.setLatLng([p.lat,p.lon]); veh.setStyle({fillColor:spdColor(p.spd)}); i+=2; },60);
};
</script></body></html>'''

HTML = HTML.replace('__DATA__', DATA)
open('Dubai_GPS_Safety_Lab.html', 'w', encoding='utf-8').write(HTML)
print('wrote Dubai_GPS_Safety_Lab.html', round(os.path.getsize('Dubai_GPS_Safety_Lab.html')/1024,1), 'KB')
