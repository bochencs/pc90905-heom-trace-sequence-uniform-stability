# PC-90905: Uniform Stability of the Full Bosonic Hierarchy in Trace-Sequence Norm

**Author:** Bo Chen (University of Hong Kong)

Complete affirmative resolution of both questions in OpenPhysics Commons problem **PC-90905** (uniform semigroup boundedness and spectral stability of the exact bosonic HEOM Liouvillian $\mathcal{L}$ on the $\ell^1$ trace-sequence space $\mathcal{X}_1 = \ell^1(\mathbb{N}_0^N; \mathcal{T}_1(\mathcal{H}_S))$ with its maximal domain).

## Main Result

For any finite-dimensional Hermitian system $(H, q_b)$ coupled to independent stationary Gaussian bosonic baths with physical ($J_b(\omega)\ge 0$) finite-exponential correlation functions ($\operatorname{Re}\gamma_j > 0$) and any nonzero mode scalings $c_j$ (in particular the canonical balanced scaling $|c_j| = \sqrt{(|d_j|+|e_j|)/2}$):

1. $\mathcal{L}$ on its maximal domain generates a uniformly bounded $C_0$-semigroup $T(t)$ satisfying
   $$\sup_{t \ge 0} \|T(t)\|_{\mathcal{X}\to\mathcal{X}} \le \prod_{j=1}^N \Phi(a_j)\Phi(b_j) < \infty, \qquad \Phi(r) = \sum_{l\ge 0} \frac{r^l}{\sqrt{l!}}.$$
2. Consequently $\sigma(\mathcal{L}) \subset \{z \in \mathbb{C} : \operatorname{Re} z \le 0\}$ with resolvent norm bounded by $\prod_j \Phi(a_j)\Phi(b_j) / \operatorname{Re} z$ on the open right half-plane.
3. For every $t > 0$, $T(t)$ is compact, $\mathcal{L}$ has compact resolvent, and its spectrum and algebraic multiplicities are invariant under nonzero mode-scaling changes.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper.tex` — Compiled manuscript and LaTeX source.
- `PROOF.md` — Full proof in Markdown.
- `paths.py` — Pure standard-library Python exact combinatorial check of the history-resolution identity across 196,605 two-mode initial data and jump words.
- `check_output.txt` — Recorded output of `python3 paths.py`.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI-assisted derivation and independent-review trajectory (27 events).
- `CITATION.cff` & `SHA256SUMS` — Citation metadata and file checksums.
