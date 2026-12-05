import os,json,re
w=lambda s:re.findall(r'\w+',s)
n=lambda s:[x for x in w(s)if x[0].isupper()]
T='yay happy hug sad nap tired calm anxious vent angry hype excited alone lonely game bored'.split()
I=os.getenv('MAKEFUN_INPUT_DIR')
i=os.listdir(I)[0]
a,b,h,s=json.load(open(I+'/'+i)).values()
json.dump({'reply':' '.join((a,T[T.index(b)-1],*[y for l in [x[6:]for x in h if x[5]<':']if {x for x in w(s.lower())if x[2:]}&{*w(l.lower())}for y in n(l)],b)),'remember':n(s)},open(os.getenv('MAKEFUN_OUTPUT_DIR')+'/'+i[:-2]+'out','w'))