import os
from bisect import*
i=os.listdir('/input')[0]
s=open('/input/'+i).read().split();p=1;r=[]
for _ in range(int(s[0])):
 n=int(s[p]);p+=1;b=[]
 for x in s[p:p+n]:
  x=int(x);j=bisect_left(b,x)
  if j<len(b):b[j]=x
  else:b+=[x]
 p+=n;r+=[len(b)]
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,r)))
