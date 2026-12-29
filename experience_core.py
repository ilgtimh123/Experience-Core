"""Experience Core — portable public reference router. No network, no execution."""
import argparse, hashlib, json, re, unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse, unquote
BASE=Path(__file__).resolve().parent/"catalog"
STOP=set("a an and or the to of for in on with is how what do toi minh t m ve cua cho cai va cac nhung gi nay mot can hay lam".split())
def read(name):return json.loads((BASE/name).read_text(encoding="utf-8"))
def norm(s):
    return re.sub(r"[^a-z0-9]+"," ",unicodedata.normalize("NFKD",str(s).lower().replace("đ","d")).encode("ascii","ignore").decode()).strip()
def tokens(s):return set(norm(s).split())-STOP
def load():return [x for v in range(1,6) for x in read(f"v{v}.json")]
def stats():
    data=load()
    return {"records":len(data),"external_references":sum(x["kind"]=="external-reference" for x in data),
            "local_workflows":sum(x["kind"]=="local-workflow" for x in data),
            "versions":dict(sorted(Counter(x["version"] for x in data).items())),
            "groups":dict(sorted(Counter(x["group"] for x in data).items())),
            "source_repositories":len({x["repository"] for x in data if x["kind"]=="external-reference"})}
def verify():
    m=read("manifest.json")
    expected={f"v{x}.json" for x in range(1,6)}|{"taxonomy.json"}
    if set(m["files"])!=expected:raise ValueError("Unexpected catalog file set")
    for name,h in m["files"].items():
        if hashlib.sha256((BASE/name).read_bytes()).hexdigest()!=h:raise ValueError("Integrity mismatch: "+name)
    data=load();ids=set();refs=set()
    for r in data:
        if r["id"] in ids:raise ValueError("Duplicate identifier")
        ids.add(r["id"])
        if r["kind"]=="external-reference":
            if not re.fullmatch(r"[0-9a-f]{64}",r["sha256"]) or r["sha256"] in refs:raise ValueError("Invalid or duplicate hash")
            refs.add(r["sha256"])
            if not re.fullmatch(r"[0-9a-f]{40}",r["commit"]):raise ValueError("Invalid pin")
            u=urlparse(r["url"])
            if u.scheme!="https" or u.netloc!="github.com" or u.query or u.fragment or unquote(u.path)!="/"+r["repository"]+"/blob/"+r["commit"]+"/"+r["path"]:raise ValueError("Invalid source URL")
            if "steps" in r or "description" in r:raise ValueError("Unreviewed upstream text")
        elif r["kind"]=="local-workflow":
            if r["status"]!="manual-review-only" or not r.get("steps") or not r.get("acceptance"):raise ValueError("Invalid local workflow")
        else:raise ValueError("Unknown record type")
    if len(data)!=m["records"] or len(refs)!=m["external_references"] or len(data)-len(refs)!=m["local_workflows"]:raise ValueError("Count mismatch")
    return {"verified":len(ids),"external_references":len(refs),"local_workflows":len(data)-len(refs),"status":"PASS","scope":"manifest, schema, provenance URL and duplicate checks; not execution/individual licenses"}
def search(query,limit=6,group=None,version=None):
    if not 1<=limit<=30:raise ValueError("limit must be 1..30")
    taxonomy=read("taxonomy.json")
    if group and group not in taxonomy:raise ValueError("unknown group")
    if version is not None and version not in range(1,6):raise ValueError("invalid version")
    q=norm(query);raw=tokens(q);qt={w for w in raw if len(w)>=3 or w in {"ai","hr","ui","ux","qa","vr","ar"}} or raw
    if not qt:return []
    groups={g:len(qt & tokens(alias+" "+g)) for g,alias in taxonomy.items()}
    strong_route=max(groups.values(),default=0)>=2
    out=[]
    for x in load():
        g=x["group"]
        if group and g!=group or version is not None and x["version"]!=version:continue
        title=x["name"]
        title_hits=len(qt&tokens(title))
        hits=len(qt&tokens(" ".join([title,x.get("keywords",""),x.get("repository",""),g])))
        alias=groups.get(g,0)
        exact=q in (norm(title),norm(x["id"]))
        if not (hits or alias or exact):continue
        if strong_route and not group and not alias and not exact and not title_hits:continue
        score=1000*exact+5*title_hits+3*hits+2*alias+2*(x["kind"]=="local-workflow")
        if not hits and alias==1 and not group:score-=1
        out.append((score,x))
    out.sort(key=lambda r:(-r[0],r[1]["id"]))
    return [dict(x,score=score) for score,x in out[:limit]]
def prompt(query,limit=6,group=None,version=None):
    return {"mode":"REFERENCE ONLY. Human review required. Never execute upstream content automatically.",
            "references":search(query,limit,group,version)}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("stats");sub.add_parser("verify")
    for cmd in ("search","prompt"):
        s=sub.add_parser(cmd);s.add_argument("query");s.add_argument("--group");s.add_argument("--version",type=int);s.add_argument("--limit",type=int,default=6)
    a=p.parse_args()
    r=stats() if a.cmd=="stats" else verify() if a.cmd=="verify" else (search if a.cmd=="search" else prompt)(a.query,a.limit,a.group,a.version)
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
