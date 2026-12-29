"""Numerical illustration for planted solutions and ordinary runs. Not part of any proof.

Usage: python -I -B checks.py    (writes prescribed.csv and ordinary.csv to the
current directory and stops if they exist)
"""
import os
for key in ["OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "BLIS_NUM_THREADS"]:
    os.environ[key] = "1"
import csv
import sys
import math
import numpy as np
import scipy
from scipy.special import erf, roots_hermitenorm
from scipy.optimize import brentq
from scipy.linalg import eigvals

seed = 20261229
rng = np.random.default_rng(seed)
def check(test, message):
    if not test:
        raise ArithmeticError(message)
def activation(x, name):
    if name == "erf":
        return erf(.5 * np.sqrt(np.pi) * x), np.exp(-np.pi * x*x/4)
    f = np.tanh(x)
    return f, 1-f*f
z, wt = roots_hermitenorm(192)
wt /= math.sqrt(2*math.pi)
def variance(g):
    def delta(q):
        f, _ = activation(np.sqrt(q)*z, "tanh")
        return g*g*(wt @ (f*f)) - q
    return brentq(delta, 1.e-5, g*g)
g = 1.8
q = variance(g)
def radius(A):
    return float(np.max(np.abs(eigvals(A, check_finite=True))))
def probe(n, rep, case, k):
    name = "erf" if case == "bipartite" else "tanh"
    types = [np.arange(n)]
    gains = np.array([[g]])
    if name == "erf":
        types = [np.arange(2*n//5), np.arange(2*n//5, n)]
        gains = np.array([[0.,2.7],[2.5,0.]])
    x = np.sqrt(q)*rng.normal(size=(n,k))
    if case == "near":
        x[:,1:] = x[:,[0]] + .0001*x[:,1:]
    if case == "flip":
        x[:,1] = -x[:,0]
    f, deriv = activation(x, name)
    target = np.roll(x,-1,axis=1)
    J = np.zeros((n,n))
    cond = 0.
    for a, indices in enumerate(types):
        scales = np.zeros(n)
        for b, source in enumerate(types):
            scales[source] = gains[a,b]/np.sqrt(n)
        H = scales[:,None]*f
        Y = target[indices]
        if case == "flip":
            H = H[:,:1]
            Y = Y[:,:1]
        Q,R = np.linalg.qr(H,mode="reduced")
        cond = max(cond,np.linalg.cond(R))
        standard = rng.normal(size=(len(indices),n))
        desired = np.linalg.solve(R.T,Y.T).T
        J[indices] = (standard+(desired-standard@Q)@Q.T)*scales
    residual = np.max(np.abs(J@f-target))
    check(residual<1.e-9,"orbit constraint")
    if name == "erf":
        for indices in types:
            check(not np.any(J[np.ix_(indices,indices)]),"diagonal blocks")
    jac = [J * deriv[:,t] for t in range(k)]
    product = jac[0]
    variance_product = np.eye(len(types))
    for t in range(k):
        if t:
            product = jac[t] @ product
        v = np.array([np.sum(deriv[idx,t]**2)/n for idx in types])
        variance_product = ((gains**2)*v) @ variance_product
    edge = radius(variance_product)**(1/(2*k))
    values = eigvals(product)
    index = np.count_nonzero(values.real>1) if k==1 else np.count_nonzero(np.abs(values)>1)
    observed = np.max(values.real) if k==1 else np.max(np.abs(values))**(1/k)
    modulus = np.max(np.abs(values))**(1/k)
    outside = np.count_nonzero(np.abs(values)>1)
    h = 2.e-6
    v = rng.normal(size=n)
    def step(u):
        for _ in range(k):
            u = J @ activation(u,name)[0]
        return u
    fd = (step(x[:,0]+h*v)-step(x[:,0]-h*v))/(2*h)
    error = np.linalg.norm(fd-product@v)/np.linalg.norm(product@v)
    check(error<1.e-6,"return derivative")
    if n == 80 and k > 1:
        lift = np.zeros((n*k,n*k))
        for t in range(k):
            r = (t+1)%k
            lift[r*n:r*n+n,t*n:t*n+n] = jac[t]
        check(abs(radius(lift)-observed)<1.e-8,"lift radius")
    return dict(n=n,rep=rep,case=case,k=k,edge=edge,observed=observed,index=int(index),
                modulus=modulus,outside=int(outside),
                residual=residual,fd_error=error,condition=cond)
def ordinary(n, rep, gain):
    J = rng.normal(size=(n,n))*(gain/np.sqrt(n))
    origin = eigvals(J)
    x = rng.normal(size=n)
    history = []
    for t in range(601):
        if t >= 588:
            history.append(x)
        if t < 600:
            x = J@np.tanh(x)
    closeness = [max(np.linalg.norm(history[-1-j]-history[-1-j-k])/np.sqrt(n)
                     for j in range(7)) for k in range(1,7)]
    return dict(n=n,rep=rep,gain=gain,abscissa=origin.real.max(),
                radius=np.abs(origin).max(),rms=np.linalg.norm(x)/np.sqrt(n),
                closure=min(closeness),close=int(min(closeness)<1.e-8))
def dump(rows, stream):
    out = csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
if __name__ == "__main__":
    print(sys.version.split()[0],np.__version__,scipy.__version__,seed,q,flush=True)
    planted, draws = [], []
    for n in (80,200,400,800):
        for rep in range(3):
            for case,k in [("fixed",1),("flip",2),("three",3),("near",3),("bipartite",1)]:
                planted.append(probe(n,rep,case,k))
            for gain in (.8,1.5):
                draws.append(ordinary(n,rep,gain))
        print("checked",n,flush=True)
    for rows, path in [(planted,"prescribed.csv"),(draws,"ordinary.csv")]:
        with open(path,"x",encoding="utf-8",newline="") as stream:
            dump(rows,stream)
    for key in ("residual","fd_error","condition"):
        print(key,max(x[key] for x in planted))
    for case in dict.fromkeys(row["case"] for row in planted):
        for n in (80,200,400,800):
            rows = [r for r in planted if r["case"]==case and r["n"]==n]
            print(case,n,*[round(np.mean([r[j] for r in rows]),4)
                           for j in ["edge","observed","index"]],min(r["index"] for r in rows))
    for r in planted:
        if r["index"] == 0:
            print("stable for the flow",r["case"],r["n"],"replicate",r["rep"],"largest real part",
                  r["observed"],"largest modulus",r["modulus"],"modulus above one",r["outside"])
    for gain in (.8,1.5):
        rows = [r for r in draws if r["gain"]==gain]
        print("ordinary",gain,"passed recurrence test",sum(r["close"] for r in rows),
              "of",len(rows),"last rms range",min(r["rms"] for r in rows),max(r["rms"] for r in rows))
