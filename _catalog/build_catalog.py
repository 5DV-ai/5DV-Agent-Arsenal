#!/usr/bin/env python3
"""
5DV Agent Arsenal — marketplace + catalog generator.

Walks the Arsenal tree once and emits:
  _catalog/catalog.json                 universal machine-readable menu (every component)
  _catalog/shards/<bucket>.json         per-bucket slices (smaller fetches)
  .claude-plugin/marketplace.json       native Claude Code plugin marketplace (occupation bundles)
  <bucket>/<voc>/<occ>/.claude-plugin/plugin.json   makes each occupation an installable plugin

Re-run after any change to the tree:  python _catalog/build_catalog.py
Deterministic (no timestamps/random) so re-runs produce stable diffs.
"""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/5DVai/5DV_Agent_Arsenal"
RAW  = "https://raw.githubusercontent.com/5DVai/5DV_Agent_Arsenal/main"
VOCS = ["ai-engineering","software-engineering","cloud-infrastructure","security-compliance",
        "data-analytics","business-operations","creative-media","productivity-knowledge"]

def rel(p): return os.path.relpath(p, ROOT).replace("\\","/")
def clip(s, n=200): s=" ".join((s or "").split()); return s[:n]

def frontmatter(path):
    try: t=open(path, encoding="utf-8", errors="ignore").read()
    except: return "", ""
    m=re.search(r"^---\s*\n(.*?)\n---", t, re.S)
    blk=m.group(1) if m else t[:600]
    nm=re.search(r"^name:\s*(.+)$", blk, re.M)
    dm=re.search(r"^description:\s*(.+)$", blk, re.M)
    return (nm.group(1).strip().strip('"\'') if nm else ""), (dm.group(1).strip().strip('"\'') if dm else "")

def first_prose(path):
    try:
        for l in open(path, encoding="utf-8", errors="ignore"):
            s=l.strip()
            if s.startswith("#"): return s.lstrip("# ")
            if s and not s.startswith("---"): return s
    except: pass
    return ""

components=[]
def add(**k): components.append(k)

# ---- organized buckets (Vocation/Occupation/Job) ----
def walk_skillz():
    base=os.path.join(ROOT,"5DV-Skillz")
    for voc in VOCS:
        vp=os.path.join(base,voc)
        if not os.path.isdir(vp): continue
        for occ in sorted(os.listdir(vp)):
            op=os.path.join(vp,occ)
            if not os.path.isdir(op): continue
            for skill in sorted(os.listdir(op)):
                sp=os.path.join(op,skill)
                sm=os.path.join(sp,"SKILL.md")
                if os.path.isfile(sm):
                    nm,desc=frontmatter(sm)
                    add(type="skill", name=nm or skill, id=f"skill:{voc}/{occ}/{skill}",
                        bucket="5DV-Skillz", vocation=voc, occupation=occ,
                        description=clip(desc) or clip(first_prose(sm)),
                        path=rel(sp), raw=f"{RAW}/{rel(sm)}")

def walk_agentz():
    base=os.path.join(ROOT,"5DV-Agentz")
    for voc in VOCS:
        vp=os.path.join(base,voc)
        if not os.path.isdir(vp): continue
        for occ in sorted(os.listdir(vp)):
            op=os.path.join(vp,occ)
            if not os.path.isdir(op): continue
            for f in sorted(os.listdir(op)):
                fp=os.path.join(op,f)
                if os.path.isfile(fp) and f.endswith(".md") and f!="README.md":
                    nm,desc=frontmatter(fp)
                    add(type="agent", name=nm or f[:-3], id=f"agent:{voc}/{occ}/{f[:-3]}",
                        bucket="5DV-Agentz", vocation=voc, occupation=occ,
                        description=clip(desc), path=rel(fp), raw=f"{RAW}/{rel(fp)}")
                elif os.path.isdir(fp):  # multi-agent team folder = one job
                    add(type="agent-team", name=f, id=f"agent-team:{voc}/{occ}/{f}",
                        bucket="5DV-Agentz", vocation=voc, occupation=occ,
                        description=clip(first_prose(os.path.join(fp,"README.md"))),
                        path=rel(fp), raw=f"{RAW}/{rel(fp)}")

def walk_rulez():
    base=os.path.join(ROOT,"5DV-Rulez")
    for voc in VOCS:
        vp=os.path.join(base,voc)
        if not os.path.isdir(vp): continue
        for occ in sorted(os.listdir(vp)):
            op=os.path.join(vp,occ)
            if not os.path.isdir(op): continue
            for leaf in sorted(os.listdir(op)):
                lp=os.path.join(op,leaf)
                if os.path.isfile(lp):
                    add(type="rule", name=re.sub(r"\.(instructions\.md|mdc|md)$","",leaf),
                        id=f"rule:{voc}/{occ}/{leaf}", bucket="5DV-Rulez", vocation=voc, occupation=occ,
                        description=clip(first_prose(lp)), path=rel(lp), raw=f"{RAW}/{rel(lp)}")
                elif os.path.isdir(lp):  # book distillation / collection = one job
                    readme=next((os.path.join(lp,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(lp,x))),"")
                    add(type="rule-collection", name=leaf, id=f"rule:{voc}/{occ}/{leaf}",
                        bucket="5DV-Rulez", vocation=voc, occupation=occ,
                        description=clip(first_prose(readme)) if readme else f"{leaf} rule collection",
                        path=rel(lp), raw=f"{RAW}/{rel(lp)}")

