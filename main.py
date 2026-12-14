import sys,bisect as B
from glob import glob
f=glob('/input/*.in')
s=(open(f[0]).read() if f else sys.stdin.read()).split()
q=iter(map(int,s));T=next(q);A=[]
for _ in range(T):
 m=next(q);d=[]
 for _ in range(m):
  v=next(q);j=B.bisect_left(d,v)
  if j<len(d):d[j]=v
  else:d.append(v)
 A.append(str(len(d)))
w='\n'.join(A)
print(w) if not f else open('/output/'+f[0].split('/')[-1][:-3]+'.out','w').write(w)
