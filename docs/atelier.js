"use strict";
const player=document.querySelector("#player"), status=document.querySelector("#status"), list=document.querySelector("#chapters");
const fmt=s=>[Math.floor(s/60),Math.floor(s%60)].map(n=>String(n).padStart(2,"0")).join(":");
(async()=>{
  const r=await fetch("chapitres.json");if(!r.ok)throw Error("chapitres");const chapters=await r.json();let n=-1;
  function play(i,auto){
    if(!chapters[i])return;
    if(n>=0)list.children[n].firstChild.removeAttribute("aria-current");
    n=i;const clip=chapters[i];
    list.children[i].firstChild.setAttribute("aria-current","true");
    player.src=clip.file;
    status.textContent=`${i+1}/${chapters.length} · ${clip.title}`;
    if(auto)player.play().catch(()=>{});
  }
  for(const [i,c] of chapters.entries()){const li=document.createElement("li"),button=document.createElement("button"),time=document.createElement("b");button.type="button";time.textContent=fmt(c.duration);button.append(time,document.createTextNode(c.title));button.onclick=()=>play(i,true);li.append(button);list.append(li);}
  player.addEventListener("ended",()=>play(n+1,true));play(0,false);
})().catch(()=>{status.textContent="Le sommaire des vidéos n’a pas chargé.";});
