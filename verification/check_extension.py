"""Compare tree counting, missing-child masses, and a one-cut comparator."""
from math import comb, log, sqrt, isclose

def calculate(b, L, cap, enumerate_words=False):
    x = [-log(p) for p in b]
    w, f, d = 0., [0.,0.], 0
    for j in range(L):
        for k in (range(2**j) if enumerate_words else range(j+1)):
            a = k.bit_count() if enumerate_words else k
            info = a*x[0]+(j-a)*x[1]
            if info>cap: continue
            count = 1 if enumerate_words else comb(j,a)
            mass = count*b[0]**a*b[1]**(j-a)
            d += count
            w += mass
            for i in range(2):
                if j==L-1 or info+x[i]>cap: f[i] += mass
    assert isclose(sum(p*q for p,q in zip(b,f)),1.,abs_tol=1e-10)
    return d,w,*f

b = [.72,.28]
a,c = [calculate(b,10,5.1,t) for t in [True,False]]
assert all(isclose(u,v) for u,v in zip(a,c))
h = -sum(p*log(p) for p in b)
for L in [32,80,160,320]:
    cap = L*h + log(b[0]/b[1])*sqrt(3*L*log(L))
    d,w,f,g = calculate(b,L,cap)
    assert log(d) <= cap+log(L) and max(f,g)/w <= 1/(L-1)
    assert max(f,g)/w*log(d+1) >= h-1e-10
    print("depth, log D / depth, error * depth",L,log(d)/L,max(f,g)*L/w)
r = (sqrt(5)-1)/2
d,w,f,g = calculate([r,r*r],90,-80.5*log(r))
assert abs(g/f - 2)<1e-10
print("single energy cutoff, missing-parent ratio",g/f)
