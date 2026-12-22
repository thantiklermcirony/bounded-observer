"""Two readings from separate repetitions. Exact sensitivity certificates."""
from bounds import num, at, add, sub, times, mul, inv, show, bracket, F
from limit import apply

def log_response(r):
    h,b,x,y,z,d,s,dh,db,dx,dy,dz,dd,ds=r
    a=inv(b)
    def scaled(v,n):
        for _ in range(n):v=mul(v,a)
        return v
    def dot(v,w,n):
        return scaled(sub(w,times(mul(v,mul(db,a)),n)),n)
    V=add(scaled(x,2),times(scaled(z,4),1,50),times(scaled(y,6),1,10000))
    J=add(dot(x,dx,2),times(dot(z,dz,4),1,50),times(dot(y,dy,6),1,10000))
    return mul(J,inv(V))

def evaluate(data,scale):
    state=at(num(0))+[num(i,scale) for i in data]
    row=[]
    for j in range(1,801):
        state=apply(state)
        if j in (600,800):
            row.append(times(log_response(state),scale))
    return row
if __name__=="__main__":
    # Initial geometry derivatives in order H,b,X,Y,Z,d,s.
    A=evaluate([-2,-1,-2,-6,0,-4,0],8)
    B=[times(v,1,8) for v in evaluate([-1,0,0,0,0,-8,0],8)]
    R=evaluate([0,0,2,-2,0,0,0],2)
    J=[times(v,1,3) for v in evaluate([0,0,0,0,1,0,0],1)]
    print("log variance response at times 6 and 8 times 10^8")
    for name,(x,y) in zip(["a","P","r","J"],(A,B,R,J),strict=True):
        print(name,show(x,8),show(y,8))
    det=sub(mul(A[0],B[1]),mul(A[1],B[0]))
    print("signed area and half magnitude times 10^8",show(det,8),show(times(det,-1,2),8))
    assert bracket(det,F(-760,1000),F(-7599,10000))
    assert bracket(times(J[1],3),F(-245,100),F(-244,100))
    assert bracket(R[1],F(-135,100),F(-134,100))
    print("single-time diagonal cost at 8 times 10^8",show(mul(A[1],B[1]),8))
