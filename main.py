import json as j,os,re,glob
W=re.compile(r'\w+').findall
L=lambda s:W(s.lower())
A='yay hug nap safe vent hype alone game'.split()
K='hapsadtiranxangexclonbor'
N=lambda s:[w for w in W(s)if w[0].isupper()]
os.makedirs('/output',511,1)
for q in glob.glob('/input/*.in'):
 a,o,h,s=j.load(open(q)).values()
 c=[x[11:]for x in h if x[0]<'d']
 p=' '.join([a,A[K.find(o[:3])//3],*dict.fromkeys(sum(map(N,[x for x in[x[6:]for x in h if x[0]>'d']if set(L(x))&{w for w in L(s)if w[2:]}]),[]))])
 if c and L(p)==L(c[-1]):p+=' x'
 open('/output/'+q[7:-3]+'.out','w').write(j.dumps({'reply':p,'remember':[*dict.fromkeys(N(s))][:10]}))
