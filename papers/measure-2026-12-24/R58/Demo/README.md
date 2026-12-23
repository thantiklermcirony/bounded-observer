# A clock with two futures

[Open the offline simulation](index.html) · [Node checks](test.js) · [Recorded output](results.txt)

Choose **Launch** and **Total load**. Switch signs. The load curves coincide. In **Velocity** the sign flips on two remote patches. At **Write** the station sees opposite wave contrasts. At **Read** the original sign controls an energy transfer to a second field.

## What is computed

The page runs both preparations in the browser, using no network requests or external packages. The coordinate $t$ is area time. Playback slows near the two operations. The physical switch uses the field $U$. Shading marks the nominal station aperture, while the actual [writer](../Gate/README.md) follows two dynamical Cartesian label fields.

The solver evolves the wave, clock, memory and both marker components on 800 periodic points from $t=1$ through $2.24$. The marker mode is initialized by integrating its radial equation backward from $1.25$. First and second spatial derivatives use fourth-order centered differences. Time uses classical fourth-order Runge–Kutta with step $1/(2n)$ at grid size $n$. The gate includes the responses of both markers, the clock and the wave itself. Its coefficients are evaluated only around the proved support interval. The code checks the radial and memory ranges where the simplifying cutoff formulas apply. The initial field profiles are the explicit fourth-power bumps. The chart samples 200 points per period every 0.005 in area time.

Total load is $tE$, where $`E=(|\Phi_t|_G^2+|\Phi_x|_G^2)/2`$ as in the [Einstein equations](../Gravity/README.md). It equals $A_t+1/(4t)$. It is a coordinate quantity. The matter equations decouple from $A$ in this symmetry. The display does not integrate proper time or reconstruct the metric. In the delayed interaction the total load is unchanged by the [exact geodesic identity](../Use/README.md). The solver continues the original clock and evaluates the physical clock and output by that identity with a 4,096-panel midpoint quadrature and linear interpolation during the turn. The displayed energy fraction is $\sin^2\theta$. The numerical blank is zero and the designed maximum turn is $\pi/6$.

## Checks and limits

Run `node test.js` here. It executes the embedded code with a small DOM substitute. It compares 400, 800 and 1,600 points at matching locations and times. Across both signs, the largest sampled changes between the two finer grids are below $3.4\times10^{-9}$ in memory and $0.00039$ in wave velocity. The inactive output stays exactly zero. The turn quadrature is independently doubled. Grid comparisons diagnose numerical sensitivity. The analytic bounds in the linked proofs do not depend on these traces.

The first write, retained value and delayed response are classical model results. The design assumes the specified interaction and a distinguished output field. No experimental data or claims about measured cosmology enter this simulation.
