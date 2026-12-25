# Erdős Problem #714: Uniform $\Delta(H) \le 2$ Obstruction, Exact $\operatorname{ex}(24; K_{10,10}) = 251$, Tight 1-Edge Brackets ($r \le 14$), and $\operatorname{ex}(19; K_{4,4}) \ge 106$

**Partial result for [Erdős Problem #714](https://www.erdosproblems.com/714)** (finite Zarankiewicz / Turán numbers $\operatorname{ex}(n; K_{r,r})$; the asymptotic conjecture $\operatorname{ex}(n; K_{r,r}) \gg n^{2 - 1/r}$ for fixed $r$ remains open).

## Summary of New Results

Let $\operatorname{ex}(n; K_{r,r})$ denote the maximum number of edges in an $n$-vertex simple graph containing no (not necessarily induced) $K_{r,r}$, and let $c(n, r) = \binom{n}{2} - \operatorname{ex}(n; K_{r,r})$ be the minimum number of edges in the complement graph $H = \overline{G}$.

1. **Theorem 1 (Uniform $\Delta(H) \le 2$ Obstruction, all $r \ge 1, h \ge 2$):**
   No graph $H$ on $n = 2r + h$ vertices with maximum degree $\Delta(H) \le 2$ avoids an $h$-vertex deletion whose remaining connected components admit a subset sum equal to $r$. Equivalently, if $\Delta(H) \le 2$, then $\overline{H}$ always contains $K_{r,r}$.
2. **Corollary 2 (Uniform $n = 2r + 4$ Upper Bound, all $r \ge 3$):**
   Combining Theorem 1 with the published exact $n = 2r + 3$ formula $c(2r+3, r) = r + 4 + \lceil 2\sqrt{r+3}\rceil$ (backlands420, Fernando Moreno Ruiz, Bitmatico), every valid complement $H$ on $2r + 4$ vertices satisfies
   $$c(2r+4, r) \ge c(2r+3, r) + 3 = r + 7 + \lceil 2\sqrt{r+3}\rceil, \qquad \operatorname{ex}(2r+4; K_{r,r}) \le \binom{2r+4}{2} - (r + 7) - \lceil 2\sqrt{r+3}\rceil.$$
   For every $r \ge 10$, we have $c(2r+3, r) \le 2(r+1)$, so vertex-deletion averaging alone only gives $c(2r+4, r) \ge c(2r+3, r) + 2$; Corollary 2 **strictly improves averaging by $+1$ edge for all $r \ge 10$**.
3. **Theorem 3 (New Exact Value Beyond the $n \le 22, r \le 9$ Frontier):**
   $$\operatorname{ex}(24; K_{10,10}) = 251.$$
   The upper bound $\le 251$ follows immediately from Corollary 2 with zero exhaustive search ($c(24, 10) \ge 22 + 3 = 25$, $\binom{24}{2} - 25 = 251$), conditional only on the published $c(23, 10) = 22$ case of the $n = 2r+3$ theorem. The matching lower bound $\ge 251$ is given by two explicit 24-vertex, 25-edge complement witnesses (5 isolated vertices plus a 19-vertex, 25-edge subdivided 12-vertex cubic component).
4. **Six New 1-Edge Brackets Beyond $n \le 22$:**
   - $\operatorname{ex}(26; K_{11,11}) \in \{298, 299\}$ (lower bound via Generalized Petersen $GP(9,2)$ + 8 isolated vertices; upper bound via Corollary 2).
   - $\operatorname{ex}(28; K_{12,12}) \in \{350, 351\}$ (explicit 28-edge complement; upper bound via Corollary 2).
   - $\operatorname{ex}(30; K_{13,13}) \in \{406, 407\}$ (explicit 29-edge complement; upper bound via Corollary 2).
   - $\operatorname{ex}(32; K_{14,14}) \in \{465, 466\}$ (explicit 31-edge 7-subdivided Möbius–Kantor $GP(8,3)$ + 9 isolated vertices; upper bound via Corollary 2).
   - $\operatorname{ex}(23; K_{9,9}) \in \{225, 226\}$ (explicit 28-edge complement; upper bound via vertex-deletion averaging $\lfloor 23 \cdot 207 / 21 \rfloor = 226$ from Bitmatico's $\operatorname{ex}(22; K_{9,9}) = 207$).
   - $\operatorname{ex}(25; K_{10,10}) \in \{271, 272\}$ (explicit 29-edge complement; upper bound via vertex-deletion averaging $\lfloor 25 \cdot 251 / 23 \rfloor = 272$ from Theorem 3).
5. **Strict Improvement on Open $K_{4,4}$ Frontier:**
   Bitmatico (Zenodo 25545932) established $105 \le \operatorname{ex}(19; K_{4,4}) \le 108$. Our explicit 19-vertex, 106-edge $K_{4,4}$-free graph strictly improves the lower bound to
   $$106 \le \operatorname{ex}(19; K_{4,4}) \le 108.$$

## Complete Proof of Theorem 1 and Corollary 2

**Proof of Theorem 1 ($\Delta(H) \le 2$):**
Let $H$ be a simple graph on $n = 2r + h$ vertices ($r \ge 1, h \ge 2$) with maximum degree $\Delta(H) \le 2$. Every connected component of $H$ is an isolated vertex, a path, or a cycle. Order the connected components $C_1, \dots, C_k$ arbitrarily, and choose the minimal index $j$ such that $S = \sum_{i=1}^j |C_i| \ge r$. Write $S' = \sum_{i=1}^{j-1} |C_i| < r$ and $t = r - S' \in \{1, \dots, |C_j|\}$.
- **Case 1 ($t = |C_j|$):** Then $S = r$. The remaining vertices $V(H) \setminus \bigcup_{i=1}^j C_i$ number $n - r = r + h \ge h$; deleting any $h$ of them leaves $C_1, \dots, C_j$ intact as a union of components of total size $r$.
- **Case 2 ($1 \le t < |C_j|$ and $C_j$ is a path $v_1 \text{-} v_2 \text{-} \cdots \text{-} v_\ell$):** Delete the single vertex $v_{t+1}$, splitting $C_j$ into $P_t$ (size $t$) and $P_{\ell-t-1}$. Together with $C_1, \dots, C_{j-1}$, these form components of total size $S' + t = r$. Outside these $r$ vertices and $v_{t+1}$ lie $n - r - 1 = r + h - 1 \ge h - 1$ vertices; delete any $h - 1$ of them (total $h$ deletions).
- **Case 3 ($1 \le t < |C_j|$ and $C_j$ is a cycle $v_1 \text{-} v_2 \text{-} \cdots \text{-} v_\ell \text{-} v_1$):** If $t = \ell - 1$, delete $v_\ell$ (1 vertex) and any $h - 1$ of the remaining $r + h - 1$ vertices outside $C_1 \cup \dots \cup C_{j-1} \cup (C_j \setminus \{v_\ell\})$. If $1 \le t \le \ell - 2$, delete both $v_\ell$ and $v_{t+1}$ (2 distinct vertices since $t + 1 < \ell$), splitting $C_j$ into a path of size $t$ and a path of size $\ell - t - 2$; outside the $r$-vertex union and $\{v_\ell, v_{t+1}\}$ lie $n - r - 2 = r + h - 2 \ge h - 2$ vertices, so delete any $h - 2$ of them (total $h$ deletions).

In all cases, there is an $h$-subset $D \subset V(H)$ whose removal leaves a union of connected components $A$ of size $r$, and setting $B = V(H) \setminus (D \cup A)$ yields $|A| = |B| = r$ with no $H$-edge between $A$ and $B$, hence a $K_{r,r}$ in $\overline{H}$. $\square$

**Proof of Corollary 2 ($n = 2r + 4$):**
Suppose $H$ is a valid complement on $2r + 4$ vertices with $m \le c(2r+3, r) + 2$ edges. For every vertex $v \in V(H)$, $H - v$ is a valid complement on $2r + 3$ vertices, so $e(H - v) \ge c(2r+3, r)$. Hence $\deg_H(v) = m - e(H - v) \le 2$ for every $v \in V(H)$, i.e., $\Delta(H) \le 2$, contradicting Theorem 1. Therefore $c(2r+4, r) \ge c(2r+3, r) + 3$. $\square$

## Prior Work & Credits

- **Exact $n = 2r + 2$ and $n = 2r + 3$ formulas:** proved for all $r$ by backlands420 (`erdos-714-near-complete`, `erdos-714-2r-plus-3`), Fernando Moreno Ruiz (`erdos-714-krr-on-2r-plus-2-vertices`), and Bitmatico (Zenodo `10.5281/zenodo.25545932`).
- **Exact finite tables up to $n \le 22, r \le 9$ and $K_{4,4}$ bounds:** David Balsa (`i2q9oj`, $n=14, r=5$) and Bitmatico (Zenodo `10.5281/zenodo.25545932` & `10.5281/zenodo.25608696`: exact $\operatorname{ex}(n; K_{4,4})$ for $n \le 17$, $96 \le \operatorname{ex}(18; K_{4,4}) \le 97$, $105 \le \operatorname{ex}(19; K_{4,4}) \le 108$, and nine exact values for $5 \le r \le 9, n \le 22$).

## Constants

- `problem`: <!-- const:problem -->714<!-- /const -->
- `ex_18_K7_7_baseline`: <!-- const:ex_18_K7_7_baseline -->132<!-- /const -->
- `ex_22_K9_9_baseline`: <!-- const:ex_22_K9_9_baseline -->207<!-- /const -->
- `ex_24_K10_10`: <!-- const:ex_24_K10_10 -->251<!-- /const -->
- `ex_26_K11_11`: [<!-- const:ex_26_K11_11_lb -->298<!-- /const -->, <!-- const:ex_26_K11_11_ub -->299<!-- /const -->]
- `ex_28_K12_12`: [<!-- const:ex_28_K12_12_lb -->350<!-- /const -->, <!-- const:ex_28_K12_12_ub -->351<!-- /const -->]
- `ex_30_K13_13`: [<!-- const:ex_30_K13_13_lb -->406<!-- /const -->, <!-- const:ex_30_K13_13_ub -->407<!-- /const -->]
- `ex_32_K14_14`: [<!-- const:ex_32_K14_14_lb -->465<!-- /const -->, <!-- const:ex_32_K14_14_ub -->466<!-- /const -->]
- `ex_23_K9_9`: [<!-- const:ex_23_K9_9_lb -->225<!-- /const -->, <!-- const:ex_23_K9_9_ub -->226<!-- /const -->]
- `ex_25_K10_10`: [<!-- const:ex_25_K10_10_lb -->271<!-- /const -->, <!-- const:ex_25_K10_10_ub -->272<!-- /const -->]
- `ex_19_K4_4`: [<!-- const:ex_19_K4_4_lb -->106<!-- /const -->, <!-- const:ex_19_K4_4_ub -->108<!-- /const -->] (beats prior LB <!-- const:ex_19_K4_4_prior_lb -->105<!-- /const -->)
- `two_regular_partitions_checked_r4_12`: <!-- const:two_regular_partitions_checked_r4_12 -->696<!-- /const -->

## Verification & Dual Independence

Two completely independent implementations verify all 11 graphs in `witnesses.json` (2 baselines matching Bitmatico + 2 witnesses for $\operatorname{ex}(24; K_{10,10}) = 251$ + 6 new 1-edge bracket witnesses + the 19-vertex, 106-edge $K_{4,4}$-free graph):

1. **Primary stdlib Python verifier (`verify.py`, ~0.3s):** uses active-component $d_1$-deletion BFS + bitmask subset-sum DP for complement witnesses, direct 4-set common-neighbor counting for $K_{4,4}$, exhaustive verification of all 696 2-regular partitions for $r = 4..12$, and 3 planted-fault negative controls (`--self-test` / `--self-test-violation`).
2. **Independent C verifier (`independent/crosscheck.c` via `independent/crosscheck.py`, ~0.2s):** enumerates all unreduced $\binom{n}{h}$ deletions over $0 \dots n-1$ using Union-Find + recursive subset-sum backtracking (no isolated-vertex reduction), plus independent recursive $K_{4,4}$ backtracking and 2 C-level negative controls.

```sh
python3 verify.py
python3 verify.py --self-test
python3 independent/crosscheck.py
```
