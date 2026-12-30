"""Boîtes de Leitner. Aucune API ; l'état personnel reste local."""
import argparse
from datetime import date,timedelta
import json
from pathlib import Path
import random

INTERVALLES=(1,3,7,14,30)
def charger(path,ids,jour):
    etat=json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if not isinstance(etat,dict):
        raise ValueError("état JSON non objet")
    for k,v in etat.items():
        if type(v.get("boite")) is not int or not 1<=v["boite"]<=5:
            raise ValueError("boîte invalide : "+k)
        date.fromisoformat(v["due"])
    for k in ids:
        etat.setdefault(k,{"boite":1,"due":jour.isoformat()})
    return etat
def dues(etat,ids,jour):
    return sorted((k for k in ids if etat[k]["due"]<=jour.isoformat()),key=lambda k:(etat[k]["due"],k))
def noter(etat,k,bon,jour):
    v=etat[k]
    v["boite"]=min(5,v["boite"]+1) if bon else 1
    v["due"]=(jour+timedelta(days=INTERVALLES[v["boite"]-1])).isoformat()
def sauver(path,etat):
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(etat,ensure_ascii=False,indent=2)+"\n",encoding="utf-8");tmp.replace(path)
def simulation(ndays=60,n=60,seed=30):
    start=date(2027,1,1); ids=[f"Q{i:02}" for i in range(1,n+1)]
    etat={k:{"boite":1,"due":start.isoformat()} for k in ids}
    rng=random.Random(seed); out=[]; tirages=[]
    for i in range(ndays):
        jour=start+timedelta(days=i); ds=dues(etat,ids,jour)
        for k in ds[:10]:
            if not tirages:
                tirages=[True]*7+[False]*3; rng.shuffle(tirages)
            noter(etat,k,tirages.pop(),jour)
        out.append((i+1,len(ds),min(10,len(ds)),max(0,len(ds)-10)))
    return out
def main():
    p=argparse.ArgumentParser()
    basedir=Path(__file__).resolve().parents[1]
    p.add_argument("--coffre",type=Path,default=basedir/"coffre")
    p.add_argument("--etat",type=Path,default=basedir/"revision.json")
    p.add_argument("--simuler",action="store_true")
    args=p.parse_args()
    if args.simuler:
        print("jour,due,traite,retard");print("\n".join(",".join(map(str,row)) for row in simulation()));return
    notes=sorted((args.coffre/"questions").glob("Q*.md"));ids=[n.stem for n in notes]
    if not ids:raise SystemExit("Pas de questions.")
    jour=date.today(); etat=charger(args.etat,ids,jour); ds=dues(etat,ids,jour)
    print(f"{len(ds)} dues ; au plus 10 aujourd’hui ; {max(0,len(ds)-10)} reportées.")
    for k in ds[:10]:
        texte=(args.coffre/"questions"/(k+".md")).read_text(encoding="utf-8").split("> [!question]-",1)
        if len(texte)!=2:raise ValueError("Réponse repliable absente "+k)
        question=texte[0].split("---\n",2)[-1].strip()
        print("\n"+question)
        input("Réponds à voix haute ou sur papier ; Entrée pour révéler.")
        print(texte[1].split("\n\n",1)[0])
        while True:
            x=input("Correct sans aide ? [o/n] ").strip().lower()
            if x in ("o","n"):break
        noter(etat,k,x=="o",jour);sauver(args.etat,etat)
    sauver(args.etat,etat)
if __name__=="__main__":
    main()
