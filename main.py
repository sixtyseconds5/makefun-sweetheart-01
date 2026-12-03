import json,os,re
W=re.compile(r'\w+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f.endswith('.in'):
  c=json.load(open(I+'/'+f));n=c['name'];m=c['message'];h=c['history']
  s={w.lower() for w in W(m)if len(w)>2};r=[]
  for l in h:
   if l[:6]=='user: 'and s&{w.lower() for w in W(l[6:])if len(w)>2}:
    for w in N(l[6:]):
     if w not in r:r.append(w)
  t='oh '+n+', '+M[c['mood']]
  if r:t+=' '+' '.join(r)
  L=[l[11:]for l in h if l[:11]=='companion: ']
  if L and[w.lower()for w in W(t)]==[w.lower()for w in W(L[-1])]:t+=' again'
  R=[];u=''
  for w in N(m):
   if u and len(u)+1+len(w)>100:R.append(u);u=w
   else:u=u+' '+w if u else w
  if u:R.append(u)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':R})+'\n')
