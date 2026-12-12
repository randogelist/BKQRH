# BKQRH

**BKQRH is an open conjecture.** Every zero of the function $\mathcal B$ in the open critical strip lies on the critical line.

$$
\boxed{\forall s\in\mathbb C,\quad
\bigl(0<\Re s<1\ \land\ \mathcal B(s)=0\bigr)
\ \Longrightarrow\ \Re s=\tfrac12.}
$$

The function is built from differences of finite harmonic sums sampled at primes. The [conditional theorem](PROOF.md) is

$$
\boxed{\mathrm{BKQRH}\ \Longleftrightarrow
\mathrm{RH}_{\zeta}\ \land
\bigl(\forall k\ge1,\ \zeta(2k+1)\notin\mathbb Q\bigr).}
$$

Here $\mathrm{RH}_{\zeta}$ is the classical Riemann hypothesis. In particular, BKQRH would imply the irrationality of $\zeta(7)$ and every other odd zeta value of order at least three.

## Definition of the function

### 1. Harmonic phases and weights

For an integer $k\ge1$ put $g=2k+1$. For every prime $p$, set

$$
t_k(p)=p^{3k-1}(p-1)\sum_{m=1}^{p-1}\frac{1}{m^g},
\qquad
W_k(p)=1-g^{-5v_g(p-1)}.
$$

Here $v_g(a)=\max\{h\ge0:g^h\mid a\}$ for positive integers $a$. The exponent uses the entire base $g$, including when $g$ is composite. At order seven, for instance, the multiplier of the harmonic sum is $p^8(p-1)$ and the base is $7$.

### 2. Prime-pair coefficients

Write $\lVert x\rVert=\min_{m\in\mathbb Z}|x-m|$. For each positive integer $j$ and real cutoff $X$, let

$$
\mathcal P_j(X)=\{p\le X:p\ \text{prime},\ p\equiv1\pmod{j!}\},
\qquad
Z_{k,j}(X)=\sum_{p\in\mathcal P_j(X)} W_k(p).
$$

For integers $n\ge1$ define

$$
c_k(n)=\lim_{j\to\infty}\lim_{X\to\infty}
\frac{\displaystyle\sum_{p,q\in\mathcal P_j(X)}
 W_k(p)W_k(q)
 \bigl(1-2\lVert t_k(p)-t_k(q)\rVert\bigr)^{n-1}}
 {Z_{k,j}(X)^2}.
$$

The sum includes all ordered pairs, including $p=q$. At $n=1$ the kernel is identically one. Use cutoffs with $Z_{k,j}(X)>0$, which holds for all sufficiently large $X$ at fixed $k,j$. Take **$X$ to infinity first**, with $j$ fixed. The finite averages are rational. No rate for a joint limit in $j,X$ is assumed.

### 3. Dirichlet series and continuation

Set $a_k=\sum_{m=2}^{\infty}m^{-(2k+1)}=\zeta(2k+1)-1$. Initially define

$$
\mathcal B(s)=\sum_{k\ge1}a_k\sum_{n\ge1}n^{1-s}c_k(n),
\qquad \Re s>2.
$$

The [coefficient calculation](PROOF.md#the-prime-pair-limits) proves existence of the limits and gives the unique meromorphic continuation

$$
\mathcal B(s)=\left(\frac14-\rho\right)\zeta(s)+\rho\,\zeta(s-1),
\qquad
\rho=\operatorname{Res}_{s=2}\mathcal B(s)
=\sum_{\substack{k\ge1\\ \zeta(2k+1)\in\mathbb Q}}a_k.
$$

This continuation defines the function in the strip. The formula for $\rho$ is a consequence of the prime-pair definition. The series defining $\mathcal B$ uses no input about which odd zeta values are irrational.

## One zero versus all zeros

Let $U=\{s:|s-(0.67+14.15i)|<0.22\}$. Both $\mathcal B$ and $\zeta$ have exactly one simple zero in $U$, denoted by $s_B$ and $s_0$, respectively. The [disk argument](DISK.md) gives

$$
\Re s_B=\tfrac12
\quad\Longleftrightarrow\quad s_B=s_0
\quad\Longleftrightarrow\quad
\forall k\ge1,\ \zeta(2k+1)\notin\mathbb Q.
$$

Whether $s_B$ lies on the line remains open. BKQRH imposes the line condition on **every** zero in the strip. The distinction accounts for the additional classical RH in the conditional theorem.

## Proofs and checks

- [Coefficient evaluation and conditional theorem](PROOF.md) derives the continuation, the single-zero criterion and the full equivalence.
- [Disk lemma](DISK.md) proves the zero count and bounds the horizontal displacement.
- [Integer arithmetic check](verify_disk.py) reproduces the finite estimates in the disk lemma. It does not evaluate $\rho$ or decide BKQRH.
- [B-Tier index](BKQRH_B-TIER.txt) records the dependencies and evidence status.

The arguments are on paper. No Lean verification is claimed.
