import json,os,re
W=re.compile(r'[^\W_]+').findall
L=lambda s:[w.lower()for w in W(s)]
A='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
os.makedirs('/output',511,1)
for f in os.listdir('/input'):
 if f[-3:]!='.in':continue
 d=json.load(open('/input/'+f))
 a,o,h,s=d.values()
 m={w for w in L(s)if len(w)>2}
 u=[x[6:]for x in h if x[:6]=='user: ']
 c=[x[11:]for x in h if x[:11]=='companion: ']
 b=[x for x in u if set(L(x))&m]
 r=list(dict.fromkeys(n for x in b for n in N(x)if n not in W(a)))
 p=a+' '+A[A.index(o)+1]
 if r:p+=' '+' '.join(r)
 if c and L(p)==L(c[-1]):p+=' truly'
 e=list(dict.fromkeys(N(s)))[:10]
 open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e}))
