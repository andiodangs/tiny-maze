import sys,os
from collections import deque
def solve(s):
 t=s.split();i=1;o=[]
 for _ in range(int(t[0])):
  R,C=int(t[i]),int(t[i+1]);i+=2;g=t[i:i+R];i+=R
  S=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0]
  d={S:0};q=deque([S]);a=-1
  while q:
   r,c=q.popleft()
   if g[r][c]=='E':a=d[r,c];break
   for x,y in(r+1,c),(r-1,c),(r,c+1),(r,c-1):
    if 0<=x<R and 0<=y<C and g[x][y]!='#'and(x,y)not in d:d[x,y]=d[r,c]+1;q.append((x,y))
  o+=[str(a)]
 return'\n'.join(o)
if os.path.isdir('/input'):
 os.makedirs('/output',exist_ok=True)
 for f in sorted(os.listdir('/input')):
  if f.endswith('.in'):open('/output/'+f[:-3]+'.out','w').write(solve(open('/input/'+f).read())+'\n')
else:print(solve(sys.stdin.read()))
