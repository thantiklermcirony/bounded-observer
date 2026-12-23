# A fast, accurate handover can fail a locality test

[Guide](../README.md) · [Numerical bounds](check.py) · [Output](results.txt) · [Lean](Signal.lean) · [Compiler report](Lean-log.txt)

The [scheduled exchange](../Recorder.md) acts on a spatial region. Can it be the fundamental interaction of a point at the center with a packet some distance away? We test this reading of the model by asking when a freely chosen input can first affect a distant output. The test rejects this interpretation for the short gate and even for a much longer gate.

This is a **test of a proposed assignment of local operations**. The projected single-particle model supplies neither exact relativistic localization nor a local algebra of observables. We conditionally assign a point preparation at the port center and a final particle-label measurement in a disjoint cube. A relativistically local theory cannot reproduce the resulting conditional channel with those assignments. There is no experimental observation of faster-than-light communication here.

## 1. Operational criterion

A local choice at the origin cannot change the probability $c$ of a measurement outside its future light cone, with the rest of the preparation fixed. If a candidate predicts $p,q$ for two choices, every input-independent prediction incurs uniform error at least $|p-q|/2$. The midpoint achieves the minimum. If a comparator allows residual dependence of at most $d$, the lower bound becomes $(|p-q|-d)/2$ by the triangle inequality.

Take one fixed register and one moving packet. Use the transfer mask and positive-frequency band of the [arrival proof](../Arrival/README.md). Let the moving label start at 0. The center's label is the bit 0 or 1 chosen at the beginning of the test. At the end measure the binary effect “particle in the specified cube and label 1”. On the band this is the compression of the position effect times the label projector. A miss reports 0. The incoming packet state is identical for both choices. This test concerns the interaction law on new preparations, beyond the exact trajectory of the recorder.

## 2. A complete short exchange

Use the $M=10^{13}$ packet with its nominal center passing $19.5\times10^{-6}$ from the origin, along an axis transverse to this offset, at the window midpoint near $z=3/8$. The full gate width $10^{-5}$ in $z$ gives conformal duration at most $t_c=10^{-5}/9$, since $b^2/(v+2)^2$ decreases from $1/9$. Use a cube centered on the nominal packet with half-width $17\times10^{-6}$. The [same tail proof](../Arrival/README.md) with this strip width gives outside norm below $4\times10^{-6}=\epsilon$ at every gate time.

Even allowing motion at light speed over half the gate, the whole cube remains inside the $50\times10^{-6}$ plateau. Yet the nearest final cube point is at least $19.5\times10^{-6}-17\times10^{-6}-t_c/2>t_c$ from the origin. A light signal from the input cannot reach the readout.

In the spin-only reference the labels swap. The direct mask costs at most $\pi\epsilon$ in state norm by the integrated-generator estimate. Include the joint scalar interactions with the free interaction-picture vacuum at the start. There is no signal pulse. The [seven-term estimate](../Recorder.md) at zero coherent amplitude adds less than $10^{-9}$ for this two-slot test. The norm in the undesired output sector, counting the possible missed packet as failure, is bounded by $(1+\pi)\epsilon+10^{-9}$. Its square is below $3\times10^{-10}$. Thus the input-dependent difference exceeds $1-6\times10^{-10}$. Any local implementation with the two assignments must incur probability error above $0.4999999997$ on at least one input.

## 3. More time removes this obstruction at the endpoints

Reserve a conformal half-duration $0.00070$ on either side of each nominal crossing. Use a mask equal to one through $0.00060$, zero outside $0.000625$. Convert the endpoints to $z$ and use the original normalized pulse on that interval. Its width is larger than the old lower bound. The center stays within $(25/32)\cdot0.00070$ of the port and the packet cube adds under $0.0000434$. The same error bounds apply. The [schedule](../Arrival/README.md) leaves the needed slack before and after each crossing, and $0.0014<1/400$ keeps successive contacts on one wire separate. At speed 0.95 each half permits travel over the full port radius.

## 4. The same generator still fails inside the longer window

Consider just the central $1/200$ of the longer **$z$ window**. Prepare the two label choices at the start of this slice, with a freely propagated packet centered at offset $0.0004$ at slice midpoint. The background has $1/225\le d\eta/dz\le1/9$, where $\eta$ is conformal time. Thus the whole $z$ width is at most $225\cdot0.0014$. Light crosses at most 0.000175 in the selected slice. The standard packet cube of half-width $1/40000$ stays inside the new plateau and finishes beyond this light cone even allowing the maximum center motion. Its outside norm is below $8\times10^{-17}$.

The central slice contains a fraction $f>1/100$ of the pulse area. The reference evolution is a partial exchange generated by $(I-\mathrm{SWAP})/2$. With opposite labels the transition probability is $\sin^2(\pi f/2)\ge f^2$. With identical labels it is zero. Thus the two outputs differ by more than $0.00009999$ in probability after allowing for the packet miss and the same field and mask estimates. The [formal calculation](Signal.lean) gives uniform error greater than $0.000049995$ for every input-independent replacement and a sharper bound using the actual integral. This slice argument requires the ability to initialize the state or intervene at that intermediate time. If only a complete regional channel is specified, there is no claim about its microscopic behavior inside that channel.

**Consequence.** A longer deadline does not make this generator spatially local. The [ordered-guide design](../Guide/README.md) removes these timed carrier SWAP operators altogether. It still has other finite-region and regulator assumptions. Those require their own tests.
