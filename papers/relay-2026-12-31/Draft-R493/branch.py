"""Condition on the answer for the optimal qubit device. Both signs."""
import numpy as np
from device import plus,device,optimal,msgs,cut,X
observations=0
for e in np.linspace(0.,cut,401):
    U=device(e)
    D=2*optimal(e)-1
    c=1-2*e
    for x,m in zip([1,-1],msgs):
        o=(U@np.kron(np.kron(m,plus),[1.,0.])).reshape(4,2,2)
        recombined=np.zeros((2,2))
        for y in (1,-1):
            v=o@(plus*[1,y])
            state=v.T@v
            recombined+=state
            prob=np.trace(state)
            assert abs(prob-(1+x*y*D)/2)<1.e-11
            target=e*(1-x*y*D/c)/(1+x*y*D)
            assert np.linalg.norm(state/prob-(np.eye(2)+(1-2*target)*X)/2)<1.e-11
            observations+=1
        assert np.linalg.norm(recombined-(np.eye(2)+c*X)/2)<1.e-11
print(observations,"conditional laws verified on the attaining device.")
print("budget          right guess     wrong guess")
for e in (.0001,.01,.05,.1,cut):
    D=2*optimal(e)-1
    c=1-2*e
    print("%12.9f  %14.10f  %14.10f"%(e,e*(1-D/c)/(1+D),e*(1+D/c)/(1-D)))
