import json,hashlib,urllib.parse,urllib.request,time,os,re
from concurrent.futures import ThreadPoolExecutor
C=json.load(open('../data/commons_dateien.json'));os.makedirs('im',exist_ok=True)
A=[t for t in C['Casanatense 459'] if t.startswith('File:')];B=[t for t in C['BL Sloane 4016'] if t.startswith('File:')]
T=[t for k in('BL Sloane 4016','Casanatense 459') for t in C[k] if t.startswith('File:') and '(' not in t]
def g(t):
    f=t[5:].replace(' ','_');o='im/'+re.sub(r'[^\w.]','',f)
    if os.path.exists(o):return
    h=hashlib.md5(f.encode()).hexdigest();q=urllib.parse.quote(f)
    for k in range(25):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}',headers={'User-Agent':'herbal-compare/1.0 (research script)'}),timeout=40).read()
            open(o,'wb').write(b);time.sleep(1.5);return
        except urllib.error.HTTPError as e:
            if e.code in(429,503):time.sleep(int(e.headers.get('retry-after') or 5)+1);continue
            print(t,e.code,flush=True);return
        except Exception as e:time.sleep(3)
    print(t,'aufgegeben',flush=True)
with ThreadPoolExecutor(1) as x:list(x.map(g,T))
print('fertig',len(os.listdir('im')))
