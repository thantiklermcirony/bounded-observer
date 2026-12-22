from evolve import *
starts=(10600,21200,42400,84800,169600,339200,1000000)
ks=.025+.01*np.arange(8)
if __name__=='__main__':
    print('# start_y k_fid k_phys P_density P_vel_cdm P_cross P_vel_baryon')
    for start in starts:
        for k in ks:
            s=solve(k*SV,start,n=48,rtol=1.e-8)
            assert abs(s[4])<1.e-6
            print(start,' '.join('%.8g'%v for v in [k,k*SV/RD,*power(s,k)]),flush=True)
