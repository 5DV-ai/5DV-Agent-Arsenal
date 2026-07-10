import json,os,shutil
m=json.load(open(os.path.join(os.path.dirname(__file__),'rulez-reorg-manifest.json')))
for x in reversed(m):
 if os.path.exists(x['to']):
  os.makedirs(os.path.dirname(x['from']),exist_ok=True)
  shutil.move(x['to'],x['from'])
print('reverted',len(m))
