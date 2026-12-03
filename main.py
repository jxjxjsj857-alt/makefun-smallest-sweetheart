import json,os,re
W=re.compile(r'\w+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def w(s):return W.findall(s)
def n(s):return [x for x in w(s)if x[0].isupper()and x!='I']
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  d=json.load(open('/input/'+f,encoding='u8'))
  g=d['message'];H=d['history']
  m={x.lower()for x in w(g)if x[2:]}
  k=[]
  for h in H:
   if h[0]=='u':
    t=h[6:]
    if m&{x.lower()for x in w(t)if x[2:]}:
     for x in n(t):
      if x not in k:k.append(x)
  v=M[d['mood']];r=f"{d['name']}, {v}! "+' '.join(k)+" I'm here with you."
  l=next((h[11:]for h in H[::-1]if h[0]=='c'),'')
  if[x.lower()for x in w(r)]==[x.lower()for x in w(l)]:r+=' '+v
  e=list(dict.fromkeys(n(g)))
  os.makedirs('/output',exist_ok=True)
  open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