# ---- raw buckets (flat, provenance folders) ----
RAW_BUCKETS={"5DV-Commandz":("command",(".md",".toml")),
             "5DV-Hookz":("hook",(".js",".py",".sh",".md")),
             "5DV-MCPz":("mcp",(".json",".md",".js",".ts")),
             "5DV-Promptz":("prompt",(".md",".txt"))}
def walk_raw():
    for bucket,(typ,exts) in RAW_BUCKETS.items():
        base=os.path.join(ROOT,bucket)
        if not os.path.isdir(base): continue
        for dp,dn,fn in os.walk(base):
            if os.sep+"_meta" in dp: continue
            for f in sorted(fn):
                if f=="README.md" or not f.endswith(exts): continue
                fp=os.path.join(dp,f)
                add(type=typ, name=re.sub(r"\.[^.]+$","",f), id=f"{typ}:{rel(fp)}",
                    bucket=bucket, vocation=None, occupation=None,
                    description=clip(first_prose(fp)) if f.endswith(".md") else "",
                    path=rel(fp), raw=f"{RAW}/{rel(fp)}")

def walk_boilerplate():
    base=os.path.join(ROOT,"5DV-Boilerplatez")
    if not os.path.isdir(base): return
    for group in sorted(os.listdir(base)):
        gp=os.path.join(base,group)
        if not os.path.isdir(gp): continue
        for proj in sorted(os.listdir(gp)):
            pp=os.path.join(gp,proj)
            if os.path.isdir(pp):
                readme=next((os.path.join(pp,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(pp,x))),"")
                add(type="boilerplate", name=proj, id=f"boilerplate:{group}/{proj}",
                    bucket="5DV-Boilerplatez", vocation=None, occupation=group,
                    description=clip(first_prose(readme)) if readme else f"{proj} starter",
                    path=rel(pp), raw=f"{RAW}/{rel(pp)}")

for fn in (walk_skillz, walk_agentz, walk_rulez, walk_raw, walk_boilerplate):
    fn()

components.sort(key=lambda c:(c["type"], c.get("vocation") or "", c.get("occupation") or "", c["name"].lower()))

# ---- counts ----
from collections import Counter
by_type=Counter(c["type"] for c in components)
by_bucket=Counter(c["bucket"] for c in components)

catalog={"arsenal":"5DV Agent Arsenal","repo":REPO,"raw_base":RAW,
         "schema":"5dv-catalog/1","total":len(components),
         "by_type":dict(by_type),"by_bucket":dict(by_bucket),
         "components":components}

os.makedirs(os.path.join(ROOT,"_catalog","shards"),exist_ok=True)
json.dump(catalog,open(os.path.join(ROOT,"_catalog","catalog.json"),"w",encoding="utf-8"),indent=1,ensure_ascii=False)
for bucket in by_bucket:
    shard=[c for c in components if c["bucket"]==bucket]
    json.dump({"bucket":bucket,"total":len(shard),"raw_base":RAW,"components":shard},
              open(os.path.join(ROOT,"_catalog","shards",bucket+".json"),"w",encoding="utf-8"),indent=1,ensure_ascii=False)

# ---- Claude Code marketplace: one plugin per (organized bucket, occupation) ----
PLUG={"5DV-Skillz":("skill","skills"),"5DV-Agentz":("agent","agents"),"5DV-Rulez":("rule","rules")}
plugins=[]
occ_index={}
for c in components:
    if c["bucket"] in PLUG and c["vocation"]:
        occ_index.setdefault((c["bucket"],c["vocation"],c["occupation"]),[]).append(c)
for (bucket,voc,occ),items in sorted(occ_index.items()):
    kind,field=PLUG[bucket]
    slug=f"5dv-{kind}z-{occ}".replace("--","-")
    src=f"./{bucket}/{voc}/{occ}"
    plug={"name":slug,"source":src,
          "description":clip(f"{len(items)} {occ.replace('-',' ')} {kind}s ({voc.replace('-',' ')})",180),
          "category":voc,"keywords":sorted({occ, voc.split('-')[0]})}
    plugins.append(plug)
    # write plugin.json into the occupation dir so it is a valid installable plugin
    pdir=os.path.join(ROOT,bucket,voc,occ,".claude-plugin")
    os.makedirs(pdir,exist_ok=True)
    entries=[os.path.basename(i["path"]) for i in items]
    pj={"name":slug,"version":"1.0.0",
        "description":plug["description"], field:sorted(entries)}
    json.dump(pj,open(os.path.join(pdir,"plugin.json"),"w",encoding="utf-8"),indent=1,ensure_ascii=False)

marketplace={"name":"5dv-agent-arsenal",
             "owner":{"name":"5DV","url":REPO},
             "metadata":{"version":"1.0.0",
                "description":f"5DV Agent Arsenal — {len(components)} agent components (skills, agents, rules) as installable occupation bundles"},
             "plugins":plugins}
os.makedirs(os.path.join(ROOT,".claude-plugin"),exist_ok=True)
json.dump(marketplace,open(os.path.join(ROOT,".claude-plugin","marketplace.json"),"w",encoding="utf-8"),indent=1,ensure_ascii=False)

print(f"catalog: {len(components)} components")
print("by type:", dict(by_type))
print("by bucket:", dict(by_bucket))
print(f"marketplace: {len(plugins)} occupation-bundle plugins")
