"""Extraction reproductible à t=0, 5, 10... ; sortie de travail hors git."""
import argparse,concurrent.futures, json, subprocess, math
from pathlib import Path
from PIL import Image,ImageDraw
def ffprobe(path):
    r=subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)],capture_output=True,check=True)
    data=json.loads(r.stdout)
    v=next(s for s in data["streams"] if s["codec_type"]=="video")
    return float(data["format"]["duration"]),v["width"],v["height"],any(s["codec_type"]=="audio" for s in data["streams"])
def extract(p,t,out):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",str(p),"-frames:v","1","-threads","1","-y",str(out)],capture_output=True)
    if r.returncode or not out.is_file() or not out.stat().st_size:
        raise RuntimeError(f"{p.name} t={t}: {r.stderr.decode(errors='replace')}")
    with Image.open(out) as im:im.load()
def sheet(files,output,width=390):
    rows=math.ceil(len(files)/3); images=[]
    for f in files:
        with Image.open(f) as im:
            h=round(im.height*width/im.width)
            images.append(im.convert("RGB").resize((width,h),Image.Resampling.LANCZOS))
    ht=max(im.height for im in images)+22
    can=Image.new("RGB",(3*width,rows*ht),"white");draw=ImageDraw.Draw(can)
    for i,(f,im) in enumerate(zip(files,images)):
        x=i%3*width;y=i//3*ht;draw.text((x+4,y+3),f"t={int(f.stem):03d}s",fill="black")
        can.paste(im,(x,y+22))
    can.save(output,quality=90)
def main():
    q=argparse.ArgumentParser();q.add_argument("clone",type=Path);q.add_argument("sortie",type=Path);a=q.parse_args()
    docs=a.clone/"docs"; chapters=json.loads((docs/"chapitres.json").read_text())
    a.sortie.mkdir(parents=True,exist_ok=True);results=[]
    for i,ch in enumerate(chapters,1):
        p=docs/ch["file"];d,w,h,audio=ffprobe(p);fdir=a.sortie/f"{i:02}";fdir.mkdir(exist_ok=True)
        ts=list(range(0,math.ceil(d),5));files=[fdir/f"{t:03}.png" for t in ts]
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
            list(executor.map(lambda pair:extract(p,pair[0],pair[1]),zip(ts,files)))
        for j in range(0,len(files),12):sheet(files[j:j+12],a.sortie/f"{i:02}-{j//12+1}.jpg")
        row={"chapitre":i,"titre":ch["title"],"fichier":ch["file"],"duration_json":ch["duration"],"duration_ffprobe":d,"ecart_s":round(d-ch["duration"],4),"width":w,"height":h,"audio":audio,"timestamps_s":ts,"images":len(files),"captions":ch.get("captions")}
        results.append(row);print(i,p.name,d,w,h,"audio",audio,"frames",len(files),flush=True)
    (a.sortie/"mesures.json").write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n")
    print("Total",len(results),sum(r["images"] for r in results))
if __name__=="__main__":main()
