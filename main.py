import json,os,re
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f))
W=lambda s:re.findall(r'\w+',s)
N=lambda w:w[0].isupper()
M={'hp':'yay','sd':'hug','tr':'nap','ax':'calm','ag':'vent','ec':'hype','ln':'alone','br':'game'}
g=W(c['message'])
m={w.lower() for w in g if len(w)>=3}
R=[]
for h in c['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if any(len(w)>=3 and w.lower() in m for w in W(t)):
   R+=[w for w in W(t)if N(w)]
r=' '.join([c['name']+',',M[c['mood'][0]+c['mood'][2]]]+R+['yes'])
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[w for w in g if N(w)]})+'\n')
