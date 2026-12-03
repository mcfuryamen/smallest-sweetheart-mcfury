import json,os,re
w=lambda s:re.findall(r'\w+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
T='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
I=os.getenv('MAKEFUN_INPUT_DIR')
O=os.getenv('MAKEFUN_OUTPUT_DIR')
i=os.listdir(I)[0]
a,b,h,s=json.load(open(I+'/'+i)).values()
u=[x[6:]for x in h if x[5]<'a']
g={x.lower()for x in w(s)if x[2:]}
r=[y for l in u if {*map(str.lower,w(l))}&g for y in n(l)]
p=' '.join((a,T[T.index(b)+1],*r,'a'))
R=n(s)
json.dump({'reply':p,'remember':R},open(O+'/'+i[:-3]+'.out','w'))
