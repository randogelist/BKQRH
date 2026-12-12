# From the prime-pair definition to the conditional theorem

Use the notation of the [BKQRH definition](README.md). Write $\mathcal O$ for the assertion that $\zeta(2k+1)$ is irrational for every integer $k\ge1$. We prove

$$
\mathrm{BKQRH}\ \Longleftrightarrow\ \mathrm{RH}_{\zeta}\land\mathcal O.
$$

The proof evaluates the coefficients in both arithmetic cases, then uses a zero of a one-parameter family inside a fixed disk. It assumes neither case for any unknown odd zeta value.

## The prime-pair limits

Fix $k,n\ge1$, write $g=2k+1$, $\alpha=\zeta(g)$ and $P_k(x)=x^{3k-1}(x-1)$. We claim

$$
c_k(n)=
\begin{cases}
1/n & \alpha\notin\mathbb Q,\\
1   & \alpha\in\mathbb Q.
\end{cases}
$$

**Step 1. Reduce to a polynomial phase.** Euler–Maclaurin summation at the lower endpoint $p$ gives

$$
\sum_{m=p}^{\infty}m^{-g}
=\sum_{h=0}^{k} b_h p^{-2k-h}+O_k(p^{-3k-1}).
$$

Here $b_0=1/(2k)$, $b_1=1/2$, $b_{2r}=B_{2r}(g)_{2r-1}/(2r)!$ for $r\ge1$, and the remaining odd coefficients vanish. The $B_{2r}$ are Bernoulli numbers and $(g)_a$ is the rising factorial. To obtain the error, carry the expansion through the first even index beyond $k$ and bound its term and the integral remainder together.

Multiplication by $P_k(p)$ now yields

$$
t_k(p)=\alpha P_k(p)-E_k(p)+O_k(p^{-1}),
\qquad
E_k(x)=(x-1)\sum_{h=0}^{k-1} b_h x^{k-1-h}+b_k.
$$

In particular $E_k$ is rational of degree at most $k$. The error vanishes in averages against continuous functions on the circle as the total weight tends to infinity.

**Step 2. Take the inner limit at fixed $j$.** The weight has the uniformly convergent expansion

$$
W_k(p)=\sum_{h\ge1}(1-g^{-5})g^{-5(h-1)}
\mathbf 1_{g^h\mid p-1}.
$$

Each level restricts the primes to $1$ modulo $L_h=\operatorname{lcm}(j!,g^h)$. If $\pi(X)$ counts all primes up to $X$, the prime number theorem for fixed progressions gives

$$
\lim_{X\to\infty}\frac{Z_{k,j}(X)}{\pi(X)}
=\sum_{h\ge1}\frac{(1-g^{-5})g^{-5(h-1)}}{\varphi(L_h)}>0.
$$

For bounded tests the geometric tail bounds the error uniformly after division by $\pi(X)$. Thus levelwise limits determine the normalized phase law.

- **Irrational case.** For any nonzero integer frequency $\ell$, the polynomial $\ell(\alpha P_k-E_k)$ has irrational leading coefficient. A finite additive Fourier expansion of the progression indicator adds only linear terms. Rhin's theorem on polynomial phases at primes therefore gives zero for each nonconstant Fourier mean. By Weyl's criterion the limiting phase law is uniform on the circle at every fixed $j$.
- **Rational case.** Choose a positive common denominator $D$ of the coefficients of $\alpha P_k-E_k$. At each level its phase is constant on residue classes modulo $\operatorname{lcm}(D,L_h)$, so the fixed-modulus prime number theorem gives a limiting law. For all sufficiently large $j$, $D\mid j!$. The phase on the selected progression is then constant modulo one, equal to $-E_k(1)$ because $P_k(1)=0$.

**Step 3. Take differences and then the outer limit.** The ordered pair average is the integral against two independent copies of the finite weighted law. Weak convergence passes to the product on the compact circle, and the difference kernel is continuous, with the $n=1$ convention from the definition. The difference of two independent uniform points is uniform. The difference of two identical point masses is concentrated at zero. Thus the respective kernel integrals are

$$
2\int_0^{1/2}(1-2x)^{n-1}\,dx=\frac1n,
\qquad 1.
$$

This proves the claim after taking $j\to\infty$. No effective choice of $j$ is required.

## Meromorphic continuation

All weights $a_k$ are positive. Geometric summation followed by telescoping gives

