import json as j,os,re,glob
W=re.findall
L=lambda s:W(r'\w+',s.lower())
A='yay hug nap safe vent hype alone game'.split()
K='apadirnxngxconor'
N=lambda s:[w for w in W(r'\w+',s)if w[0].isupper()]
os.makedirs('/output',511,1)
for q in glob.glob('/input/*.in'):
 a,o,h,s=j.load(open(q)).values()
 c=[x[11:]for x in h if x[0]<'d']
 p=' '.join([a,A[K.find(o[1]+o[2])//2],*dict.fromkeys(sum(map(N,[x[6:]for x in h if x[0]>'d'and set(L(x[6:]))&{w for w in L(s)if w[2:]}]),[]))])
 if c and L(p)==L(c[-1]):p+=' x'
 open(f'/output/{q[7:-3]}.out','w').write(j.dumps({'reply':p,'remember':[*dict.fromkeys(N(s))][:10]}))