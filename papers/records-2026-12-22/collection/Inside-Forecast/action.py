from certificate import F,grid,propagate,show,ZERO,ONE,Sr,D2
def hull(rows):
    assert len(rows)>0
    answer=[]
    for j in range(0,len(rows[0]),2):
        a,b=rows[0][j:j+2]
        for row in rows[1:]:
            a=a.min(row[j])
            b=b.max(row[j+1])
        answer.extend([a.lower(),b.upper()])
    return answer
def read(data,shock=-1,when='0.11',wall='0.02'):
    dt=F(when)
    edge=F(wall)
    h=data[1]
    elapsed=[ZERO,ZERO]
    target=[]
    barrier=[]
    for i,ql,qh,pl,ph,tl,th,yl,yh,lo,hi in propagate(data,0,reverse=shock,detail=True):
        a,b=data[0][i][:2]
        if i==shock: assert ph<0 and qh<edge
        earlier=elapsed[0]
        elapsed[0]+=a*h
        elapsed[1]+=b*h
        if not (dt<earlier or dt>elapsed[1]):
            target.append([ql,qh,pl,ph,tl,th,yl,yh,lo,hi])
        if not (edge<ql or edge>qh):
            barrier.append([earlier,elapsed[1],pl,ph,tl,th,yl,yh,lo,hi])
        if ql>edge and earlier>dt:
            break
    assert ql>edge and elapsed[0]>dt
    same,gate=hull(target),hull(barrier)
    assert same[1]<edge and gate[0]>dt
    if shock>=0: assert i>shock
    return same,gate
def examine(n=2048):
    threshold=F('.28')
    step=threshold**2/2
    width=F('.000001')
    loss=3*5*F('.30')*width
    assert F('.274')**2/2+Sr*width<step
    assert F('.286')**2/2-step-loss>F('.058')**2/2
    assert F('.288')**2/2+Sr*width<F('.30')**2/2
    t=F('.006')
    assert 4/(1+12*t)>F('3.5')
    assert F('.286')-t*(Sr+15*F('.288'))>F('.21')
    diss=3*F('3.5')*F('.21')**2*t
    assert F('.288')**2/2-diss+Sr*width<step
    print('column pairs at time .11: position, rate, actual, y, forecast ratio')
    print('column pairs at edge: elapsed, rate, actual, y, forecast ratio')
    design=[(10**6,-1),(1000,-1),(1000,2*n),(1000,3*n),(1000,9*n//2),(100,-1)]
    old=0
    same={}
    for start,rev in design:
        if old!=start:
            data=grid(n,F(start),False)
            old=start
        print('Y',start,'flip after doublings',rev/n if rev>=0 else 'none')
        target,b=read(data,rev)
        show('same',*target)
        show('edge',*b)
        assert b[6]>29 and b[7]<40
        assert b[0]>F('.11')
        assert F('1.005')*D2(b[7]).sqrt()<5
        if rev==-1:
            same[start]=target
        if start==100:
            assert b[2]>F('.286') and b[3]<F('.288')
            assert b[4]>F('.290') and b[5]<F('.291')
            assert F('.995')*D2(b[6]).sqrt()>4
            print('pass; reversing here gives an incorrect rejection')
        elif rev==3*n:
            assert b[2]>F('.281') and b[3]<F('.283') and b[4]>threshold
            assert F('.281')**2/2>step+loss
            print('pass after a delay; true answer has also changed')
        else:
            assert b[3]<F('.274')
            if rev>3*n:
                assert b[4]>F('.403')
                print('reject, incorrect')
            else:
                assert b[5]<F('.274') and b[8]>F('.993') and b[9]<F('1.007')
                print('reject, correct')
    first,second=same[1000],same[100]
    assert first[3]<F('.206') and first[5]<F('.206')
    assert second[2]>F('.263') and second[4]>F('.267')
    assert first[8]>F('.985') and second[8]>F('.985')
    assert first[9]<F('1.015') and second[9]<F('1.015')
    assert (second[4]-first[5])/(second[4]+first[5])>F('.13')
    show('common clock worst relative error lower bound',(second[4]-first[5])/(second[4]+first[5]))
    show('work bound, pass loss bound, reverse loss lower bound',Sr*width,loss,diss)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with assertions")
    examine()
