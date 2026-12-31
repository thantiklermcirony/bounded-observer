"""R467. Cardinal second derivatives including the Nyquist case."""
import numpy as np
total=0
for M in (2,4,8,16,32,64,128):
    j=np.arange(1,2*M)
    x=j*np.pi/M
    w=(-1.)**(j+1)/(4*np.sin(x/2)**2)
    assert abs(w).sum()<=M**2
    for k in range(M+1):
        assert abs(w@(1-np.cos(k*x))-k*k/2)<1.e-8
        assert abs(w@np.sin(k*x))<1.e-8
        total+=2
    print("degree",M,"sum absolute weights",round(float(abs(w).sum()),5))
print(total,"trigonometric mode checks below 1e-8.")
