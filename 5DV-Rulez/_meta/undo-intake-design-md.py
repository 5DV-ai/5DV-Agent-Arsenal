import json,os,shutil
m=json.load(open(os.path.join(os.path.dirname(__file__),"intake-design-md-manifest.json")))
print("design-md collection at 5DV-Rulez/design-md/ ; ",len(m),"brands. Manual revert if needed.")