$$
\sum_{k\ge1}a_k
=\sum_{m\ge2}\frac1{m(m^2-1)}
=\frac12\sum_{m\ge2}\left(\frac1{m(m-1)}-\frac1{m(m+1)}\right)
=\frac14.
$$

Since $0\le c_k(n)\le1$, the series converges absolutely for $\Re s>2$. Substituting the coefficient evaluation gives

$$
\mathcal B(s)=\left(\frac14-\rho\right)\zeta(s)+\rho\,\zeta(s-1),
\qquad
\rho=\sum_{k:\,\zeta(2k+1)\in\mathbb Q}a_k.
$$

The right side continues $\mathcal B$ to the plane. Its only possible poles are at $1$ and $2$. The residue at $2$ is $\rho$, and positivity gives $\rho=0\iff\mathcal O$.

By Apéry's theorem the index $k=1$ contributes nothing to $\rho$. Consequently

$$
0\le \rho\le\sum_{k>1}a_k
=\sum_{m\ge2}\frac{m^{-2}}{m(m^2-1)}
<\frac14\sum_{m\ge2}\frac1{m(m^2-1)}
=\frac1{16}.
$$

Strictness holds because $m^{-2}<1/4$ for $m>2$. The parameter $d=4\rho$ therefore lies in $[0,1/4)$.

## The single-zero criterion

Consider $f_u(s)=(1-u)\zeta(s)+u\zeta(s-1)$ for $0\le u\le1/4$. The [disk lemma](DISK.md) gives exactly one simple zero $s(u)$ in $U=\{s:|s-(0.67+14.15i)|<0.22\}$. This disk lies strictly inside the critical strip. Its zero satisfies

$$
\Re s(0)=\frac12,
\qquad
\frac{20}{19}<\frac{d}{du}\Re s(u)<\frac{20}{11}.
$$

Because $4\mathcal B=f_d$, we have $s_B=s(d)$. If $\rho>0$, integration gives

$$
\frac{80}{19}\rho < \Re s_B-\frac12 < \frac{80}{11}\rho.
$$

Thus $\Re s_B=1/2$ if and only if $\rho=0$. One may also fix $s_0=s(0)$ first. Then $\mathcal B(s_0)=\rho\,\zeta(s_0-1)$ and the disk lemma gives $\zeta(s_0-1)\ne0$. It follows that

$$
s_B=s_0\quad\Longleftrightarrow\quad \mathcal B(s_0)=0
\quad\Longleftrightarrow\quad\mathcal O.
$$

The disk lemma locates the zero for every allowed parameter. It does not choose the actual parameter $d$.

## The full critical-strip statement

**Assume BKQRH.** Its quantifier includes $s_B$. Hence $\Re s_B=1/2$, so $\rho=0$ and $\mathcal O$ holds. Now $\mathcal B=\zeta/4$, and the same quantifier gives classical RH.

**Conversely, assume classical RH and $\mathcal O$.** Positivity and the coefficient calculation give $\rho=0$, so $\mathcal B=\zeta/4$. Classical RH puts every zero of $\mathcal B$ in the strip on the critical line. This proves BKQRH.

This equivalence leaves the conjecture open. No implication from classical RH alone to $\rho=0$ is claimed.

## Symmetric form

For an equivalent formulation set $E(s)=(s-1)(s-2)\mathcal B(s)$ and $\Xi_{\mathrm{BKQR}}(s)=E(s)E(1-s)$. Both functions are entire and the product satisfies

$$
\Xi_{\mathrm{BKQR}}(1-s)=\Xi_{\mathrm{BKQR}}(s),
\qquad
\Xi_{\mathrm{BKQR}}(1/2+it)=|E(1/2+it)|^2
\quad(t\in\mathbb R).
$$

The polynomial factors never vanish inside the strip. The product combines the zeros of $\mathcal B$ there with their reflections, so its critical-line statement is equivalent to BKQRH. Multiplicity doubles on the line. The symmetry comes from the product construction. No Euler product for the additive mixture is assumed.

## Classical inputs

- G. Rhin, *Sur la répartition modulo 1 des suites f(p)*, Acta Arithmetica **23** (1973), 217–248. Used for polynomial phases with irrational leading coefficient.
- R. Apéry, *Irrationalité de ζ(2) et ζ(3)*, Astérisque **61** (1979), 11–13. Used only for $\zeta(3)$ in the bound on $\rho$.
- The prime number theorem in fixed arithmetic progressions, Weyl's criterion, Euler–Maclaurin summation and the classical analytic theory of the Riemann zeta function.
