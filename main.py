from os import getenv,listdir
I=getenv('MAKEFUN_INPUT_DIR','/input');O=getenv('MAKEFUN_OUTPUT_DIR','/output')
n=listdir(I)[0];t=open(I+'/'+n).read().split();o=[];k=1
for _ in range(int(t[0])):
 r=int(t[k]);c=int(t[k+1]);k+=2;g=''.join(t[k:k+r]);k+=r;N=r*c
 s=g.find('S');e=g.find('E');v=[-1]*N;v[s]=0;q=[s];h=0
 while h<len(q):
  p=q[h];h+=1
  if p==e:break
  for m in(-1,1,-c,c):
   j=p+m
   if 0<=j<N and g[j]!='#' and v[j]<0 and (m in(-c,c) or p//c==j//c):v[j]=v[p]+1;q+=[j]
 o+=str(v[e]),
open(O+'/'+n[:-2]+'out','w').write('\n'.join(o)+'\n')
