"use strict";
const player=document.querySelector("#player"), status=document.querySelector("#status"), list=document.querySelector("#chapters");
const fallback=document.querySelector("#media-fallback"), direct=document.querySelector("#media-link");
const fmt=s=>[Math.floor(s/60),Math.floor(s%60)].map(n=>String(n).padStart(2,"0")).join(":");
(async()=>{
  const r=await fetch("chapitres.json");if(!r.ok)throw Error("chapitres");const chapters=await r.json();let n=-1;
  function play(i,auto){
    if(!chapters[i])return;
    if(n>=0)list.children[n].firstChild.removeAttribute("aria-current");
    n=i;const clip=chapters[i];
    list.children[i].firstChild.setAttribute("aria-current","true");
    fallback.hidden=true;
    direct.href=clip.file;
    for(const track of player.querySelectorAll("track"))track.remove();
    if(clip.captions){
      const track=document.createElement("track");
      Object.assign(track,{kind:"captions",label:"Français",srclang:"fr",src:clip.captions});
      player.append(track);
    }
    player.src=clip.file;
    status.textContent=`${i+1}/${chapters.length} · ${clip.title}`;
    if(auto)player.play().catch(err=>{
      if(n===i && err.name!=="AbortError"){
        fallback.hidden=false;
        if(!player.error)status.textContent += " · Lecture automatique indisponible : utilise le bouton Lecture.";
      }
    });
  }
  for(const [i,c] of chapters.entries()){const li=document.createElement("li"),button=document.createElement("button"),time=document.createElement("b");button.type="button";time.textContent=fmt(c.duration);button.append(time,document.createTextNode(c.title));button.onclick=()=>play(i,true);li.append(button);list.append(li);}
  player.addEventListener("error",()=>{
    if(n>=0){
      status.textContent=`Le chapitre « ${chapters[n].title} » ne se charge pas dans le lecteur.`;
      fallback.hidden=false;
    }
  });
  player.addEventListener("ended",()=>play(n+1,true));play(0,false);
})().catch(()=>{status.textContent="Le sommaire des vidéos n’a pas chargé.";});
