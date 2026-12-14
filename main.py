import sys,glob,bisect as b
g=glob.glob('/input/*.in')
s=(open(g[0]).read() if g else sys.stdin.read()).split()
i=iter(map(int,s));t=next(i);o=[]
for _ in range(t):
 n=next(i);d=[]
 for _ in range(n):
  x=next(i);j=b.bisect_left(d,x)
  if j<len(d):d[j]=x
  else:d.append(x)
 o.append(str(len(d)))
r='\n'.join(o)
if g:open('/output/'+g[0].split('/')[-1][:-3]+'.out','w').write(r)
else:print(r)
