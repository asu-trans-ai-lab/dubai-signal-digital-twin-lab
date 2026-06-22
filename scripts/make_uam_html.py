# -*- coding: utf-8 -*-
import json
DATA=open("uam_net.json").read()
HTML=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Dubai Urban Air Mobility (UAM) - 3D simulated</title>
<script src="https://unpkg.com/three@0.128.0/build/three.min.js"></script>
<style>
:root{--maroon:#8C1D40;--gold:#FFC627}
html,body{margin:0;height:100%;overflow:hidden;font-family:Segoe UI,Arial,sans-serif;background:#0b1020}
#hud{position:absolute;top:0;left:0;right:0;padding:10px 16px;color:#fff;z-index:5;
  background:linear-gradient(180deg,rgba(140,29,64,.92),rgba(140,29,64,0));pointer-events:none}
#hud h1{margin:0;font-size:18px} #hud .tag{background:var(--gold);color:#000;font-size:10px;font-weight:700;border-radius:4px;padding:2px 6px}
#hud p{margin:4px 0 0;font-size:12px;opacity:.92;max-width:760px}
#panel{position:absolute;bottom:12px;left:12px;z-index:5;background:rgba(11,16,32,.8);color:#fff;border:1px solid #33405e;border-radius:8px;padding:8px 12px;font-size:12px}
#panel button{background:var(--maroon);color:#fff;border:none;border-radius:5px;padding:5px 10px;cursor:pointer;margin-right:6px}
#panel input{vertical-align:middle}
.disc{position:absolute;bottom:12px;right:12px;z-index:5;color:#9fb0d0;font-size:10px;font-style:italic;max-width:300px;text-align:right}
canvas{display:block}
</style></head><body>
<div id="hud">
  <h1>Dubai Urban Air Mobility (UAM) &mdash; the future <span class="tag">3D &middot; SIMULATED</span></h1>
  <p>eVTOL air taxis flying between <b>vertiports</b> over the Dubai network (Al Barsha / Sheikh Zayed Road).
  UAM is coming to the region (e.g. Joby &mdash; backed by Toyota &mdash; and SkyDrive). The signal network stays the
  ground layer; vertiports add the air layer of a future multimodal city.</p>
</div>
<div id="panel">
  <button id="play">&#9658; Pause</button>
  <label>fleet <input id="fleet" type="range" min="3" max="18" value="9"></label>
  <label>speed <input id="spd" type="range" min="1" max="6" value="3"></label>
</div>
<div class="disc">Simulated for training (Day 1 / emerging mobility). Network &copy; OpenStreetMap contributors (ODbL). Not official RTA data.</div>
<script>
const DATA = __DATA__;
let scene,cam,rend,t=0,running=true,fleet=[],FLEETN=9,SPD=3,camA=0;
const verts=DATA.verts.map(v=>new THREE.Vector3(v.p[0],0,v.p[1]));
init(); animate();

function makeLabel(txt){
  const c=document.createElement('canvas');c.width=256;c.height=64;const x=c.getContext('2d');
  x.fillStyle='rgba(140,29,64,.85)';x.fillRect(0,0,256,64);x.fillStyle='#FFC627';x.font='bold 22px Arial';
  x.textAlign='center';x.fillText(txt,128,40);
  const tx=new THREE.CanvasTexture(c);const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:tx,transparent:true}));
  sp.scale.set(3.4,0.85,1);return sp;
}
function evtol(){
  const g=new THREE.Group();
  const body=new THREE.Mesh(new THREE.BoxGeometry(0.55,0.16,0.28),new THREE.MeshStandardMaterial({color:0xeef2f6,metalness:.5,roughness:.4}));
  g.add(body);
  const cab=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.12,0.24),new THREE.MeshStandardMaterial({color:0x2456b8}));
  cab.position.set(0.08,0.10,0);g.add(cab);
  g.rotors=[];
  for(const dx of [-0.28,0.28]) for(const dz of [-0.22,0.22]){
    const arm=new THREE.Mesh(new THREE.BoxGeometry(0.05,0.03,0.05),new THREE.MeshStandardMaterial({color:0x556}));
    arm.position.set(dx,0.06,dz);g.add(arm);
    const r=new THREE.Mesh(new THREE.CylinderGeometry(0.17,0.17,0.02,16),new THREE.MeshStandardMaterial({color:0x222a3a,transparent:true,opacity:.55}));
    r.position.set(dx,0.12,dz);g.add(r);g.rotors.push(r);
  }
  g.userData={a:0,b:1,t:Math.random()};
  pick(g.userData);return g;
}
function pick(u){u.a=Math.floor(Math.random()*verts.length);do{u.b=Math.floor(Math.random()*verts.length);}while(u.b===u.a);u.t=0;
  u.dur=2+Math.random()*2;}
