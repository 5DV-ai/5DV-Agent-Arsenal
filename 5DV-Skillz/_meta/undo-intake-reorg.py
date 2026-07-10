import json,os,shutil
m=json.load(open(os.path.join(os.path.dirname(__file__),'intake-reorg-manifest.json')))
for x in m:
    if os.path.isdir(x['to']):
        os.makedirs(os.path.dirname(x['from']),exist_ok=True)
        shutil.move(x['to'],x['from'])
print('reverted',len(m))
