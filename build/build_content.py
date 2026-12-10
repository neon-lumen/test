#!/usr/bin/env python3
"""Baut content.json für die Webseite aus den Archiv-Daten.
Eingabe: build/dump/*.json (Abzüge aus der Archiv-Datenbank, von Claude erstellt).
Fehlen web_*-Abzüge, gilt build/seed.json (Startinhalt).
Bilder: build/dump/avatars/<archiv-id>.* werden nach img/<slug>.jpg verkleinert."""
import json,os,glob
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(B);D=os.path.join(B,"dump")
seed=json.load(open(os.path.join(B,"seed.json")))
def load(n,fb):
    p=os.path.join(D,n+".json")
    return json.load(open(p)) if os.path.exists(p) else fb
chars=load("web_chars",seed["chars"]);locs=load("web_locs",seed["locs"]);rels=load("web_rels",seed["rels"])
st=load("web_settings",seed["settings"]);st={**seed["settings"],**(st if isinstance(st,dict) else st[0])}
pins={p["id"]:p for p in load("city_pins",[])};dists=load("city_districts",[])
W,H=928,1152
def inpoly(p,pts):
    x,y=p["x"],p["y"];ins=False;j=len(pts)-1
    for i in range(len(pts)):
        xi,yi=pts[i];xj,yj=pts[j]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi:ins=not ins
        j=i
    return ins
os.makedirs(os.path.join(R,"img"),exist_ok=True)
out=[]
for c in sorted(chars,key=lambda c:c.get("ord",0)):
    if not c.get("show"):continue
    slug=c.get("slug") or c["id"];img=""
    if not c.get("lock"):
        src=[f for f in glob.glob(os.path.join(D,"avatars",c["id"]+".*"))]
        if src:
            im=Image.open(src[0]).convert("RGB");im=im.resize((420,int(im.height*420/im.width)),Image.LANCZOS)
            im.save(os.path.join(R,"img",slug+".jpg"),"JPEG",quality=82);img="img/"+slug+".jpg"
        elif os.path.exists(os.path.join(R,"img",slug+".jpg")):img="img/"+slug+".jpg"
    p=pins.get(c.get("pin") or "")
    lock=bool(c.get("lock"))
    out.append({"id":slug,"file":c["file"],"name":"▒▒▒▒" if lock else c["name"],"title":c["title"],"tags":"[ENCRYPTED]" if lock else c["tags"],
      "status":c["status"],"c":c["color"],"d":c["dist"],"place":c["place"],"img":img,"lock":lock,"url":c.get("url",""),
      "blurb":c["blurb"],"nano":c["nano"],"x":round(p["x"]/W*100,2) if p else None,"y":round(p["y"]/H*100,2) if p else None,"_aid":c["id"]})
aid={c["_aid"]:c for c in out}
L=[]
for l in locs:
    if not l.get("show"):continue
    p=pins.get(l["id"]);ch=aid.get(l.get("ch",""))
    if not p:continue
    L.append({"name":l["name"],"text":l["text"],"ch":ch["id"] if ch else "","c":ch["c"] if ch else p.get("color","#c9d4ff"),
      "x":round(p["x"]/W*100,2),"y":round(p["y"]/H*100,2),"d":next((d["label"] for d in dists if d["type"]=="bezirk" and inpoly(p,d["pts"])),"")})
REL=[]
for r in sorted(rels,key=lambda r:r.get("ord",0)):
    a=aid.get(r.get("a"));b=aid.get(r.get("b") or "")
    if not a:continue
    REL.append({"a":a["id"],"b":b["id"] if b else "","bName":r.get("bName",""),"line":r.get("line",""),"sub":r.get("sub","")})
DI=[]
for d in dists:
    xs=[p[0] for p in d["pts"]];ys=[p[1] for p in d["pts"]]
    DI.append({"label":d["label"],"type":d["type"],"c":d["color"],"pts":d["pts"],"lx":round(min(xs)/W*100+1,2),"ly":round(min(ys)/H*100+1,2)})
for c in out:c.pop("_aid")
content={"chars":out,"locs":L,"rels":REL,"districts":DI,"map":{"w":W,"h":H},
  "story":{"title":st["storyTitle"],"lead":st["storyLead"]},"links":{"patreon":st.get("patreon",""),"subscribestar":st.get("subscribestar","")},
  "neon":st["neon"],"showDistricts":st.get("showDistricts",True),"showFog":st.get("showFog",True)}
json.dump(content,open(os.path.join(R,"content.json"),"w"),ensure_ascii=False,indent=1)
print("content.json:",len(out),"Figuren,",len(L),"Orte,",len(REL),"Beziehungen,",len(DI),"Bezirke")
