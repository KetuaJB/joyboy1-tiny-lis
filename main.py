import glob,bisect as b
f,=glob.glob('/in*/*')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):p=b.bisect(d,x-1);d[p:p+1]=x,
 print(len(d),file=open(f.replace('in','out'),'a'))