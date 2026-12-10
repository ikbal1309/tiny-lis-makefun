import os,bisect
n=os.listdir('/input')[0]
t,*a=map(int,open('/input/'+n).read().split())
f=open(f'/output/{n[:-2]}out','w');i=0
while t:
 t-=1;d=[]
 for x in a[i+1:][:a[i]]:
  j=bisect.bisect_left(d,x);d[j:j+1]=x,
 i+=a[i]+1;print(len(d),file=f)