function init(){
  scene=new THREE.Scene();scene.background=new THREE.Color(0x0b1020);scene.fog=new THREE.Fog(0x0b1020,28,60);
  cam=new THREE.PerspectiveCamera(52,innerWidth/innerHeight,0.1,200);
  rend=new THREE.WebGLRenderer({antialias:true});rend.setSize(innerWidth,innerHeight);rend.setPixelRatio(devicePixelRatio);
  document.body.appendChild(rend.domElement);
  scene.add(new THREE.AmbientLight(0x8899bb,0.7));
  const d=new THREE.DirectionalLight(0xffffff,0.9);d.position.set(10,20,8);scene.add(d);
  // ground
  const gp=new THREE.Mesh(new THREE.PlaneGeometry(40,28),new THREE.MeshStandardMaterial({color:0x121a30}));
  gp.rotation.x=-Math.PI/2;gp.position.y=-0.02;scene.add(gp);
  // roads
  addLines(DATA.minor,0x33405e,0.02,1);
  addLines(DATA.major,0xffc627,0.05,2);
  // vertiports
  DATA.verts.forEach((v,i)=>{
    const x=v.p[0],z=v.p[1];
    const pad=new THREE.Mesh(new THREE.CylinderGeometry(0.62,0.62,0.08,28),new THREE.MeshStandardMaterial({color:0xFFC627,emissive:0x6b5400,emissiveIntensity:.4}));
    pad.position.set(x,0.04,z);scene.add(pad);
    const ring=new THREE.Mesh(new THREE.TorusGeometry(0.62,0.04,8,28),new THREE.MeshStandardMaterial({color:0x8C1D40}));
    ring.rotation.x=Math.PI/2;ring.position.set(x,0.06,z);scene.add(ring);
    const beam=new THREE.Mesh(new THREE.CylinderGeometry(0.03,0.03,1.4,8),new THREE.MeshStandardMaterial({color:0x8C1D40,emissive:0x8C1D40,emissiveIntensity:.5}));
    beam.position.set(x,0.7,z);scene.add(beam);
    const lab=makeLabel(v.n.split('(')[0].trim());lab.position.set(x,1.7,z);scene.add(lab);
  });
  for(let i=0;i<FLEETN;i++){const e=evtol();scene.add(e);fleet.push(e);}
  addEventListener('resize',()=>{cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();rend.setSize(innerWidth,innerHeight);});
  document.getElementById('play').onclick=()=>{running=!running;document.getElementById('play').innerHTML=running?'&#10073;&#10073; Pause':'&#9658; Play';};
  document.getElementById('fleet').oninput=e=>{const n=+e.target.value;
    while(fleet.length<n){const x=evtol();scene.add(x);fleet.push(x);}
    while(fleet.length>n){scene.remove(fleet.pop());}};
  document.getElementById('spd').oninput=e=>SPD=+e.target.value;
}
function addLines(ways,color,y,w){
  const m=new THREE.LineBasicMaterial({color});
  ways.forEach(pl=>{const pts=pl.map(p=>new THREE.Vector3(p[0],y,p[1]));
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),m));});
}
function animate(){requestAnimationFrame(animate);
  const dt=0.016;
  if(running){t+=dt;camA+=dt*0.06;
    fleet.forEach(e=>{const u=e.userData;u.t+=dt*SPD/ (u.dur*4);
      if(u.t>=1){u.a=u.b;do{u.b=Math.floor(Math.random()*verts.length);}while(u.b===u.a);u.t=0;u.dur=2+Math.random()*2;}
      const A=verts[u.a],B=verts[u.b];const tt=u.t;
      const x=A.x+(B.x-A.x)*tt, z=A.z+(B.z-A.z)*tt, y=0.3+Math.sin(Math.PI*tt)*(3.2+ (u.a%3));
      e.position.set(x,y,z);
      const nx=A.x+(B.x-A.x)*Math.min(1,tt+0.02), nz=A.z+(B.z-A.z)*Math.min(1,tt+0.02);
      e.lookAt(nx,y,nz);
      e.rotors.forEach(r=>r.rotation.y+=0.8);
    });
  }
  const R=24; cam.position.set(Math.cos(camA)*R,14,Math.sin(camA)*R);cam.lookAt(0,0.5,0);
  rend.render(scene,cam);
}
</script></body></html>'''
open("Dubai_UAM_3D.html","w",encoding="utf-8").write(HTML.replace("__DATA__",DATA))
import os;print("wrote Dubai_UAM_3D.html",round(os.path.getsize("Dubai_UAM_3D.html")/1024,1),"KB")
