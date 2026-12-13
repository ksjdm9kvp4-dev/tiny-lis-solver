import glob,bisect
p,=glob.glob("/input/*")
a=map(int,open(p).read().split()[1:])
w=open(f"/out{p[3:-2]}out","w").write
for n in a:
 t=[]
 for e in map(next,[a]*n):p=bisect.bisect_left(t,e);t[p:p+1]=e,
 w(f"{len(t)}\n")