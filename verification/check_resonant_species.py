"""Compare exact shifted binomial masses with the two-species normal coefficient."""
from math import lgamma,log,exp,pi,sqrt
import numpy as np
def binomial(n,p):
    return np.array([exp(lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)
                     +i*log(p)+(n-i)*log(1-p)) for i in range(n+1)])
b=np.array([1/3,2/3])
p=b/(1+b)
w=b/np.sqrt(p*(1-p))
for a in [.25,.5,w[0]/sum(w),.75]:
    n=1200
    n1=round(n*a)
    P=np.outer(binomial(n1,p[0]),binomial(n-n1,p[1]))
    out=np.pad(P,((0,1),(0,1)))
    incoming=np.zeros_like(out)
    incoming[1:,:-1]+=b[0]*P
    incoming[:-1,1:]+=b[1]*P
    assert abs(out.sum()-1)<1e-10 and abs(incoming.sum()-1)<1e-10
    value=sqrt(n)*np.maximum(0,incoming-out).sum()
    predicted=sqrt((w[0]**2/a+w[1]**2/(1-a))/(2*pi))
    assert abs(value-predicted)<.003
    print('fraction',round(a,6),'scaled deficit',round(value,8),'limit',round(predicted,8))
