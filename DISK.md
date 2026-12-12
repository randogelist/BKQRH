# A simple zero in the critical strip

**Lemma.** Put $c=0.67+14.15i$ and $U=\{s:|s-c|<0.22\}$. For every real $0\le u\le1/4$ the function

$$
f_u(s)=(1-u)\zeta(s)+u\zeta(s-1)
$$

has exactly one zero $s(u)$ in $U$, counted with multiplicity. For $\beta(u)=\Re s(u)$,

$$
\beta(0)=\tfrac12,\qquad \frac{20}{19}<\beta'(u)<\frac{20}{11}.
$$

The proof uses the functional equation of $\zeta$ only to locate the initial zero on the line. It needs no table of zeros and assumes no RH. The [finite check](verify_disk.py) uses integers throughout. All terminating decimals below are exact rationals.

## Proof from two disk bounds

Define $D(s)=\zeta(s)-\zeta(s-1)$ and $H(s)=\zeta(s)/D(s)$. The estimates [proved below](#derivation-of-the-bounds) give a polynomial $P(z)=\sum_{r=0}^{4}P_r z^r$ satisfying

$$
\begin{aligned}
|z|\le0.25\quad &\Longrightarrow\quad
\Re D(c+z)>0.79,\quad |H(c+z)-P(z)|<0.00005,\\
|z|\le0.22\quad &\Longrightarrow\quad
|H'(c+z)-3/4|<1/5.
\end{aligned}
$$

**Count.** Since $f_u=D(H-u)$, it suffices to count the zeros of $H-u$. At radius $0.22$ the coefficient bounds give

$$
|P_0-u|<0.132,\quad
\sum_{r=2}^{4}|P_r|\,0.22^r<0.017,\quad
|P_1|>0.741.
$$

The first estimate follows by checking both endpoints in $u$ and using convexity. On $|z|=0.22$,

$$
|H(c+z)-u-P_1z|<0.132+0.017+0.00005<0.741\cdot0.22<|P_1z|.
$$

Rouché's theorem gives the same number of zeros as $P_1z$, namely one. This zero is simple.

**Initial location.** Write $z_0=s(0)-c$. Substitution gives

$$
|z_0+P_0/P_1|<(0.017+0.00005)/0.741<0.024,
\qquad |0.17-P_0/P_1|<0.016.
$$

Hence $|s(0)-(1/2+14.15i)|<0.04$. The Riemann functional equation and conjugation make $1-\overline{s(0)}$ a zero of $\zeta$ as well. This reflected point has distance less than $0.17+0.04<0.22$ from $c$. Uniqueness inside $U$ forces $\Re s(0)=1/2$.

**Motion of the zero.** The derivative bound ensures $H'\ne0$. At each $u$ the holomorphic inverse function theorem applies to $H(s(u))=u$. The local inverses agree along the interval by uniqueness, so $s'(u)=1/H'(s(u))$. Under inversion the disk $|w-3/4|<1/5$ maps to a disk whose real extremes are

$$
\frac1{3/4+1/5}=\frac{20}{19},
\qquad
\frac1{3/4-1/5}=\frac{20}{11}.
$$

Taking real parts proves the lemma, including one-sided derivatives at the endpoints. See the [application to BKQRH](PROOF.md#the-single-zero-criterion).

## Derivation of the bounds

Each table entry $(a,b)$ denotes the exact coefficient $(a+ib)/10^6$ of $z^r$ in one of three polynomials.

| $r$ | $A_r$ | $J_r$ | $P_r$ |
|---|---|---|---|
| 0 | (123345, 28618) | (1044326, 228622) | (118433, 1476) |
| 1 | (688090, 81694) | (−813382, −375688) | (741751, −40401) |
| 2 | (−271510, −87139) | (304401, 251085) | (310168, 55126) |
| 3 | (70233, 42412) | (−67997, −101331) | (75804, 23559) |
| 4 | (−12835, −13508) | (8093, 28633) | (13587, 5151) |

### Euler–Maclaurin error

Write $(w)_m=w(w+1)\cdots(w+m-1)$ and let $B_{2j}$ denote the Bernoulli numbers. Use the approximant

$$
M(w)=\sum_{n=1}^{15}n^{-w}
+16^{-w}\left[\frac12+\frac{16}{w-1}
+\sum_{j=1}^{6}\frac{B_{2j}(w)_{2j-1}}{(2j)!\,16^{2j-1}}\right].
$$

For either $w=c+z$ or $w=c-1+z$ with $|z|\le1/4$, we have $\Re w>-1$ and $|w+j|<20$ for $0\le j\le11$. The periodic Bernoulli function of order 12 divided by $12!$ is bounded by $2\zeta(12)/(2\pi)^{12}$. The integral remainder therefore satisfies

$$
|\zeta(w)-M(w)|
\le\frac{4|(w)_{12}|16^{-\Re w-11}}{(2\pi)^{12}(\Re w+11)}
\le\frac{4\cdot256}{10}\left(\frac{20}{96}\right)^{12}<10^{-6}.
$$

### Taylor error

On the larger disk $|z|\le3/2$, both approximants are holomorphic, $\Re w>-2$, $|w-1|>12$ and $|w+j|<21$ for $0\le j\le10$. The bound $|B_{2j}|/(2j)!\le4/(2\pi)^{2j}$ puts the modulus of the square bracket in $M$ below

$$
\frac12+\frac{16}{12}+\frac{64}{21}\sum_{j\ge1}\left(\frac{21}{96}\right)^{2j}<2.
$$

Thus $|M|<4608$ there. On $|z|\le1/4$, Cauchy's estimate bounds the Taylor tail after degree 12 by $4608(1/6)^{13}(6/5)<10^{-6}$ for each approximant.

### Coefficients and division

For $F(z)=M(c+z)$ and $W(z)=M(c+z)-M(c-1+z)$ the finite integer check gives

$$
\begin{aligned}
0\le r\le4 &: \quad |F_r-A_r|,\ |W_r-J_r|<2\cdot10^{-6},\\
5\le r\le12 &: \quad |F_r|,\ |W_r|<0.008.
\end{aligned}
$$

The total error on $|z|\le1/4$ for each of $A$ approximating $\zeta(c+z)$ and $J$ approximating $D(c+z)$ is at most

$$
2\cdot10^{-6}\frac43+\frac{0.008}{768}+4\cdot10^{-6}<0.00002.
$$

The last summand covers two Taylor tails and two Euler–Maclaurin errors. With $\lVert Q\rVert_r=\sum_m |Q_m|r^m$, the table gives

$$
\lVert J-J_0\rVert_{1/4}<0.251,\quad
\lVert P\rVert_{1/4}<0.326,\quad
\lVert A-PJ\rVert_{1/4}<0.000005.
$$

Consequently $\Re D(c+z)>1.044326-0.251-0.00002>0.79$ and

$$
|H(c+z)-P(z)|<
\frac{0.000005+0.00002(1+0.326)}{0.79}<0.00005.
$$

Finally $\lVert P'-3/4\rVert_{0.22}<0.193$. Cauchy's derivative estimate for $H(c+z)-P(z)$ on circles of radius $0.03$ gives $|H'(c+z)-3/4|<0.193+0.00005/0.03<1/5$ on $|z|\le0.22$.

## Reproducing the finite check

Run `python3 verify_disk.py` with Python 3.8 or later. No third-party package is needed. The script checks the finite coefficient comparisons and polynomial inequalities. The analytic tail estimates and the argument counting zeros are given above.

The script represents a complex number by a disk with center $(a+ib)/10^{36}$ and radius $r/10^{36}$ using the integer triple $(a,b,r)$. Multiplication propagates both linear errors and their product, then rounds the center outwards by allowing two units for the coordinate roundings.

- For $\log n=2\operatorname{arctanh} x$ with $x=(n-1)/(n+1)$, the first 400 odd terms cost at most 400 rounding units. The tail is at most $2(15/17)^{801}/(801(1-(15/17)^2))<10^{-36}$.
- For $n^{-w}$ at each center, the exponent $-w\log n/64$ has modulus below one. Approximate its exponential through degree 36 with tail at most $3/37!<10^{-36}$, then square six times.
- The expansions of $1/(w-1+z)$ and $n^{-z}$ at each center are kept through degree 12. Truncated products give the exact coefficients up to that degree with the stated disk enclosures. The polynomial $A-PJ$ has degree at most eight.
