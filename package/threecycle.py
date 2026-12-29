"""Numerical illustration of the attracting three-cycle for tanh, with and without a small perturbation.

The proof is in the paper. Usage: python -I -B threecycle.py
"""
import os
for key in ["OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "BLIS_NUM_THREADS"]:
    os.environ[key] = "1"
import numpy as np
import sympy as sp
def check(test, message):
    if not test:
        raise ArithmeticError(message)
a=sp.log(3); f=sp.Rational(4,5); d=1-f**2; al=a/f
check(sp.simplify(sp.tanh(a).rewrite(sp.exp)-f)==0,"tanh(log 3)")
R=sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
MV=al*(sp.eye(3)-sp.Rational(2,3)*sp.ones(3,3))
x=sp.Matrix([a,-a,0]); fx=sp.Matrix([f,-f,0])
check(sp.simplify(R*MV*fx-R*x)==sp.zeros(3,1) and R*MV==MV*R,"orbit equations")
L=MV*sp.diag(d,d,1); la=sp.symbols('la')
p=sp.factor(sp.simplify(L.charpoly(la).as_expr()))
q=sp.simplify(sp.expand(p-(la-al*d)*(la**2-la*4*a/15-9*a**2/16)))
check(q==0,"characteristic polynomial")
print('charpoly identity residual',q,' eigenvalues',[sp.N(v) for v in L.eigenvals()])
print('4a/15+9a^2/16 =',sp.N(4*a/15+9*a**2/16),' < 1; at a=11/10:',sp.N(sp.Rational(44,150)+sp.Rational(9,16)*sp.Rational(121,100)))
n=20;N=3*n; an=float(a)
Pg=np.ones((n,n))/n; PV=np.kron(np.eye(3),Pg)
R0=np.kron(np.array([[0,0,1],[1,0,0],[0,1,0]]),np.eye(n))
M=np.kron(np.array(MV.evalf(),float),Pg)+.5*(np.eye(N)-PV)
J=R0@M; x0=np.kron([an,-an,0],np.ones(n))
rng=np.random.default_rng(1)
for eps in (0,1e-3):
    E=rng.normal(size=(N,N))/np.sqrt(N); JJ=J+eps*E
    y=x0+1e-3*rng.normal(size=N)
    for _ in range(6000): y=JJ@np.tanh(y)
    z=y.copy(); A=np.eye(N)
    for _ in range(3): A=JJ@np.diag(1/np.cosh(z)**2)@A; z=JJ@np.tanh(z)
    y1=JJ@np.tanh(y)
    print('eps',eps,'cond J',np.linalg.cond(JJ),'|F^3-x|',np.linalg.norm(z-y),'|F-x|',np.linalg.norm(y1-y),'rho(DF^3)',max(abs(np.linalg.eigvals(A))))
