import json,os,re,glob
W=re.compile(r'\w+').findall
L=lambda s:[w.lower()for w in W(s)]
A='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
N=lambda s:[w for w in W(s)if w[0].isupper()]
os.makedirs('/output',511,1)
for q in glob.glob('/input/*.in'):
 d=json.load(open(q))
 a,o,h,s=d.values()
 m={w for w in L(s)if w[2:]}
 u=[x[6:]for x in h if x[0]>'d']
 c=[x[11:]for x in h if x[0]<'d']
 b=[x for x in u if set(L(x))&m]
 r=[*dict.fromkeys(sum(map(N,b),[]))]
 p=' '.join([a,A[A.index(o)+1],*r])
 if c and L(p)==L(c[-1]):p+=' x'
 e=[*dict.fromkeys(N(s))][:10]
 open('/output/'+q[7:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e}))
