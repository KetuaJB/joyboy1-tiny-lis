import bisect,glob
f=glob.glob('/i*/*')[0];o=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=o)