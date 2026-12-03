import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
def w(s):return W.findall(s)
def n(s):return [x for x in w(s) if x[0].isupper() and x!='I']
for f in sorted(os.listdir('/input')):
 if f.endswith('.in'):
  d=json.load(open('/input/'+f,encoding='utf-8'))
  m={x.lower() for x in w(d['message']) if len(x)>2}
  k=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if m&{x.lower() for x in w(t) if len(x)>2}:
     for x in n(t):
      if x not in k:k.append(x)
  v=M[d['mood']];r=f"{d['name']}, {v}!"+((' '+' '.join(k)) if k else '')+" I'm here with you."
  l=''
  for h in d['history'][::-1]:
   if h[:11]=='companion: ':l=h[11:];break
  if [x.lower() for x in w(r)]==[x.lower() for x in w(l)]:r+=' '+v
  e=[]
  for x in n(d['message']):
   if x not in e:e.append(x)
  os.makedirs('/output',exist_ok=True)
  open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':e},ensure_ascii=False)+'\n')
