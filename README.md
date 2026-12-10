# The minimal recurrence for paths in a three-row grid

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A288527](https://oeis.org/A288527) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　3行格子で始点・終点が自由な無向単純路の総数は最小9次の漸化式に従う。

## Question and result

[OEIS A288527](https://oeis.org/A288527) records an empirical recurrence and a generating function for undirected simple paths with at least one edge in the grid graph $P_3 \square P_n$. Andrew Howroyd contributed the sequence on 10 June 2017 and Colin Barker gave the generating function on 11 June 2017. The endpoints are unrestricted. All vertices and edges retain their grid positions.

Let $a_n$ be the count, with $a_0=0$. We prove both formulas and establish that the recurrence has **least possible order nine** over the rationals, even allowing a finite initial exception. Define

$$
\begin{aligned}
P(x)&=3x+19x^2-57x^3+34x^4+43x^5-7x^6-13x^7-2x^8,\\
Q(x)&=(1-x)^3(1-2x-x^2)^2(1-3x-x^2).
\end{aligned}
$$

Then $\sum_{n\ge 0} a_n x^n=P(x)/Q(x)$. In particular $a_n=\sum_{i=1}^9 c_i a_{n-i}$ for $n\ge9$, with

$$
(c_1,\ldots,c_9)=(10,-37,59,-27,-25,21,5,-4,-1).
$$

This includes $n=9$ with the convention above. The first five nonzero counts are $3,49,322,1618,7119$.

## Encoding the frontier

Process columns from left to right. In each column choose any of the two vertical and three rightward edges. Each rightward edge ends in a temporary leaf, called a stub, until the next column is processed. Ignore unused vertices. Forbid cycles and degrees greater than two.

Every nonempty component is now a path. At the cut, each component with two stubs gives a pair of row indices, and one with one stub gives a singleton whose other endpoint is already final. A third singleton is impossible in any completion because final endpoints cannot disappear. A component with no stub can never meet another component. It must be the only one, in which case we enter the finished state and all future columns must be empty. An empty prefix and a finished path are distinct states.

Use rows 0, 1, 2 from the top down, with slashes separating components. The states, in order, up to top-bottom reflection, are

```text
E     F     0     0/1     0/12     0/2     01     02     1     02/1
```

Here E is empty and F is finished. Reflection gives a bijection of successor choices preserving their target orbits. Consequently each row of the transition matrix is computed from one representative. Edge choices reaching the same target orbit are all counted, so a path and its distinct reflection still contribute separately.

To check a transition, start with the three vertices of the new column, including incident incoming stubs in the degree count. Connect the two rows of each incoming pair by a virtual link for connectivity only. Each vertical edge joins two components unless its endpoints are already connected, in which case it creates a cycle. Count the outgoing stubs in the degrees as well. Discard degrees above two and apply the component rules above. This procedure preserves exactly the data needed for the following column. Every accepting history selects one nonempty connected acyclic edge set of maximum degree two and every such set determines exactly one history before grouping the states by reflection. In particular there is no choice of orientation.

For each of the 32 choices per unfinished state these rules give the following matrix $T$, with sources in rows. In the first row the three choices going directly to F are the three nonempty subsets of the vertical edges.

```text
1 3 6 4 2 3 2 1 3 0
0 1 0 0 0 0 0 0 0 0
0 3 2 3 1 2 0 0 1 0
0 1 0 1 0 1 0 0 0 0
0 1 1 1 1 1 0 0 0 0
0 1 0 2 0 1 0 0 0 0
0 2 3 1 1 1 1 1 1 0
0 3 4 2 0 0 2 1 2 1
0 3 2 2 0 2 0 0 1 0
0 2 2 2 0 0 0 0 0 1
```

## A finite identity for every length

Write $e_F$ for the unit column at F. The desired generating function is the E coordinate of $(I-xT)^{-1}e_F$, because $a_n=(T^n)_{E,F}$. Write $q_i=[x^i]Q(x)$. Start with $r_{-1}=0$ and compute $r_i=Tr_{i-1}+q_i e_F$ for $i=0,\ldots,9$. The ten rows below are $r_i$ transposed in order.

```text
  0   1   0  0  0   0   0   0   0   0
  3  -9   3  1  1   1   2   3   3   2
 19  28 -12 -7 -3  -6   2   2 -14  -8
-57 -31  10 15  0   8  -6  -8  20  10
 34  -4   8 -8  2   7  -3   7  -7  -2
 43  21 -11 -5  5 -13  14 -11  -5 -10
 -7   0   0  3 -3  -2  -6   6   0   0
-13  -5   2  1 -2   4  -2   0   2   6
 -2  -1   0  0  0   1  -1   1   1   2
  0   0   0  0  0   0   0   0   0   0
```

The final zero vector gives $(I-xT)\sum_{i=0}^8 r_i x^i=Q(x)e_F$. The E entries give $P(x)$, proving the identity. The remainders of $P$ modulo the three distinct factors of $Q$, in the displayed order, are $20$, $156-372x$ and $650-2142x$. The quadratics are irreducible over the rationals by discriminants 8 and 13. Thus the denominator is reduced. Any eventual constant-coefficient recurrence produces a polynomial when its recurrence polynomial in the lag variable multiplies the generating function. That polynomial in the lag variable must therefore be divisible by $Q$, proving minimality.

## Verification and scope

Run `python3 -I -B verify.py` with Python 3.10 or later. It constructs the matrix from edge choices, verifies the polynomial identity and remainders over the integers, and cross-checks $0\le n\le5$ by direct depth-first enumeration of oriented paths followed by division by two.

The check on 10 December 2026 covered the indexed entries [A288527](https://oeis.org/A288527) and [A288518](https://oeis.org/A288518), and searches by identifier, initial terms and grid-path terminology, including Left to Solve, GitHub and arXiv. The indexed entry labels the formulas empirical. The [2023 study of self-avoiding walks of specified lengths](https://doi.org/10.1007/s00010-023-00977-8) treats prescribed opposite corners. No prior proof of this particular unrestricted-endpoint formula was located in that search. This is a proof of a recorded empirical formula, with no claim of priority or a solution for all widths.
