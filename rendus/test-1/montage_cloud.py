"""Montage de captures réelles de Chrome cloud avec le son et la cadence du kit.
Aucun accès réseau, aucun contenu de page fabriqué. Utilise le montage audio d'origine.
"""
import ast, io, json, os, subprocess, wave
from pathlib import Path
from PIL import Image,ImageOps
os.chdir(Path(__file__).resolve().parent)
source=ast.parse(Path('tournage.original.py').read_text())
defs=[x for x in source.body if isinstance(x,ast.FunctionDef) and x.name in ('duree','monte')]
assert len(defs)==2
exec(compile(ast.Module(body=defs,type_ignores=[]),'montage-audio-original','exec'))
IPS=25
D=Path('cloud-film')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(IPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','image.mp4'],stdin=subprocess.PIPE)
# Les images originales ne sont ni synthétisées ni étirées. Chaque mouvement de cinq positions a été réellement effectué.
frames=0; last=None; report=[]; notes=[]; cache={}
def pose(n,nb):
 global frames,last
 if nb<=0:return
 if n not in cache:
  with Image.open(D/(n+'.jpg')) as im:
   rgb=ImageOps.contain(im.convert('RGB'),(1920,1080),Image.Resampling.LANCZOS)
   canvas=Image.new('RGB',(1920,1080),(20,23,29))
   canvas.paste(rgb,((1920-rgb.width)//2,(1080-rgb.height)//2))
   b=io.BytesIO();canvas.save(b,'JPEG',quality=94,subsampling=0);cache[n]=b.getvalue()
 for _ in range(nb):p.stdin.write(cache[n])
 frames+=nb;last=n
def hold(s):pose(last,round(s*IPS))
def gesture(prefix,total=.8,after=.48):
 n=round(total*IPS)
 for i in range(1,6):pose(prefix+'-'+str(i),round(i*n/5)-round((i-1)*n/5))
 if after:hold(after)
 notes.append(prefix+' : cinq captures successives du pointeur natif ou du défilement, aucun clic')
titles={
 '1-depot':'GitHub - actions/checkout: Action for checking out a repo · GitHub',
 '2-onglets':'GitHub - actions/checkout: Action for checking out a repo · GitHub',
 '3-robot':'checkout/.github/workflows/test.yml at main · actions/checkout · GitHub',
 '4-pr':'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout',
 '5-controles':'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout',
 '6-lignes':'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout · GitHub',
 '7-passages':'All Workflow Runs · GitHub',
 '8-fin':'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout'}
starts={'1-depot':'1-depot-start','2-onglets':'2-onglets-start','3-robot':'3-robot-start','4-pr':'4-pr-start','5-controles':'5-start','6-lignes':'6-lignes-start','7-passages':'7-start','8-fin':'8-start'}
# Chaque suite reprend les pauses et les gestes d'etapes.json ; les défilements ont été filmés en cinq captures réelles.
ops={
 '1-depot':[('hold',4),('move','1-depot'),('hold',1)],
 '2-onglets':[('move','2-code'),('hold',.8),('move','2-pr'),('hold',.6),('move','2-actions')],
 '3-robot':[('hold',1.8),('move','3-pr'),('hold',1.2),('move','3-push')],
 '4-pr':[('hold',1.5),('move','4-titre'),('hold',3),('move','4-merged')],
 '5-controles':[('scroll','5-scroll'),('move','5-checks')],
 '6-lignes':[('hold',2.6),('move','6-v6'),('hold',1),('move','6-v7')],
 '7-passages':[('hold',1.5),('move','7-run'),('hold',1),('scroll','7-scroll')],
 '8-fin':[('hold',5),('move','8-files')]}
stage_end={}
for cle in ops:
 # .3 s de pré-roll, cadence à 25 ips (8 frames arrondies comme tournage.py).
 voice_a=round(frames/IPS+.3,2)
 pose(starts[cle],round(.3*IPS))
 for op,arg in ops[cle]:
  if op=='hold':hold(arg)
  elif op=='move':gesture(arg)
  else:gesture(arg,.9,0)
 hold(max(0,voice_a+duree(cle)+.45-frames/IPS))
 report.append({'cle':cle,'voix_a':voice_a,'fin':round(frames/IPS,2),'titre':titles[cle]})
 stage_end[cle]=last
 print('Monté',cle,report[-1],flush=True)
hold(.6)
p.stdin.close();assert p.wait()==0
total=round(frames/IPS,2)
# Le journal décrit uniquement les huit étapes réellement capturées et vérifiées.
Path('journal.json').write_text(json.dumps({'etapes':report,'erreurs':[],'gestes':notes,'duree':total,'capture':'captures natives Chrome cloud, pas un enregistrement continu; mouvements réels','images_fin':stage_end},ensure_ascii=False,indent=2))
monte(report,total)
print('Montage terminé',total,'secondes')
