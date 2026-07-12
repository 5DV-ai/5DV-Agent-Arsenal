#!/usr/bin/env python3
"""
5DV Agent Arsenal — marketplace + catalog generator.

Walks the Arsenal tree once and emits:
  _catalog/catalog.json                 universal machine-readable menu (every component)
  _catalog/shards/<bucket>.json         per-bucket slices (smaller fetches)
  _catalog/bundles.json                 occupation groupings for the installer

Re-run after any change to the tree:  python _catalog/build_catalog.py
Deterministic (no timestamps/random) so re-runs produce stable diffs.
"""
import os, re, json, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/5DVai/5DV_Agent_Arsenal"
RAW  = "https://raw.githubusercontent.com/5DVai/5DV_Agent_Arsenal/main"
VOCS = ["ai-engineering","software-engineering","cloud-infrastructure","security-compliance",
        "data-analytics","business-operations","creative-media","productivity-knowledge"]

def rel(p): return os.path.relpath(p, ROOT).replace("\\","/")
def clip(s, n=200): s=" ".join((s or "").split()); return s[:n]

def git_visible_paths():
    """Return tracked and non-ignored untracked files plus their parent directories."""
    try:
        result=subprocess.run(
            ["git","-C",ROOT,"ls-files","--cached","--others","--exclude-standard","-z"],
            check=True, capture_output=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None, None
    files={p.decode("utf-8",errors="surrogateescape").replace("\\","/")
           for p in result.stdout.split(b"\0") if p}
    dirs=set()
    for path in files:
        parts=path.split("/")[:-1]
        for i in range(1,len(parts)+1): dirs.add("/".join(parts[:i]))
    return files,dirs

VISIBLE_FILES,VISIBLE_DIRS=git_visible_paths()

def catalog_visible(path):
    if VISIBLE_FILES is None: return True
    normalized=path.replace("\\","/").rstrip("/")
    return normalized in VISIBLE_FILES or normalized in VISIBLE_DIRS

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
    # Fixed 2026-07-12: this used to hardcode vocation=None/occupation=None for every item even
    # when the bucket has real vocation/occupation subfolders on disk (Commandz/Hookz/MCPz/Promptz
    # all do) - a declared-but-unwired gap between the docs' claim and the actual catalog data.
    for bucket,(typ,exts) in RAW_BUCKETS.items():
        base=os.path.join(ROOT,bucket)
        if not os.path.isdir(base): continue
        for dp,dn,fn in os.walk(base):
            if os.sep+"_meta" in dp: continue
            relpath=os.path.relpath(dp,base)
            parts=[] if relpath=="." else relpath.split(os.sep)
            voc=parts[0] if len(parts)>=1 and parts[0] in VOCS else None
            occ=parts[1] if len(parts)>=2 else None
            for f in sorted(fn):
                if f=="README.md" or not f.endswith(exts): continue
                fp=os.path.join(dp,f)
                add(type=typ, name=re.sub(r"\.[^.]+$","",f), id=f"{typ}:{rel(fp)}",
                    bucket=bucket, vocation=voc, occupation=occ,
                    description=clip(first_prose(fp)) if f.endswith(".md") else "",
                    path=rel(fp), raw=f"{RAW}/{rel(fp)}")

def walk_boilerplate():
    # 2026-07-12: boilerplates folded into 5DV-Misc/boilerplates/ (non-agentic catch-all consolidation).
    base=os.path.join(ROOT,"5DV-Misc","boilerplates")
    if not os.path.isdir(base): return
    for group in sorted(os.listdir(base)):
        gp=os.path.join(base,group)
        if not os.path.isdir(gp): continue
        for proj in sorted(os.listdir(gp)):
            pp=os.path.join(gp,proj)
            if os.path.isdir(pp):
                readme=next((os.path.join(pp,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(pp,x))),"")
                add(type="boilerplate", name=proj, id=f"boilerplate:{group}/{proj}",
                    bucket="5DV-Misc", vocation=None, occupation=group,
                    description=clip(first_prose(readme)) if readme else f"{proj} starter",
                    path=rel(pp), raw=f"{RAW}/{rel(pp)}")

def walk_toolz():
    base=os.path.join(ROOT,"5DV-Toolz")
    for voc in VOCS:
        vp=os.path.join(base,voc)
        if not os.path.isdir(vp): continue
        for occ in sorted(os.listdir(vp)):
            op=os.path.join(vp,occ)
            if not os.path.isdir(op): continue
            for item in sorted(os.listdir(op)):
                ip=os.path.join(op,item)
                if item=="README.md": continue
                if os.path.isdir(ip):
                    readme=next((os.path.join(ip,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(ip,x))),"")
                    add(type="tool-schema", name=item, id=f"tool-schema:{voc}/{occ}/{item}",
                        bucket="5DV-Toolz", vocation=voc, occupation=occ,
                        description=clip(first_prose(readme)) if readme else f"{item} tool contract",
                        path=rel(ip), raw=f"{RAW}/{rel(ip)}")

def walk_workflowz():
    base=os.path.join(ROOT,"5DV-Workflowz")
    for voc in VOCS:
        vp=os.path.join(base,voc)
        if not os.path.isdir(vp): continue
        for occ in sorted(os.listdir(vp)):
            op=os.path.join(vp,occ)
            if not os.path.isdir(op): continue
            for item in sorted(os.listdir(op)):
                ip=os.path.join(op,item)
                if item=="README.md": continue
                if os.path.isdir(ip):
                    readme=next((os.path.join(ip,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(ip,x))),"")
                    add(type="workflow", name=item, id=f"workflow:{voc}/{occ}/{item}",
                        bucket="5DV-Workflowz", vocation=voc, occupation=occ,
                        description=clip(first_prose(readme)) if readme else f"{item} workflow",
                        path=rel(ip), raw=f"{RAW}/{rel(ip)}")

# ---- capability-type buckets (flat-by-subcategory, NOT the vocation/occupation tree) ----
# These 5 concepts don't map to professional vocations - they map to a capability TYPE
# (e.g. "secret-scanning", "pii-redaction"). See each bucket's own README for the full
# subcategory taxonomy and population guidance.
CAPABILITY_BUCKETS={"5DV-Guardrailz":"guardrail","5DV-Evalz":"eval","5DV-Memoryz":"memory-schema",
                     "5DV-Identityz":"identity-kit","5DV-Circuitz":"circuit-breaker"}
def walk_capability_buckets():
    for bucket,typ in CAPABILITY_BUCKETS.items():
        base=os.path.join(ROOT,bucket)
        if not os.path.isdir(base): continue
        for subcat in sorted(os.listdir(base)):
            sp=os.path.join(base,subcat)
            if subcat=="README.md" or not os.path.isdir(sp): continue
            for item in sorted(os.listdir(sp)):
                ip=os.path.join(sp,item)
                if item=="README.md": continue
                if os.path.isdir(ip):
                    readme=next((os.path.join(ip,x) for x in ("README.md","readme.md") if os.path.isfile(os.path.join(ip,x))),"")
                    add(type=typ, name=item, id=f"{typ}:{subcat}/{item}",
                        bucket=bucket, vocation=None, occupation=subcat,
                        description=clip(first_prose(readme)) if readme else f"{item} ({typ})",
                        path=rel(ip), raw=f"{RAW}/{rel(ip)}")
                elif ip.endswith((".md",".json",".yaml",".yml",".py",".js",".ts")):
                    add(type=typ, name=re.sub(r"\.[^.]+$","",item), id=f"{typ}:{subcat}/{item}",
                        bucket=bucket, vocation=None, occupation=subcat,
                        description=clip(first_prose(ip)) if ip.endswith(".md") else "",
                        path=rel(ip), raw=f"{RAW}/{rel(ip)}")

def walk_misc():
    # Top-level items in 5DV-Misc that aren't the boilerplates subfolder (its own walker) or README.
    # These are standalone runnable tools/apps/libraries — non-agentic by definition of this bucket.
    base=os.path.join(ROOT,"5DV-Misc")
    if not os.path.isdir(base): return
    skip={"README.md","boilerplates"}
    for item in sorted(os.listdir(base)):
        if item in skip: continue
        ip=os.path.join(base,item)
        if not os.path.isdir(ip): continue
        readme=next((os.path.join(ip,x) for x in ("README.md","readme.md","_ORIGIN_README.md") if os.path.isfile(os.path.join(ip,x))),"")
        add(type="misc", name=item, id=f"misc:{item}",
            bucket="5DV-Misc", vocation=None, occupation=None,
            description=clip(first_prose(readme)) if readme else f"{item} (misc, non-agentic)",
            path=rel(ip), raw=f"{RAW}/{rel(ip)}")

for fn in (walk_skillz, walk_agentz, walk_rulez, walk_raw, walk_boilerplate, walk_misc, walk_toolz, walk_workflowz, walk_capability_buckets):
    fn()

components[:]=[component for component in components if catalog_visible(component["path"])]
components.sort(key=lambda c:(c["type"], c.get("vocation") or "", c.get("occupation") or "", c["name"].lower()))

# ---- quality grades (produced by _catalog/grade_components.py; stamped onto entries) ----
grades_path=os.path.join(ROOT,"_catalog","grades.json")
if os.path.isfile(grades_path):
    grade_map=json.load(open(grades_path,encoding="utf-8")).get("grades",{})
    for c in components:
        g=grade_map.get(c["id"])
        if g: c["grade"]={"letter":g["letter"],"score":g["score"],"band":g["band"]}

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

# ---- bundle index: occupation groupings (data only, NOT scattered plugin manifests) ----
# Our "marketplace" is this single index + catalog.json. No plugin.json/marketplace.json is
# written into the tree — that scattered-manifest pattern is exactly the "collection of
# collections" tangle we are removing. Apps install via _catalog/install.py or the raw URLs.
bundles={}
for c in components:
    if c["vocation"]:
        key=f"{c['bucket']}:{c['vocation']}/{c['occupation']}"
        b=bundles.setdefault(key,{"bucket":c["bucket"],"vocation":c["vocation"],
                                   "occupation":c["occupation"],"count":0,"ids":[]})
        b["count"]+=1; b["ids"].append(c["id"])
json.dump({"schema":"5dv-bundles/1","raw_base":RAW,"total_bundles":len(bundles),
           "bundles":[bundles[k] for k in sorted(bundles)]},
          open(os.path.join(ROOT,"_catalog","bundles.json"),"w",encoding="utf-8"),indent=1,ensure_ascii=False)

print(f"catalog: {len(components)} components")
print("by type:", dict(by_type))
print("by bucket:", dict(by_bucket))
print(f"bundles (occupation groupings): {len(bundles)}")
