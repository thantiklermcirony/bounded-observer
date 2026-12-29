"""Finite capacity audit. Pure synthetic states, rational counting and small dense matrices."""
from fractions import Fraction as F
from math import comb, log
import numpy as np
from recover import C, flow, adj, psi, close, I, kron

P = np.outer(psi,psi)


def entropy(v):
    return -sum(x*log(x) for x in v if x>1e-14)


def cost(p):
    return log(4)-entropy([p]+[(1-p)/3]*3)


def trace_norm(a):
    return sum(abs(np.linalg.eigvalsh(a)))


def pair(rho,U):
    state = U@kron(I(4)/4,rho)@adj(U)
    y = state.reshape(4,4,4,4)
    A = np.einsum("ik,ijkl->jl",P.T,y)
    A0 = np.trace(y,axis1=0,axis2=2)
    tau = np.trace(y,axis1=1,axis2=3)
    p = np.trace(A).real
    close(p,np.trace(P@tau))
    assert np.linalg.eigvalsh(A).max()<.25+1e-10
    assert trace_norm(A0-I(4)/4)/2<=1-p+1e-10
    return p,A0


def step():
    # Use two actual calls to the same microscopic three-qubit shift.
    U = C.reshape(2,4,2,4)
    return np.einsum("bjcx,axri->abjrci",U,U).reshape(16,16)


if __name__ == '__main__':
    count = 0
    for N in range(1,25):
        for k in range(N+1):
            L = sum(comb(N,j)*3**(N-j) for j in range(k,N+1))
            assert 1<=L<=4**N
            all_success = F(4**k,4**N)
            assert all_success==F(1,4)**(N-k)
            close(sum([cost(1.)]*k+[cost(.25)]*(N-k)),log(4**k))
            count+=1
    print(count,"rank counts and shift capacities passed by dimension and rate.")
    p,rho = pair(P,step())
    close(p,1.)
    close(rho,I(4)/4)
    close(pair(rho,step())[0],.25)
    print("Two-slot shift from a pure singlet: first rate 1, second rate 1/4.")
    for i in range(30):
        eps = [0.,.0005,.004,.08,1.][i%5]
        U = flow(16,eps)@step()
        init = (1-eps)*P+eps*I(4)/4
        p,rho = pair(init,U)
        initial = entropy(np.linalg.eigvalsh(init))
        first = rho
        budget = cost(p)
        for j in range(4):
            q,rho = pair(rho,flow(16,1.))
            assert abs(q-.25)<=1-p+1e-9
            budget+=cost(q)
        assert budget<=entropy(np.linalg.eigvalsh(rho))-initial+1e-9
        # A joint future experiment on four outputs with arbitrary correlations.
        V = flow(64,.2)
        sigma = (V@kron(I(16)/16,first)@adj(V)).reshape(16,4,16,4)
        tau = np.trace(sigma,axis1=1,axis2=3)
        assert trace_norm(tau-I(16)/16)/2<=1-p+1e-9
    print("30 five-pair entropy budgets and 30 entire future block bounds passed.")
    print("No reset, independent mixed inputs, synthetic matrices only.")
