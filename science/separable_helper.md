# Separable helper measurements and a two-use detector

[Science route](README.md) · [One-use counting optimum](product_measurements.md) · [Unrestricted capacity](capacity.md)

Consider the vacuum–one-photon input qubit and the same memoryless splitter, with received, inaccessible and collected fractions $`a,b,c`$ satisfying $`a+b+c=1`$, $`a>b>0`$ and $`c>0`$. The helper's only communication is a classical record sent to the receiver. Every outcome counts toward the unconditional rate.

An effect on the collected block $`D^n`$ is separable if it is a finite positive sum of tensor products of positive single-site effects. A finite POVM is separable when each effect is separable. For a measurable POVM we require separability of the effect of every measurable event. This includes local measurements with classical feedforward and revisits, using only local quantum ancillas. Locality is defined across collected uses, with unrestricted endpoint codes.

The exact capacity over this class is the photon-counting capacity. A joint detector on two collected qubits achieves a strictly higher rate throughout the interior:

```math
Q_{\rm sep}=Q_{\rm count}=\max_{0\le q\le 1}F(q)
\lt R_2(q_*)\le Q_{\rm meas},
```

where $`F(q)`$ is the [one-use counting rate](product_measurements.md#result-and-physical-meaning), $`q_*`$ is its interior maximizer, and $`R_2(q)`$ is the rate per original splitter use obtained by the detector below. Two sites are the smallest block that can beat the separable capacity. In the optical interpretation the detector requires coherence across different collected total photon numbers and thus a phase reference. The model leaves apparatus costs unpriced.

## Every separable POVM obeys the counting bound

The [one-use convexity proof](product_measurements.md#2-the-entropy-difference-is-convex) has a pointwise consequence. For any normalized qubit input and any rank-one helper effect $`M`$, let $`p`$ be its outcome probability and $`\Delta=S(B)-S(E)`$ its conditional marginal entropy difference. Writing $`u`$ for the vacuum component of the measurement row, that proof bounds the branch by $`p f(|u|^2/p)\le |u|^2 f(R)/R`$. The [comparison with a diagonal input](product_measurements.md#3-the-chord-is-bounded-by-counting-with-another-diagonal-input) then implies

```math
p\Delta\le Q_{\rm count}\langle 0|M|0\rangle .
```

A zero-probability outcome contributes zero. For the input vacuum the entropy difference is also zero. Otherwise the same chord and Rayleigh bound apply to the individual effect in isolation. Different block leaves can have unrelated local effects.

Take any finite separable block POVM and refine its effects into rank-one products by spectral decomposition of their positive local factors. The receiver can recover the old result by forgetting the added labels. For the refined effects $`M_x=\bigotimes_j M_{x,j}`$, the [copied-flag construction](capacity.md) gives a degradable channel, with coherent information $`S(B^n|X)-S(E^n|X)`$. At every leaf, the joint marginal on $`E^n`$ is obtained from that on $`B^n`$ by the product of the single-site degrading maps. Data processing contracts the total correlation, the relative entropy from a state to the product of its marginals. Subtracting the two total correlations yields

```math
I_c\le \sum_{i=1}^n\sum_x p_x \Delta_i(x),
\qquad
\Delta_i(x)=S(B_i)_x-S(E_i)_x .
```

For each pair of site and leaf, apply just the remote effects $`M_{x,-i}=\bigotimes_{j\ne i}M_{x,j}`$. Let $`\omega_{x,i}`$ be the unnormalized state on input $`A_i`$ produced by this contraction, with trace $`s_{x,i}`$. It is positive and has trace $`s_{x,i}=\mathrm{Tr}(\rho_{D_{-i}}M_{x,-i})`$ where $`\rho_{D_{-i}}`$ is the original state on the collected remote outputs. The remote effects commute with the splitter on site $`i`$, so the full leaf marginals on $`B_i,E_i`$ result from measuring $`M_{x,i}`$ on the normalized input $`\omega_{x,i}/s_{x,i}`$. This works for correlated inputs. Leaves with zero weight can be omitted. The pointwise bound implies

```math
p_x\Delta_i(x)\le Q_{\rm count}\,s_{x,i}\langle0|M_{x,i}|0\rangle .
```

The weights on the right sum to one separately at every site. Indeed, sandwiching the complete block POVM with vacuum at that site gives

```math
\sum_x \langle0|M_{x,i}|0\rangle M_{x,-i}=I_{D_{-i}},
\qquad
\sum_x s_{x,i}\langle0|M_{x,i}|0\rangle=1 .
```

Thus $`I_c\le nQ_{\rm count}`$. The [general-encoder argument](capacity.md) applies to each refined block channel, including encoder ancillas, and gives the operational converse. Independent counting attains the bound.

For a measurable record, fix a finite block and a finite message dimension. The space of receiver decoders is compact in diamond norm. Replace the measurable family of decoders by a finite diamond-norm net, assigning each record to the first decoder within tolerance. The assignment cells have separable effects, so their finite POVM obeys the same bound. Averaging the decoder replacement over the original record changes the output channel by at most the chosen tolerance in diamond norm. Let that tolerance tend to zero along a coding sequence. The reduction only uses effects of measurable events of the continuous record.

## A two-use detector improves the rate throughout the interior

Use independent diagonal input marginals $`\rho_q=\mathrm{diag}(1-q,q)`$ and repeat two-use blocks. Measure $`D_1D_2`$ in

```math
\left\{\frac{|00\rangle+|11\rangle}{\sqrt2},
\frac{|00\rangle-|11\rangle}{\sqrt2},
|01\rangle,\ |10\rangle\right\}.
```

The two mixed outcomes retain their signs, the splitting is unchanged, and the two single-click outcomes are the same as under independent counting. To compare the remaining outcomes, let $`v=aq`$ for the receiver and $`v=bq`$ for the inaccessible output. On each side define $`u=1-cq-v`$ and $`r=(cq)^2`$. Under counting, the no-click marginal on a site has weights $`u,v`$, and a click contributes a vacuum with weight $`cq`$. The double no-click branch therefore has matrix $`\mathrm{diag}(u^2,uv,uv,v^2)`$, and the double-click branch has vacuum weight $`r`$.

Each mixed outcome instead has half the matrix with the same middle entries $`uv,uv`$ and the corner block

```math
A_\pm=\begin{pmatrix}
u^2+r & \pm\sqrt r\,v\\
\pm\sqrt r\,v & v^2
\end{pmatrix}.
```

The off-diagonal element follows by contracting the two splitter amplitudes where both excitations reach the chosen output or both reach the helper. The other output is vacuum in both paths. Both signs have the same spectrum. The entropy contributions from the factors $`1/2`$ cancel between receiver and inaccessible sides because the outcome probabilities agree. The two middle weights also cancel when subtracting the counting comparison on each side. Write $`s(T)=-\mathrm{Tr}(T\log_2 T)`$ for positive matrices and $`s(t)=-t\log_2t`$ for scalars, extended continuously at zero.

For fixed $`w=u+v=1-cq`$ and $`r`$, put $`\ell=uv`$ and

```math
\delta(\ell)=s(A_+)-s(u^2)-s(v^2)-s(r).
```

The two matrices whose eigenvalues are compared, $`A_+\oplus0`$ and $`\mathrm{diag}(u^2,v^2,r)`$, have equal trace. Writing $`P(z)=(z+u^2)(z+v^2)=z^2+(w^2-2\ell)z+\ell^2`$, their shifted determinants are $`z[P(z)+rz]`$ and $`(z+r)P(z)`$. Integrating the logarithms of the eigenvalue factors gives

```math
\delta(\ell)=-\frac{1}{\ln2}\int_0^\infty
\ln\frac{(z+r)P(z)}{z[P(z)+rz]}\,dz .
```

For this identity integrate each $`\ln(z+t)`$ on a finite interval and send the endpoints to zero and infinity. Equal traces cancel the potentially divergent terms at infinity. The singularity at zero is logarithmic. With $`r,\ell>0`$, differentiating inside the integral is justified by a uniform integrable bound on compact subintervals of positive $`\ell`$. The derivative of the logarithm is $`2rz(\ell-z)/[P(z)(P(z)+rz)]`$. Both denominator polynomials obey $`P(\ell^2/z)=(\ell^2/z^2)P(z)`$, with the same substitution rule for $`P(z)+rz`$. Averaging the derivative integral with its change of variables $`z\mapsto\ell^2/z`$ gives

```math
\delta'(\ell)=\frac{r}{\ln2}\int_0^\infty
\frac{(z-\ell)^2}{P(z)[P(z)+rz]}\,dz>0 .
```

The two outputs give $`\ell_B=(aq)(1-q+bq)`$ and $`\ell_E=(bq)(1-q+aq)`$. Their difference is $`(a-b)q(1-q)>0`$ at every interior input. The gain per block is therefore $`\delta(\ell_B)-\delta(\ell_E)>0`$, and the gain per original use is half that value. The [counting proof](product_measurements.md#4-strict-collective-advantage-throughout-the-qubit-interior) gives an interior maximizer $`q_*`$, so this detector beats optimized counting with the same input. Every one-use POVM is separable across uses, proving minimality of the two-use measurement size. Ordinary quantum coding on repeated two-use flagged channels supplies the stated achievable rate. The optimal joint two-use rate and minimum apparatus coherence remain open.

## A certified two-use rate

For $`(a,b,c)=(1/5,2/25,18/25)`$ and input $`q=1/2`$, the [exact rational check](../checks/certify_two_use_detector.py) gives

```math
0.19382309\lt R_2(1/2)\lt 0.19382310,
\qquad
Q_{\rm sep}\lt0.18621044456572.
```

The check encloses the corner eigenvalues with rational square-root bounds and their entropies with the logarithm series from the original counting certificate. It evaluates the rate for the specified detector and input. The pointwise bound and the entropy integral establish the results for general blocks and parameters.

## Relation to previous results

[Smolin, Verstraete and Winter](https://arxiv.org/abs/quant-ph/0505038) give the collective environment-assistance coding mechanism used in the unrestricted benchmark. [Laustsen, Verstraete and van Enk](https://arxiv.org/abs/quant-ph/0206192) compare local and joint measurements for concurrence of assistance of prescribed states. The receiver here has an inaccessible residual loss port, and the objective is an asymptotic communication capacity optimized over arbitrary endpoint codes.

[Memarzadeh, Cafaro and Mancini](https://arxiv.org/abs/1004.0497) mix vacuum and two-photon environmental outcomes within one mode for one-use recovered fidelity with full environmental access. The [optical sister's two-photon detector](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/c3582795f208bfa287d53db2458ca710cefeb6f7/science/qubit_optical_bridge.md) uses that mechanism inside one optical mode to beat counting with inaccessible loss. Here each input remains a vacuum–one-photon qubit, and the detector mixes zero and two photons across two different collected uses. The converse identifies nonseparability across collected uses as the additional requirement for increasing the qubit rate.
