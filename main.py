import glob,bisect
[p]=glob.glob('/input/*');f=open(p);next(f);w=open('/output/'+p[7:-2]+'out','w')
for _ in f:
 t=[]
 for x in map(int,next(f).split()):j=bisect.bisect(t,x-1);t[j:j+1]=[x]
 w.write(f'{len(t)}\n')