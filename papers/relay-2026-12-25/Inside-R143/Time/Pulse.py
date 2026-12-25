"""Independent high precision check of the symmetric pulse and dark output."""
import mpmath as mp
mp.mp.dps = 100

def pulse(d, t):
    n = d + 1
    g = mp.eye(n)
    g[0, 0] = mp.j
    def p(sign):
        h = mp.matrix(n)
        h[0, 0] = 1
        h[d, d] = sign
        for j in range(d):
            h[j, j + 1] = h[j + 1, j] = 1
        w = mp.expm(-mp.j * t * h / 2)
        return abs((w * g * w)[0, 0])**2
    scale = t**(2*d+1) / mp.factorial(2*d+1)
    return abs(p(1)-p(-1))/(4*scale)

def dark(d, t):
    # Keep both arms. Recombine the + and - eigenchannels of X.
    n = 2*d+2
    def amplitude(sign):
        h = mp.matrix(n)
        h[0, 1] = h[1, 0] = 1
        h[n-2, n-1] = h[n-1, n-2] = sign
        for i in range(n-2):
            h[i, i+2] = h[i+2, i] = 1
        return mp.expm(-mp.j * t * h)[1, 0]
    scale = t**(2*d+1) / mp.factorial(2*d+1)
    return abs((amplitude(1)-amplitude(-1))/(2*scale))**2

if __name__ == '__main__':
    print('d  pulse ratio T=.01    T=.001        T=.0001       predicted limit')
    for d in (1, 2, 3, 5, 8):
        target = 1 - mp.mpf(2)**(-2*d)
        vals = [pulse(d, mp.mpf(10)**(-j)) for j in range(2, 5)]
        print(d, ' '.join('%15.11f'%v for v in vals+[target]))
        assert abs(vals[-1]-target) < mp.mpf('1e-5')
        assert all(abs(b-target) < abs(a-target) for a,b in zip(vals,vals[1:]))
    print('d  dark output probability / (T^k/k!)^2 at T=.001')
    for d in (1, 2, 3, 5):
        v = dark(d, mp.mpf('0.001'))
        print(d, '%.12f'%v)
        assert abs(v-1) < mp.mpf('1e-6')
