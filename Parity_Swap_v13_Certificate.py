"""Exact rational verification of the Parity-Swap v13 bound."""
from fractions import Fraction as F
from math import ceil,floor
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 12000
scale=10**12
# lower bound B = 2 q^3/(t(2-t)^2) * integral s^5 G(s) (1-2(t-s))_+ ds
# prefix of lower s^5G rounded down to denominator scale
A=[0];C=[0]
for j in range(N):
 a,b=F(j,N),F(j+1,N)
 G=2+2*min(a,2*(1-b))+2*(1-b)*min(a,1-b)
 w=floor(scale*a**5*G)
 A.append(A[-1]+w)
 C.append(C[-1]+j*w)
hi=lo=0
for i in range(N):
 a,b=F(i,N),F(i+1,N);u,v=1-a,1-b
 rl,rh=a/(2-a),b/(2-b)
 L=b*u**3*((1+b)*(1+u**4)+2*u*u)/((1+v*v)**2*(1+v*(1-u)+v**3))
 def H(m,x,y):return sum((x**max(j,m-j)*(1-y**min(j,m-j)) for j in range(1,m)),F(0))
 U=sum(max(0,b**4*u**m*H(m,rh,rl)/2-a**3*v**(m+1)*H(m+1,rl,rh)) for m in range(2,12))
 k=max(0,i+1-N//2)
 integ=F((N-2*(i+1))*(A[i]-A[k])+2*(C[i]-C[k]),scale*N*N) if k<=i else F(0)
 B=2*v**3*integ/(b*(2-a)**2)
 hi+=ceil(scale*(L+U));lo+=floor(scale*B)
y=F(3,8);tail=y**12/10*(11/(1-y)+y/(1-y)**2)
loss=F(hi-lo,N*scale)+tail
print(N,hi,lo,loss,float(loss),float(1-2*loss),flush=True)

assert loss < F(397,10000) if N == 12000 else True
