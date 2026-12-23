# Two signs, one tidal reading

[Open the exhibit](index.html) · [Center calculation](../Drive.md) · [Finite ball](../Ball.md) · [Node checks](test.js) · [Results](results.txt)

Open `index.html` in a browser. The page works offline as one file. The paper links use the surrounding research folder.

1. Start at proper time three. Select **Ports** to see the two families of directions. Select **C**, **K** and **C × K** in turn. Rotate by dragging horizontally or using the slider.
2. Reverse one sign. The spherical contributions cancel. Reverse both and the tidal coefficient returns to the same value. Changing the sign of the coupling also preserves the leading trace.
3. Compare the narrow read window with the entire pulse. The larger peaks near the smooth radial cutoffs are sensitive to derivatives of the preparation. The full graph compresses the vertical scale. The read-window graph is linear.

## What is drawn

The canvas is an orthographic view of the near hemisphere at **initial radius three**. Each displayed pixel uses the three direction cosines on the unit sphere and the five smooth factors in [Drive §2](../Drive.md). On that sphere $C/\epsilon$ and $K/\epsilon$ have unit radial envelopes. The product divides out $\epsilon^2$. The ports view uses the angular mask with a color assigned by port membership independently of the signs. Dark gaps show the vanishing masks. Shading, the graticule and viewing angle aid visibility. Brightness is not a stress or density calibration.

The radial diagram plots the absolute initial envelopes along a direction where all angular factors are one. The dashed marker $r=s$ identifies the sphere used by the leading flat wave formula at the center. The diagram does not evolve the initial fields or display the nonlinear metric.

## Center calculation

The two port signs $p,q$ can each take values $\pm1$. Exchange of the first two axes preserves the angular mask $h$ and exchanges the ports. Their weights are equal. On the support of $K$ the angular part of $C$ is exactly the shared octant sign. Thus the product has spherical average $\beta(p+q)/2$ times the radial envelope. At the center the first-order controls vanish by parity. The spherical mean of their initial product and the second variation in the paper give the displayed leading coefficient

```math
 \lim_{\epsilon\to0}\frac{\mathcal R}{\epsilon^4}
 =\left[\lambda\beta\,\frac{p+q}{2}
 \frac{(s^3 b(s))''}{18}\right]^2,\qquad
 b(s)=L(2(s-2))L(2(4-s)).
```

The script differentiates the smooth steps analytically, using their constant branches at the endpoints. The numerical angular average $\beta\simeq0.5810348813$ is computed by a midpoint rule in $z=\omega_3\in[0,1]$ and azimuth $\varphi\in[0,\pi/4]$, averaging over that symmetry sector with uniform $`dz\,d\varphi`$. It is a numerical estimate. The paper's proof uses a separate lower bound. On the read window the radial factor is $s/3$ and the default coefficient is about $0.337602$.

The full graph uses $\log_{10}(1+10\mathcal R/\epsilon^4)$ for the vertical position, labeled in original units. The time slider stops just short of four. Zero values are statements about the leading coefficient. The exhibit does not claim an exact finite-strength trajectory, a detector precision or empirical evidence. The separate theorem for a receiving ball uses a restricted parameter range.

## Three matched reference trials

The [signed curvature comparison](../UHL.md) uses a separate preparation on the same shell. Selecting a surface changes the relative height of the two responses. A third trial sets the scale. These controls do not modify the unseeded experiment at the top of the page. The displayed ratios are central limits with a unit tangent vector, a known relative reference and no offsets.

## Replay

Run `node test.js` with no external packages. It executes the embedded code in a small DOM stand-in, checks the actual image buffer, steps through coupling and time values, compares the analytic derivative with a finite difference and independently recomputes the angular average on two grids. The tests do not certify browser layout or the continuum Einstein evolution.
