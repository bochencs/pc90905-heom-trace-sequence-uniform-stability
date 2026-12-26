# Uniform stability of the full bosonic hierarchy in trace-sequence norm

Solution to OpenPhysics Commons problem PC-90905 (issue #7926).

## 1. Statement

Both questions have affirmative answers. Label the exponential modes by $j=1,\ldots,N$ and their baths by $b(j)$. On the finite-dimensional system let $H,q_b$ be Hermitian. Write
\[
 L_b X=q_bX,\qquad R_b X=Xq_b,\qquad K X=-i[H,X].
\]
Take $\gamma_j$ with $g_j=\operatorname{Re}\gamma_j>0$, and suppose that for $t\ge0$
\[
 C_b(t)=\sum_{j:b(j)=b}d_j e^{-\gamma_jt},\qquad
 C_b(t)^*=\sum_{j:b(j)=b}e_j e^{-\gamma_jt}.
\]
Assume $C_b(-t)=C_b(t)^*$ and the Fourier transform of this extension is nonnegative, as in the question. Fix any nonzero constants $c_j$ and put
\[
 A_j=c_j(L_{b(j)}-R_{b(j)}),\qquad
 D_j=(-d_j L_{b(j)}+e_j R_{b(j)})/c_j .
\]
In particular one may use the prescribed balanced magnitudes and phases. Let $\epsilon_j$ denote the $j$th unit multi-index. On the space $\mathcal X$ with norm
$\|x\|_{\mathcal X}=\sum_{n\in\mathbb N_0^N}\|x_n\|_{\rm tr}$ define
\[
 (\mathcal L x)_n=(K-n\cdot\gamma)x_n
   +\sum_j\left(\sqrt{n_j+1}\,A_j x_{n+\epsilon_j}
                    +\sqrt{n_j}\,D_j x_{n-\epsilon_j}\right),          \tag{1}
\]
omitting negative indices. Use the maximal domain specified by $\mathcal Lx\in\mathcal X$.

**Theorem.** The operator (1) generates a $C_0$-semigroup $T(t)$ and
\[
 \sup_{t\ge0}\|T(t)\|_{\mathcal X\to\mathcal X}
 \le\prod_{j=1}^N\Phi(a_j)\Phi(b_j),
 \quad \Phi(r)=\sum_{l\ge0}\frac{r^l}{\sqrt{l!}},
 \quad a_j=\frac{2|c_j|\|q_{b(j)}\|}{g_j},\quad
 b_j=\frac{(|d_j|+|e_j|)\|q_{b(j)}\|}{|c_j|g_j}.                     \tag{2}
\]
The norms in the constants are the system operator norms. For the balanced choice $a_j=b_j$. In particular the spectrum of $\mathcal L$ is contained in the closed left half-plane. Moreover $T(t)$ is compact for each $t>0$.

The estimate controls arbitrary initial auxiliary operators. The proof never transfers a trace norm through an unbounded change of representation. We sort each matrix entry of the propagator by the hierarchy quanta entering or leaving at its two ends. Internal pairs then sum to a physical Gaussian evolution with prescribed system insertions. Its norm estimate is independent of the length of the time interval. Damping controls all remaining factors.

If every expansion is empty, $N=0$ and the hierarchy reduces to finite-dimensional unitary conjugation. All conclusions hold with the empty product equal to one. Henceforth assume $N>0$.

## 2. The semigroup and its domain

Let $S(t)$ be the free diagonal evolution, with blocks $e^{-n\cdot\gamma t}e^{tK}$, and let $V$ denote the off-diagonal part of (1). From input supported at $m$, use the time-ordered series
\[
 S(t)+\sum_{r\ge1}\int_{0<s_1<\cdots<s_r<t}
       S(t-s_r)V S(s_r-s_{r-1})\cdots V S(s_1)\,ds_1\cdots ds_r .         \tag{3}
\]
For $r=1$ there is just one $V$. A site operator $e^{tK}$ is unitary conjugation. The sum of the norms over all paths of $r$ hierarchy jumps, including the simplex volume, is at most
\[
 \frac{(Mt)^r}{r!}\sqrt{\frac{(|m|+r)!}{|m|!}},\qquad
 M=\sum_j\big(\|A_j\|_{{\rm tr}\to{\rm tr}}
                     +\|D_j\|_{{\rm tr}\to{\rm tr}}\big),\qquad
 |m|=\sum_j m_j.
\]
Indeed at jump $l$ every square root is at most $\sqrt{|m|+l}$. This bound is summable on bounded times even after multiplication by $(1+|m|+r)^k$ for any fixed integer $k$. Thus on finite inputs (3) defines a continuous orbit and satisfies the free variation-of-constants equation in every coordinate. In particular the derivative at zero in $\mathcal X$ is (1).

Sections 3–5 prove (2) for the columns of (3). Here are the consequences, so the domain issue can be settled independently. The column bound extends (3) to uniformly bounded maps on $\mathcal X$ by summation. Strong continuity follows by approximation with finite inputs. To obtain the semigroup identity on a column, split every simplex at the intermediate time and sum over the intermediate index. This rearrangement is absolutely convergent by the displayed path estimate on the combined interval. Extend by density. The coordinate integral equation also passes to all inputs by density, since each coordinate involves only finitely many neighbors. Hence the generator is contained in the maximal operator (1).

Conversely put $g=\min_j g_j>0$. For $x$ in the maximal domain, summing the triangle inequalities in (1) for $|n|\le l$ gives
\[
 g\sum_{|n|\le l}|n|\|x_n\|_{\rm tr}
 \le \|\mathcal L x\|_{\mathcal X}+\|K\|\|x\|_{\mathcal X}
       + M\sum_{|n|\le l+1}\sqrt{1+|n|}\,\|x_n\|_{\rm tr}.             \tag{4}
\]

Absorb the terms through $l$ using $M\sqrt{1+k}\le gk/2+C$. Along an unbounded sequence of $l$ the last shell satisfies $\sqrt{l+2}\sum_{|n|=l+1}\|x_n\|_{\rm tr}\to0$, since the shell masses are summable. Thus $\sum_n|n|\|x_n\|_{\rm tr}<\infty$. This condition also suffices for the maximal domain by the same column estimates. Cutting off high tiers therefore approximates $x$ in graph norm. The generator is closed and agrees with (1) on finite inputs. This proves equality with the maximal operator once the uniform bound is established.

## 3. Internal pairs in the presence of insertions

Fix any finite list of ordered times in $[0,t]$ at which we insert system maps $U_i$, each a linear combination of left and right multiplications. For such a map use a bound $u_i$ equal to the sum of the operator norms of its multipliers, with scalar coefficients absorbed. This bounds the trace norm as a map even when tensored with the identity on any environment. In particular take $g_j a_j$ for $A_j$ and $g_j b_j$ for $D_j$.

Define the internal series as follows. In addition to these fixed insertions, integrate any even number $2r$ of ordered events in $[0,t]$. Sum over pairings of these events. For each pair $s<s'$ choose a mode $j$ and put $D_j$ at $s$, $A_j$ at $s'$, multiplying by $e^{-\gamma_j(s'-s)}$. Sum the mode labels independently. Use free system conjugation between successive events and insertions in chronological order, latest map on the left. The term with no events includes all fixed insertions.

**Lemma.** This internal series is absolutely convergent and its sum has trace-to-trace norm at most $\prod_i u_i$.

**Proof.** Absolute convergence at fixed time follows from $(2r-1)!!$ pairings, simplex volume $t^{2r}/(2r)!$, and a fixed norm bound per pair after summing the modes. This alone is inadequate as $t$ increases.

By the Fourier assumption there is a continuous family of vectors $v_b(s)$ in a Hilbert space (inner product linear in its second argument) with
\[
       \langle v_b(s'),v_{b'}(s)\rangle
                      =\delta_{bb'} C_b(s'-s).
\]
Indeed take orthogonal summands $L^2(\mathbb R,J_b(\omega)d\omega/(2\pi))$ with $v_b(s)(\omega)=e^{i\omega s}$. Here $J_b$ is the two-sided transform in the question. It is integrable: the rational expression has no real poles and the order $1/\omega$ term cancels since $C_b(0)$ is real. Fourier inversion and dominated convergence give the assertion.

Take the symmetric Fock space over the sum of these spaces, restricted to particle sectors $0,\ldots,p$. Write $\Omega$ for its vacuum. Let $B_b(s)$ be creation with $v_b(s)$ plus its adjoint, compressed to these sectors. These are norm-continuous bounded self-adjoint operators at fixed $p$. Run unitary conjugation on system and environment with Hamiltonian
\[
                   H\otimes I+\sum_b q_b\otimes B_b(s).
\]
Insert $U_i\otimes{\rm id}$ at the prescribed points, start from $X\otimes|\Omega\rangle\langle\Omega|$, and trace the environment at the end. The resulting map has norm at most $\prod_i u_i$ on all complex matrices. In fact partial trace contracts the trace norm by duality with $Y\mapsto Y\otimes I$, and the conjugations are isometries.

Expand the interaction in its time-ordered series, keeping the insertions. For each bath vertex choose the left or right side of the commutator, with scalar $-i$ or $+i$ respectively. The environment trace becomes a vacuum expectation of a word. All right multiplications appear in order of increasing time, followed by all left multiplications in decreasing time. For fixed word length the vacuum expectation agrees for sufficiently large $p$ with the sum over all pairings of products of inner products, in the word order.

Here is a direct justification including the necessary domination. Read from the right of the word, creating a new vector or annihilating one currently present. On a product of creation operators applied to $\Omega$, an annihilator removes one of the created vectors and multiplies by its inner product against the annihilating vector, summed over all choices. This follows from the canonical commutation relation on the full finite-particle core. Compression only discards branches exceeding $p$ open vectors at an intermediate step. A vacuum contribution ends with no open vector. Hence odd words vanish and the absolute value for length $2r$ is at most $(2r-1)!!\,(\max_b C_b(0))^r$ uniformly in $p$. The expansion is dominated by a constant times a convergent series $\sum_r (C t^2)^r/r!$ even after summing bath and side labels. We may pass to the limit in the reduced map.

For a pair $s<s'$ in this limit the bath label must agree. If the earlier vertex is on the left, the later field is to its left in the vacuum word, regardless of the later side. The scalar contraction is then $C_b(s'-s)$. If the earlier vertex is on the right it is $C_b(s'-s)^*$. Including the two commutator signs, the factors at the two times are therefore
\[
 (L_b-R_b)_{s'}\quad\text{and}\quad
             (-C_b(s'-s)L_b+C_b(s'-s)^*R_b)_s .
\]

The subscript specifies the position in the time-ordered system product. No system operators are commuted. Expanding the two correlations as finite sums gives exactly the sum of $(A_j)_{s'}(D_j)_s e^{-\gamma_j(s'-s)}$ over modes with $b(j)=b$. This identifies the limiting reduced map with the internal series. The trace-norm bound passes to the limit, proving the lemma.

## 4. Entries with general boundary data

Write $n!=\prod_j n_j!$. Consider the block from input $m$ to output $n$ in (3). For each color $j$, begin with $m_j$ distinguishable objects. A creation adds one new object, labeled by the event. An annihilation removes any one of the live objects of this color. Resolve each path in (3) into these histories. Its product of square roots equals $\sqrt{n!/m!}$ times the number of histories. Indeed a creation from height $h$ contributes $\sqrt{(h+1)!/h!}$, and an annihilation from $h$ contributes $h\sqrt{(h-1)!/h!}$. The factorials telescope, and the factors $h$ count the choices.

Each live object accumulates a scalar $e^{-\gamma_j\Delta}$ for its lifetime $\Delta$. Let $k_j$ denote the number of initial objects still alive at time $t$. The histories now have four kinds of contributions for each color.

* The $k_j$ survivors contribute $e^{-\gamma_j t k_j}$.
* The $m_j-k_j$ removals of initial objects at times $u$ contribute insertions $e^{-\gamma_j u}A_j$.
* The $n_j-k_j$ creations surviving to the end at times $v$ contribute insertions $e^{-\gamma_j(t-v)}D_j$.
* Each remaining object pairs a creation and a later removal. These pairs contribute precisely the internal events of Section 3.

For fixed ordered external events there are $m!/k!$ ways to choose the initial objects removed, in order. There is no labeling of the terminal objects. Every internal pairing, with each earlier vertex a creation and each later one a removal of the same color, is admissible for every interleaving with these external events. The paired object is present when removed, and each initial object is used at most once. Conversely this specification recovers a unique history. Thus the net prefactor is $\sqrt{n!m!}/k!$. The rearrangement is justified by absolute convergence of the column series, since resolving the positive square roots into histories preserves the absolute majorant.

Fix $k$ and the external event times. Sum over the internal events **before** taking the norm. The lemma bounds the resulting map by the product of the external norms, including the scalar lifetime factors. Set $r_j=e^{-g_jt}$. One removal integrates to $a_j(1-r_j)$ in this bound, and one creation integrates to $b_j(1-r_j)$. Summing the time orderings amounts to integrating the cube with times ordered within each external type and color. The scalar integrand is symmetric within each such group. Dividing by their factorials gives
\[
 \|T_{nm}(t)\|_{{\rm tr}\to{\rm tr}}
 \le
 \prod_{j=1}^N\sum_{k=0}^{\min(n_j,m_j)}
 \frac{\sqrt{n_j!m_j!}}{k!}r_j^k
 \frac{[a_j(1-r_j)]^{m_j-k}}{(m_j-k)!}
 \frac{[b_j(1-r_j)]^{n_j-k}}{(n_j-k)!}.                              \tag{5}
\]
In particular no exponential in $t$ from closed pairs remains.

## 5. A uniform row and column bound

For $0\le r\le1$, $x\ge0$, put $V_x(r)_{hk}=0$ when $h<k$ and otherwise set
\[
 V_x(r)_{hk}=\sqrt{\frac{h!}{k!}}\,r^{k/2}
                 \frac{[x(1-r)]^{h-k}}{(h-k)!}
  =\sqrt{\binom hk r^k(1-r)^{h-k}}\,
                 \frac{[x\sqrt{1-r}]^{h-k}}{\sqrt{(h-k)!}}.              \tag{6}
\]
Use continuous endpoint values. The first square root on the right is at most one by the binomial theorem. Hence every row sum and every column sum is at most $\Phi(x\sqrt{1-r})\le\Phi(x)<\infty$. The factor in (5) for mode $j$ is the $(n_j,m_j)$ entry of
\[
                 V_{b_j}(r_j)V_{a_j}(r_j)^{\mathsf T}.
\]
Products and tensor products of these nonnegative matrices give the bound (2) on every column sum of the block norms. Section 2 now applies. For $\operatorname{Re}z>0$, the Laplace integral of $e^{-zt}T(t)$ is the resolvent $(z-\mathcal L)^{-1}$ with norm bounded by the right side of (2) divided by $\operatorname{Re}z$. This answers both questions.

## 6. Compactness and invariance under a change of scale

For fixed $t>0$ choose $\tau>0$ such that $e^{2\tau}r_j<1$ for each mode. In (6) one has
\[
 e^{\tau h} V_x(r)_{hk}
 = V_{x e^\tau(1-r)/(1-e^{2\tau}r)}(e^{2\tau}r)_{hk}.
\]
Consequently (5) gives a finite bound on the column sums even with each block norm multiplied by $e^{\tau(|n|+|m|)}$. Cutting the output off above tier $l$ thus incurs operator norm error $O_t(e^{-\tau l})$. This proves compactness for positive times. The resolvent is compact as well. Indeed the part of the Laplace integral from $\delta$ to infinity factors through $T(\delta)$, and the omitted part tends to zero in norm as $\delta\downarrow0$.

Although changing the magnitudes of the $c_j$ may change the topology, it does not change the spectrum or algebraic multiplicities in this finite-mode setting. To see this, compact resolvent implies that each spectral point is an isolated eigenvalue of finite algebraic multiplicity. On its generalized eigenspace $T(t)$ acts as an invertible matrix exponential for every $t$. Given any $\tau>0$, choose $t$ large enough that $\max_j e^{2\tau}r_j<1$. The weighted estimate just proved shows that every vector in that eigenspace belongs to $\ell^1(e^{\tau|n|})$ for **every** $\tau$. Under $c_j\mapsto\kappa_j c_j$ the coordinate transformation $x_n\mapsto(\prod_j\kappa_j^{-n_j})x_n$ therefore takes each Jordan chain into the maximal domain of the new generator and intertwines (1) there. Applying the same observation to the inverse gives the claim.

Finally the continuous functional $x\mapsto\operatorname{Tr}x_0$ annihilates the range of (1), so $0$ is in the spectrum. Every imaginary-axis eigenvalue is semisimple by (2), since a nontrivial Jordan block would produce polynomial growth. The estimate does not imply uniqueness of a stationary state, or unconditional stability for a prescribed finite truncation.


## References

- V. Vadimov, *On truncations of hierarchical equations of motion for finite-dimensional systems*, SciPost Phys. Core **9**, 062 (2026), [arXiv:2604.22568](https://arxiv.org/abs/2604.22568).
- K. Müller and W. T. Strunz, *One-to-one correspondence between hierarchical equations of motion and pseudomodes for open quantum system dynamics*, [arXiv:2604.06466](https://arxiv.org/abs/2604.06466) (2026).
- M. Krug and J. Stockburger, *On stability issues of the HEOM method*, Eur. Phys. J. Spec. Top. **232**(20--22), 3219 (2023).
- H. Debecker, J. Martin, and F. Damanet, *Spectral theory of non-Markovian dissipative phase transitions*, [arXiv:2410.18990](https://arxiv.org/abs/2410.18990) (2024).
