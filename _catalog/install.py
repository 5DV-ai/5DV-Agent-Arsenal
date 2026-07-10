#!/usr/bin/env python3
"""
5DV Agent Arsenal — uniform component installer.

One tool, every app. Reads _catalog/catalog.json and copies a component (or a whole
occupation bundle) into the target app's convention. Works from your local Arsenal clone.

  # find things
  python _catalog/install.py search react            # search name+description
  python _catalog/install.py search --type agent security

  # install a single component into an app
  python _catalog/install.py add skill:software-engineering/frontend-web/react-patterns \
         --app claude-code --dest .

  # install a whole occupation bundle
  python _catalog/install.py bundle 5DV-Skillz:software-engineering/frontend-web \
         --app claude-code --dest .

Apps & where components land (relative to --dest):
  claude-code : skills -> .claude/skills/<name>/ ; agents -> .claude/agents/<name>.md
  cursor      : rules  -> .cursor/rules/<name>.mdc
  copilot     : rules  -> .github/instructions/<name>.instructions.md
  raw         : copied verbatim, preserving the component's own layout under <dest>/
"""
import os, sys, json, shutil, argparse

HERE=os.path.dirname(os.path.abspath(__file__))
ARSENAL=os.path.dirname(HERE)
CATALOG=os.path.join(HERE,"catalog.json")

def load():
    with open(CATALOG,encoding="utf-8") as f: return json.load(f)["components"]

def dest_for(app, comp, dest):
    t=comp["type"]; name=os.path.basename(comp["path"])
    if app=="claude-code":
        if t in ("skill",): return os.path.join(dest,".claude","skills",name), "dir"
        if t in ("agent","agent-team"): return os.path.join(dest,".claude","agents",name if t=="agent-team" else name), "file" if t=="agent" else "dir"
        return os.path.join(dest,".claude",name), "auto"
    if app=="cursor":
        return os.path.join(dest,".cursor","rules",os.path.splitext(name)[0]+".mdc"), "file"
    if app=="copilot":
        return os.path.join(dest,".github","instructions",os.path.splitext(name)[0]+".instructions.md"), "file"
    return os.path.join(dest,name), "auto"

def place(comp, app, dest):
    src=os.path.join(ARSENAL, comp["path"].replace("/",os.sep))
    target,kind=dest_for(app,comp,dest)
    os.makedirs(os.path.dirname(target),exist_ok=True)
    if os.path.isdir(src):
        if os.path.exists(target): shutil.rmtree(target)
        shutil.copytree(src,target)
    else:
        shutil.copy2(src,target)
    return target

def cmd_search(a):
    comps=load(); q=" ".join(a.query).lower(); hits=[]
    for c in comps:
        if a.type and c["type"]!=a.type: continue
        if q and q not in (c["name"]+" "+(c.get("description") or "")).lower(): continue
        hits.append(c)
    for c in hits[:a.limit]:
        print(f"{c['id']}\n    {c.get('description','')[:100]}")
    print(f"\n{len(hits)} match(es){' (showing '+str(a.limit)+')' if len(hits)>a.limit else ''}")

def cmd_add(a):
    comps={c["id"]:c for c in load()}
    c=comps.get(a.id) or next((x for x in comps.values() if os.path.basename(x["path"])==a.id),None)
    if not c: sys.exit(f"not found: {a.id}")
    print("installed:", place(c,a.app,a.dest))

def cmd_bundle(a):
    comps=load(); bucket,rest=a.bundle.split(":",1); voc,occ=rest.split("/",1)
    items=[c for c in comps if c["bucket"]==bucket and c.get("vocation")==voc and c.get("occupation")==occ]
    if not items: sys.exit(f"empty/unknown bundle: {a.bundle}")
    for c in items: place(c,a.app,a.dest)
    print(f"installed {len(items)} components from {a.bundle} -> {a.dest} ({a.app})")

p=argparse.ArgumentParser(prog="install.py")
sub=p.add_subparsers(required=True)
s=sub.add_parser("search"); s.add_argument("query",nargs="*"); s.add_argument("--type"); s.add_argument("--limit",type=int,default=25); s.set_defaults(f=cmd_search)
s=sub.add_parser("add"); s.add_argument("id"); s.add_argument("--app",default="raw",choices=["claude-code","cursor","copilot","raw"]); s.add_argument("--dest",default="."); s.set_defaults(f=cmd_add)
s=sub.add_parser("bundle"); s.add_argument("bundle"); s.add_argument("--app",default="raw",choices=["claude-code","cursor","copilot","raw"]); s.add_argument("--dest",default="."); s.set_defaults(f=cmd_bundle)
a=p.parse_args(); a.f(a)
