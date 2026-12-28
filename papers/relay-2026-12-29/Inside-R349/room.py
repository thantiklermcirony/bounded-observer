"""R349. A 24-position program with reversible pointer.
Separate short-program audit of the coprime circuits follows.
"""
from port import np,close,circuit,clocks,canonical
from itertools import combinations,product
from math import pi

def make(triangle):
    edges=list(combinations(range(4),2))
    B=np.array([np.eye(4)[i]-np.eye(4)[j] for i,j in edges])
    # Same addresses (e,f,g) in both hidden wirings.
    if triangle:B[[2,3]]=B[[3,2]]
    H=np.block([[np.zeros((4,4)),B.T],[B,np.zeros((6,6))]])
    U=np.eye(10)-1j*np.sqrt(3)*H/4-H@H/8
    close(np.linalg.matrix_power(U,6),np.eye(10))
    return U

def step(U,retain):
    # T = sum |t+1><t| tensor G[t]. Each block is fixed for the run.
    # Store (signal,pointer,notebook) in that order.
    A=np.kron(U,np.eye(4))
    gates=[]
    for t in range(1,25):
        g=np.eye(40)
        if t in (2,20,5,17):
            label=5 if t in (2,20) else 6
            g[4*label:4*label+4]*=-1
        if t in (7,13):
            g[16:20]=g[[18,19,16,17]].copy()
        if t==7 and retain:
            g=g[[i^1 if (i&2) else i for i in range(40)]]
        gates.append(g@A)
        close(gates[-1].conj().T@gates[-1],np.eye(40))
    def tick(room):
        return np.roll(np.einsum('kij,kj->ki',gates,room),1,axis=0)
    return tick

def trial(triangle,retain):
    U=make(triangle)
    tick=step(U,retain)
    room=np.zeros((24,40),complex)
    room[0,16]=1.
    initial=room.copy()
    p=(729 if triangle else 81)/1024
    for t in range(1,25):
        room=tick(room)
        close(np.linalg.norm(room[t%24]),1)
        state=room[t%24].reshape(10,2,2)
        pointer=np.sum(abs(state[:,1,:])**2)
        note=np.sum(abs(state[:,:,1])**2)
        close(pointer,p if 7<=t<13 else 0)
        close(note,p if retain and t>=7 else 0)
    ready=np.sum(abs(state[4])**2)
    if not retain:close(room,initial)
    close(ready,p*p+(1-p)**2 if retain else 1.)
    if retain:
        close(abs(state[4,0,1])**2,p*p)
        close(abs(state[4,0,0])**2,(1-p)**2)
    return ready

def lower():
    programs=0
    for p,q in [(2,3),(2,5),(3,4),(8,9)]:
        probes=[circuit(*clocks([p,q],[0,x/p])) for x in (pi,pi/2,-pi/2)]
        T=p*q
        for t in range(1,min(9,T-1)+1):
            for setting in product((1,-1,1j),repeat=t-1):
                s=canonical(dict(enumerate(setting,1)))
                x,y,z=[probe(t,s) for probe in probes]
                close(x,y);close(y,z)
                programs+=1
        for t in range(1,T):
            s=canonical({i:(1,-1,1j)[i%3] for i in range(1,t)})
            x,y,z=[probe(t,s) for probe in probes]
            close(x,y);close(y,z)
        close([probe(T,()) for probe in probes],[0,.5,.5])
        close([probe(T,((p,1j),)) for probe in probes[1:]],[.625,.125])
    print(programs,'short programs checked across four pairs, plus one pattern at every earlier tick.')
    print('First meeting bare 0 vs 1/2, opposite orientations with a quarter turn 5/8 vs 1/8.')

if __name__=='__main__':
    for triangle in (False,True):
        print('Triangle' if triangle else 'Star','ready probabilities without and with a retained bit',
              '%.8f %.8f'%(trial(triangle,False),trial(triangle,True)))
    print('24 clock positions. Pointer readable at positions 7 through 12. Notebook read at 24.')
    lower()
