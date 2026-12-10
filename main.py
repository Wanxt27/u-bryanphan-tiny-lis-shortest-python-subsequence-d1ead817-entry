from bisect import*
import os
I=os.listdir('/input')
D=(open('/input/'+I[0])if I else open(0)).read().split()
p=1;O=[]
for _ in range(int(D[0])):
 n=int(D[p]);p+=1;t=[]
 for x in map(int,D[p:p+n]):
  j=bisect_left(t,x);t[j:j+1]=[x]
 p+=n;O+=str(len(t)),
(open('/output/'+I[0][:-2]+'out','w')if I else open(1,'w')).write('\n'.join(O)+'\n')
