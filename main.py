import json,os,re
W=re.compile(r'\w+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]=='.in':
  c=json.load(open(I+'/'+f));n=c['name'];m=c['message'];h=c['history']
  s={w.lower() for w in W(m)if len(w)>2};r=[]
  for l in h:
   if l[:6]=='user: 'and s&{w.lower() for w in W(l[6:])if len(w)>2}:
    for w in N(l[6:]):
     if w not in r:r.append(w)
  t=n+', '+M[c['mood']]
  if r:t+=' '+' '.join(r)
  L=[l[11:]for l in h if l[:11]=='companion: ']
  if L and[w.lower()for w in W(t)]==[w.lower()for w in W(L[-1])]:t+=' again'
  R=[]
  for w in N(m):
   if R and len(R[-1])+1+len(w)<101:R[-1]+=' '+w
   else:R.append(w)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':R})+'\n')
