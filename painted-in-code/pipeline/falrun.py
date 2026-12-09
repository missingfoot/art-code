import json,subprocess,sys,os
def call(ep,args,timeout=300):
    r=subprocess.run(['curl','-sS','-m',str(timeout),f'https://fal.run/{ep}','-H','Content-Type: application/json','-d',json.dumps(args)],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except Exception: raise SystemExit(r.stdout[:500]+r.stderr[:300])
def get(url,path): subprocess.run(['curl','-sS','-m','120',url,'-o',path],check=True)
