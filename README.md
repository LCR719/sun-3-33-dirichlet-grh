# Sun’s Conjecture 3.33 under Dirichlet GRH

**Lumen C. Rayne** · 29 December 2026

*Written on the 14th anniversary of Zhi-Wei Sun’s Conjecture 3.33 (29 December 2012).*

[**Read the paper in English (PDF)**](Sun333.pdf) · [中文稿 (PDF)](Sun333-zh.pdf) · [Python verification](Sun333_check.py)

**Can a nonsquare look like a square modulo every prime between $n$ and $2n$?**

Assuming the generalized Riemann hypothesis for Dirichlet $L$-functions, the answer is **no**. For example, $10$ is a square modulo $13$ because $6^2\equiv10\pmod{13}$, but it is a nonsquare modulo $11$.

This AI-assisted draft gives a conditional argument for all four assertions of [Zhi-Wei Sun’s Conjecture 3.33, p. 17](https://arxiv.org/pdf/1211.1588v29#page=17). It has not been peer reviewed or formally verified. No claim of priority is made. Corrections and references to earlier proofs are welcome.

[Sun’s MathOverflow question on part (ii)](https://mathoverflow.net/questions/332147)

## The four assertions

In each row, there should be a prime $n<p<2n$ with the specified Legendre symbol. The prime may differ from row to row.

| Part | Integers covered | Numerator $a$ | Required sign of $(a/p)$ |
| --- | --- | --- | --- |
| (i) A | $n>8$ except $14$ | $n$ | $+1$ |
| (i) B | Every positive nonsquare $n$ | $n$ | $-1$ |
| (ii) A | $n>5$ | $2n$ | $+1$ |
| (ii) B | $n>6$ | $-n$ | $-1$ |

## Argument for $n\ge 100000$

Fix a row. If $a$ is an integer square, only the positive sign is required. Bertrand’s postulate supplies an odd prime in the open interval, and no such prime divides $2a$.

Otherwise write $a=db^2$ with $d$ signed and squarefree. The quadratic field $K=\mathbb Q(\sqrt d)$ has discriminant $D=d$ or $4d$, so $|D|\le 4|a|\le 8n$. Every prime in our interval is unramified, and its splitting sign is $(D/p)=(a/p)$. The factorization $\zeta_K(s)=\zeta(s)L(s,\chi_D)$ supplies the required zero condition from Dirichlet GRH.

Let $P_\varepsilon(x)$ count unramified rational primes up to $x$ with Frobenius sign $\varepsilon$ in $K$ (split for $+1$, inert for $-1$). Fix **the same field** at both endpoints. Write $I(x)=\int_2^x du/\log u$, with natural logarithms. The second inequality in [Grenié and Molteni, Corollary 1.2, p. 3](https://arxiv.org/pdf/1709.07609#page=3) applies with group order 2, conjugacy class size 1 and field degree 2. For $x=n,2n$ and $t=\log x$ it gives

$$
\left|2P_\varepsilon(x)-I(x)\right|
\le \sqrt{x}\left[
\left(\frac{1}{2\pi}+\frac{3}{t}\right)\log |D|
+2\left(\frac{t}{8\pi}+\frac{1}{4\pi}+\frac{6}{t}\right)
\right].
$$

Since $t>11$, we have $\log |D|\le t+\log 8<6t/5$ and $1/(2\pi)+3/t<4/9$. The second term in brackets divided by $t$ is less than $1/12+1/66+12/121<1/5$. Thus the bracket is less than $(8/15+1/5)t<3t/4$.

Set $L=\log(2n)$. The integral over the interval is at least $n/L$. Combining the two error bounds and using $3(1+\sqrt{2})/4<2$ gives

$$
2\big(P_\varepsilon(2n)-P_\varepsilon(n)\big) > \frac{n}{L}-2\sqrt{n}\cdot L
=\frac{\sqrt{n}}{L}\big(\sqrt{n}-2L^2\big)>0.
$$

The last inequality holds at $n=100000$ since $\log(200000)<12.5$ and $312.5<\sqrt{100000}$. It persists because $\sqrt{n}/\log^2(2n)$ increases when $\log(2n)>4$. The endpoint $2n$ is composite. Hence each required sign occurs in the open interval.

## Reproduce the finite check

Run the following with Python 3.8 or later. Only the standard library is needed.

~~~sh
python Sun333_check.py
~~~

The program sieves the primes up to 200000 and applies Euler’s criterion using integer modular exponentiation. It checks all $2\le n<100000$, skipping squares only for (i) B. These are the complete sets of missing witnesses in that expanded range.

| Part | Values tested | Missing witnesses at $n$ |
| --- | ---: | --- |
| (i) A | 99,998 | 2, 3, 5, 6, 7, 8, 14 |
| (i) B | 99,683 | None |
| (ii) A | 99,998 | 5 |
| (ii) B | 99,998 | 2, 5, 6 |

All missing witnesses lie outside the corresponding assertion. The computation covers only the finite range. The argument above handles all larger integers under Dirichlet GRH.
