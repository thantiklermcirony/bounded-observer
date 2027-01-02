"""Reversible crossing counters, moving clock arms and autonomous relay.
A sparse representation of the emitted tokens. Every empty lane is invariant
under free propagation. spin controls are read from the physical contact log.
"""
import numpy as np

MOD=10007
def empty(m,direction):
    return [m,direction,0]
def slice_move(packet,turn,N):
    if turn:packet[1]^=1
    packet[0]=(packet[0]+packet[1])%N

def clock_test(U,V,N,steps,seed):
    rng=np.random.default_rng(seed)
    a,b=rng.integers(MOD,size=(2,N))
    left=np.arange(N)%U==0
    right=np.arange(N)%V==0
    M=empty(0,0)
    C=empty(0,1)
    seq=[]
    for t in range(steps+1):
        if M[0]==C[0]:
            m=M[0]
            assert M[1]==0 and C[1]==1 and left[m] and right[m]
            seq.append((m,int((M[2]+C[2]+b[m])%MOD)))
            M[2]=(M[2]+2*b[m])%MOD
        else:
            for u in [M,C]:
                m=u[0]
                if left[m] and right[m]:u[2]=(u[2]-b[m])%MOD
        for u in [M,C]:slice_move(u,left[u[0]] and right[u[0]],N)
        # At a crossing the incoming a and b are updated together.
        right=np.roll(right,1)
        a,b=np.roll((a+1)%MOD,1),(a+b)%MOD
    assert len(seq)==steps//(U+V)+1
    assert all(m==k*U%N and (d-seq[0][1])%MOD==k*U*V%MOD
               for k,(m,d) in enumerate(seq))
    return len(seq)

def journey(bands=('FS','SF'),d=76,N=6000,last=2420,seed=31):
    # F goes straight. S uses locally reflected signals with spacings 5 and 1.
    # 0 moves on increasing n, 1 moves on increasing m.
    assert d==76 and N%20==0 and last<N-2*d
    rng=np.random.default_rng(seed)
    a,b=rng.integers(MOD,size=(2,N))
    left=np.arange(N)%4==0
    # Observer n tags have period 1. For the slow channels use m=8, n=4 mod 5.
    sf=np.arange(N)%5==8%5
    sb=(-np.arange(N))%5==4%5
    obs=[[empty(i,0),empty(i,1)] for i in [0,d]]
    counters=[MOD-1,MOD-1];refs=[0,0];alarms=[False,False]
    active=[False]*2;ages=[0,0]
    signals={}
    received=[False]*2
    stamp=[0,0]
    controls=[[],[]]
    seen=[0,0]
    def fire(i,side,m,t):
        typ=bands[i][side]
        if typ=='S':
            assert sf[m] if side==0 else sb[m]
        uid=(i,side)
        assert uid not in signals
        # Occupation tag toggles on the selected outbound slot. Data swap.
        signals[uid]=empty(m,int(side==0 or typ=='S'))
        controls[i].append((t,'emit',side))
    for t in range(last+1):
        # Incoming flagged signals sorted by local site, slot and lane.
        incoming={(w[0],i,k,w[1]) for (i,k),w in signals.items()}
        def hit(m,i,side):
            if bands[i][side]=='S':
                return (sf[m] if side==0 else sb[m]) and (m,i,side,0) in incoming
            return (m,i,side,1-side) in incoming
        for (i,k),w in signals.items():
            turn=(sf[w[0]] if k==0 else sb[w[0]]) if bands[i][k]=='S' else False
            slice_move(w,turn,N)
        for station,(M,C) in enumerate(obs):
            m=M[0]
            if m==C[0]:
                assert left[m] and M[1]==0 and C[1]==1
                k=counters[station]=(counters[station]+1)%MOD
                seen[station]+=1
                D=(M[2]+C[2]+b[m])%MOD
                if k==0:refs[station]=(refs[station]+D)%MOD
                alarms[station]^=(D-refs[station])%MOD!=(4*k)%MOD
                assert (D-refs[station])%MOD==4*k%MOD
                M[2]=(M[2]+2*b[m])%MOD
                for i in range(2):
                    if station==0:
                        if k<3:controls[i].append((t,'sense',0))
                        if k==2:fire(i,0,m,t)
                        if hit(m,i,1):
                            received[i]^=True
                            stamp[i]=(stamp[i]+k)%MOD
                            controls[i].append((t,'accept',1))
                    else:
                        if hit(m,i,0):
                            active[i]^=True
                            controls[i].append((t,'accept',0))
                        if active[i]:
                            if ages[i]<3:controls[i].append((t,'sense',1))
                            if ages[i]==2:fire(i,1,m,t)
                            ages[i]=(ages[i]+1)%MOD
            else:
                for u in (M,C):
                    j=u[0]
                    if left[j]:u[2]=(u[2]-b[j])%MOD
            for u in (M,C):slice_move(u,left[u[0]],N)
        # A signal emitted here starts on the outgoing edge of this event.
        for i,log in enumerate(controls):
            if log and log[-1][0]==t and log[-1][1]=='emit':
                w=signals[i,log[-1][2]]
                slice_move(w,False,N)
        sb=np.roll(sb,1)
        a,b=np.roll((a+1)%MOD,1),(a+b)%MOD
    assert not any(alarms) and all(received) and all(s==last//5+1 for s in seen)
    assert all(len(log)==10 for log in controls)
    return stamp,controls

def main():
    count=0
    for u,v in [(1,4),(2,2),(4,1),(3,5),(10,10),(5,20)]:
        n=clock_test(u,v,600,1000,11+u)
        print('U,V',u,v,'period',u+v,'shift',u-v,'counter increase',u*v,'meetings',n)
        count+=n
    print(count,'clock meetings with unknown counter backgrounds')
    for pair in [('FS','SF'),('FF','FF')]:
        results=[journey(pair,seed=s) for s in [3,9,20]]
        assert results[0]==results[1]==results[2]
        stamps,logs=results[0]
        print(pair,'A clock at receipt',*stamps,'same reading',stamps[0]==stamps[1])
        assert stamps==([104,479] if pair[0]=='FS' else [99,99])
        for label,log in zip(pair,logs):
            print(label,*(str(t)+'/'+op+str(site) for t,op,site in log))
    print('No predicted arrival times supplied to the receivers')
if __name__=='__main__':main()
