import numpy as np
x=np.array([[int(b)*2-1 for b in f'{int(x,8):015b}'] for x in ('52345','34242','52764')]).reshape(3,3,5).transpose(1,0,2).reshape(3,-1)
w=np.zeros_like(x)
for j in range(12):
 er=0
 for i in range(3):
  for h in range(16 if j==11 else 1):
   a=x[i].copy()
   if h:a[h-1]*=-1
   q=(w@a).argmax()
   if q!=i:
    er+=1
    if j<11:w[i]+=a;w[q]-=a
 print(j+1,er)
print(x,w,w@x.T)
from pathlib import Path
lines=[s for s in Path(__file__).with_name('output.txt').read_text().splitlines() if s.startswith(' SСОRЕ')]
assert len(lines)==48
for s in lines:
 l,h,q,*v=map(int,s.split()[1:])
 a=x[l-1].copy()
 if h>1:a[h-2]*=-1
 assert (w@a==v).all() and q==l,(s,w@a)
print('48 predictions and scores confirmed')
