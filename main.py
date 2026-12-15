import sys,os
from glob import glob
f=glob('/input/*.in')
t=iter(open(f[0]).read().split()if f else sys.stdin.read().split())
a=[]
for _ in range(int(next(t))):
 R,C=int(next(t)),int(next(t));W=C+2
 g='#'*W+''.join('#'+next(t)+'#'for _ in range(R))+'#'*W
 s=g.index('S');d={s:0};q=[s];v=-1
 for p in q:
  if g[p]=='E':v=d[p];break
  for x in(p+1,p-1,p+W,p-W):
   if g[x]!='#'and x not in d:d[x]=d[p]+1;q+=[x]
 a+=[str(v)]
r='\n'.join(a)
if f:
 os.makedirs('/output',exist_ok=1)
 open('/output/'+f[0].split('/')[-1][:-3]+'.out','w').write(r)
else:print(r)
