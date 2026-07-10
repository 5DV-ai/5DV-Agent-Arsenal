import json,os,shutil
m=json.load(open(os.path.join(os.path.dirname(__file__),'dev-workflow-sweep-manifest.json')))
for x in m:
 if os.path.exists(x['to']):
  shutil.move(x['to'],x['from'])
print('reverted',len(m))
