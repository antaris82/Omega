"""Independent finite tree Dirichlet elimination. No assumed Haar spectrum or rank-one matrix."""
from fractions import Fraction as F
from itertools import product
import sympy as S


def solve(branching, depth, terminal):
    """Eliminate interior vertices of the unweighted tree with prescribed leaf values.
    g,b encode current g*x-b into the eliminated subtree. Free root.
    """
    assert depth >= 1
    g, b, vals = {}, {}, {}
    def eliminate(w):
        if len(w) == depth:
            vals[w] = terminal(w)
            return F(1), vals[w]
        cs = [eliminate(w+(i,)) for i in range(branching)]
        g[w] = sum((v[0] for v in cs), F(0))
        b[w] = sum((v[1] for v in cs), F(0))
        return g[w]/(1+g[w]), b[w]/(1+g[w])
    eliminate(())
    vals[()] = b[()]/g[()]
    def back(w):
        if len(w) == depth:
            return
        for i in range(branching):
            v = w+(i,)
            if len(v) < depth:
                vals[v] = (vals[w]+b[v])/(1+g[v])
            back(v)
    back(())
    for w in g:
        residual = sum((vals[w+(i,)]-vals[w] for i in range(branching)), F(0))
        if w:
            residual += vals[w[:-1]]-vals[w]
        assert residual == 0
    return vals


def project(branching, depth, anchor, U):
    vals = solve(branching, depth, lambda w: U(anchor+w))
    def value(v):
        if v[:len(anchor)] != anchor:
            return vals[()]
        w = ()
        for i in v[len(anchor):]:
            if i >= branching or len(w) == depth:
                break
            w += (i,)
        return vals[w]
    return value


def matrix(p,q,k,N):
    leaves = list(product(range(p), repeat=N))
    ref = leaves[-1]
    cols=[]
    for target in leaves[:-1]:
        U = project(p,N,(),lambda w: F(w==target))
        V = project(q,N-k,(0,)*k,U)
        W = project(p,N,(),V)
        cols.append([W(w)-W(ref) for w in leaves[:-1]])
    return S.Matrix(cols).T


def check(p,q,k,N):
    M=matrix(p,q,k,N)
    n=M.rows; I=S.eye(n)
    # Discover nontrivial spectrum from the calculated matrix, not from a guessed lambda.
    D=M*(M-I)
    assert D.rank()==1, (p,q,k,N,D.rank())
    assert D.trace()!=0
    lam=S.cancel((M*D).trace()/D.trace())
    assert 0<lam<1
    assert M*(M-I)*(M-lam*I)==S.zeros(n)
    common=p**(N-k)-1
    assert (M-I).nullspace().__len__()==common
    assert len(M.nullspace())==n-common-1
    limit=F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
    print(f'p={p} q={q} k={k} N={N}: lambda_N={lam}, target_limit={limit}, dim={n}, mult1={common}, rank_defect=1')
    return F(lam)


if __name__=='__main__':
    for p,q,k,Ns in [(2,3,1,range(2,6)),(2,4,1,range(2,6)),(2,3,2,range(3,6)),(3,4,1,range(2,4))]:
        values=[check(p,q,k,N) for N in Ns]
        limit=F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
        assert all(abs(b-limit)<abs(a-limit) for a,b in zip(values,values[1:]))
    print('PASS: independent finite Dirichlet elimination, 13 matrices; no inference of infinite limit from tests.')
