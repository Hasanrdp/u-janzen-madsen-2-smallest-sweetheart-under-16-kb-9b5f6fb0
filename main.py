import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=lambda s:re.findall(r'\w+',s)
i=os.listdir('/input')[0]
c=json.load(open('/input/'+i))
w=W(c['message'])
g={x.lower()for x in w if x[2:]}
r=[x for l in c['history']if l[0]=='u'and any(y[2:]and y.lower()in g for y in W(l[6:]))for x in W(l[6:])if x[0].isupper()]
json.dump({'reply':c['name']+' '+M[c['mood']]+(' '+' '.join(r)if r else '')+' ok %d'%len(w),'remember':[x for x in w if x[0].isupper()]},open('/output/'+i[:-3]+'.out','w'))
