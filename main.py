import json, os, re
W = re.compile(r'[^\W_]+').findall
M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe', 'angry': 'vent', 'excited': 'thrilling', 'lonely': 'company', 'bored': 'game'}


def N(s):
    return [w for w in W(s) if w != 'I' and w[0].isupper()]


os.makedirs('/output', exist_ok=True)
for f in os.listdir('/input'):
    if not f.endswith('.in'):
        continue
    d = json.load(open('/input/' + f))
    m = {w.lower() for w in W(d['message']) if len(w) > 2}
    u = [h[6:] for h in d['history'] if h[:6] == 'user: ']
    c = [h[11:] for h in d['history'] if h[:11] == 'companion: ']
    b = [l for l in u if any(len(w) > 2 and w.lower() in m for w in W(l))]
    r = []
    for l in b:
        for n in N(l):
            if n not in r and n not in W(d['name']):
                r.append(n)
    p = d['name'] + ', ' + M[d['mood']] + '!'
    if r:
        p += ' I remember ' + ', '.join(r[:-1]) + (' and ' if len(r) > 1 else '') + r[-1] + '.'
    p += ' I am here for you.'
    if c and [w.lower() for w in W(p)] == [w.lower() for w in W(c[-1])]:
        p += ' truly'
    e = []
    for n in N(d['message']):
        if n not in e:
            e.append(n)
    open('/output/' + f[:-3] + '.out', 'w').write(json.dumps({'reply': p, 'remember': e[:10]}) + '\n')
