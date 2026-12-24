# Exact 3-neighbour bootstrap percolation numbers on thin cylindrical grids

## Result and provenance

Let $G_{m,n}=C_m\square P_n$, where $m\ge3$ is the circumference and $n\ge2$ is the number of axial layers. All graphs here are simple. The degenerate case $n=1$ is trivial, with $s(m,1)=m$ because every vertex has fewer than three neighbours; the nondegenerate analysis assumes $n\ge2$. Begin with an initially infected vertex set $S$; at each time, any vertex with at least three infected neighbours becomes (and remains) infected. Let $s(m,n)$ be the minimum size of an $S$ infecting all vertices.

The November 2026 revision of Bushaw & Clifton, *3-Neighbor bootstrap percolation on two-dimensional grids*, [arXiv:2608.06133v2](https://arxiv.org/abs/2608.06133v2), explicitly asks for this number on $C_m\square P_n$ (Question 3.2, PDF p. 24), distinguishing it from the solved toroidal and rectangular versions. The question is not fully resolved here. We determine it for **every $m\ge3,n\ge2$ with $m\le12$ or $n\le6$**, infinitely many cylinders in both directions. This work is a computer-assisted partial answer to that question, not a claimed resolution for all dimensions. A search of the recent literature did not identify an earlier complete classification of these thin cases. The strong-product question (Question 3.1) is already covered by Brešar & Hedžet, EJC 31(4), 2024, P4.35; that is a separate graph and not a claim here. Prior general bounds and literature are in the above references. Priority is not asserted.

Set
$$
L(m,n)=\left\lceil\frac{m(n+1)+2\mathbf1_{m\text{ odd}}}{3}\right\rceil.
$$

### Fixed circumference (all axial lengths $n\ge2$)

| $m$ | Exact $s(m,n)$ |
|---:|---|
| 3 | $n+2$ |
| 4 | 6 if $n=3$; otherwise $\lfloor3n/2\rfloor+1$ |
| 5 | $L(m,n)$ |
| 6 | $2(n+1)+\mathbf1_{n\text{ odd}}$ |
| 7 | $L(m,n)+\mathbf1_{n=3}$ |
| 8 | $L(m,n)+\mathbf1_{\{n=3\}\cup\{n\ge17,\ n\equiv5\pmod6\}}$ |
| 9 | $L(m,n)+\mathbf1_{n=3}$ |
| 10 | $L(m,n)+\mathbf1_{\{n=3\}\cup\{n\equiv5\pmod6\}}$ |
| 11 | $L(m,n)+\mathbf1_{n=3}$ |
| 12 | $4(n+1) +2$ if $n=3$; otherwise $4(n+1)+\mathbf1_{n\equiv3\pmod4}$ |

In particular, the $m=4$ strip grows at $3/2$ seeds per added axial layer, not $4/3$ as the elementary lower bound might suggest, with an unbounded additive gap from $L$.

### Fixed axial length (all circumferences $m\ge3$)

| $n$ | Exact $s(m,n)$ |
|---:|---|
| 2 | $m+\mathbf1_{m\text{ odd}}$ |
| 3 | $\lceil3m/2\rceil$ |
| 4 | $L(m,n)$ |
| 5 | $2m+\mathbf1_{m\not\equiv0\pmod4}$ |
| 6 | $L(m,n)$ |

The two tables agree on all 50 intersections.

## 1. Characterization and elementary lower bound

The uninfected subgraph (U=G_{m,n}-S) must be a forest in which each component contains at most one boundary vertex, where boundary means either of the two axial end cycles. This is the specialization of Lemma 1.6 of Bushaw–Clifton (from Dukes–Noel–Romer). Here is a direct proof. Every interior vertex has degree four and becomes infected exactly when it has at most one remaining uninfected neighbour. Every boundary vertex has degree three and becomes infected exactly when it has no remaining uninfected neighbours. Any cycle of initially uninfected vertices therefore stays uninfected forever. A path of uninfected vertices joining two boundary vertices also stays uninfected forever: its interior vertices have at least two uninfected neighbours and each endpoint has at least one. Conversely, a finite tree with at most one boundary vertex can be peeled from ordinary interior leaves until empty; root it at its sole boundary vertex when present, remove leaves directed away from that root, and finally remove the isolated root. This sequence is legal under three-neighbour infection, and simultaneous infection can only accelerate the sequence.

Let $s=|S|$, $b$ denote the infected boundary count, $e_S=|E(G[S])|$, and $c$ the number of components of $G-S$ (zero if empty). Since $|E(G)|=2mn-m$, summing degrees at $S$ yields
$$
3s=mn-m+b+e_S+c.
$$
Each of the $2m-b$ uninfected boundary vertices lies in a distinct component, so $c\ge2m-b$. On either end cycle no two successive vertices can both be uninfected. For odd $m$ this requires an edge between initially infected vertices on each of those disjoint end cycles, hence $e_S\ge2\mathbf1_{m\text{ odd}}$. Substitution proves $s\ge L(m,n)$. All statements apply also at $n=2$, when every vertex is boundary.

## 1a. A separate analytic proof of the exact two- and three-layer families

For $n=2$, the graph is cubic and every vertex is boundary; the characterization in Section 1 says precisely that the uninfected set is independent. Each of the two end cycles contains at most $\lfloor m/2\rfloor$ uninfected vertices. Take alternating vertices in one cycle, and their cyclic one-step translate in the other, with no axial conflict. For odd circumference the alternating set has one more gap; its one-step translate is still disjoint. Thus $s(m,2)=2m-2\lfloor m/2\rfloor=m+\mathbf1_{m\text{ odd}}$.

For $n=3$, we can prove the stronger exact formula without any computer transfer. Let $M$ be the set of initially infected vertices in the middle cycle and $k=|M|$. If $k=0$ that cycle is a stable uninfected cycle, so the set is not percolating. If $k=m$, the two end cycles each require at least $\lceil m/2\rceil$ infected vertices, giving $s\ge2m\ge3m/2$. Assume henceforth $0<k<m$.

Go cyclically around the middle row and separate infected runs of lengths $r$ from uninfected runs of lengths $\ell$. The two kinds alternate. In a middle infected run of length $r$, let $B$ be the number of initially uninfected boundary vertices in the corresponding columns (counting both end cycles), and $b_L,b_R$ their counts in the first and last columns of that run. Set $q_L=2-b_L$ and $q_R=2-b_R$ (numbers of initially infected boundary vertices in those endpoint columns). These endpoint quantities are intentionally used twice when $r=1$. Summing over the adjacent boundary pairs within a single end row, each of which contains at most one uninfected vertex, bounds twice its uninfected count minus the two endpoint indicators by $r-1$. Summing over the two end rows gives
$$
B\le r-1+(b_L+b_R)/2,
\qquad
3r/2-B\ge (r-1)/2-1/2+(q_L+q_R)/2.
$$

In a middle uninfected run of length $\ell$, let $T$ be the number of initially uninfected boundary vertices in the corresponding columns. The middle run is connected and all those boundary vertices are adjacent to it; thus $T\le1$ by Section 1. Let $q_R'$ and $q_L'$ be the infected-boundary counts of the immediately preceding and immediately following middle-infected endpoint columns. We claim
$$
(\ell-1)/2-T+(q_R'+q_L')/2\ge0.
$$
This is immediate for $T=0$ or $\ell\ge3$. For $\ell=2$ and $T=1$, the unique boundary uninfected vertex is adjacent in its boundary cycle to one of the endpoint columns, so at least one of the two endpoint counts is positive. For $\ell=1$ and $T=1$, it is adjacent to both endpoint columns on its boundary cycle, so their sum is at least two. This remains true if the same middle-infected run supplies both endpoints: the actual cyclic incidences are counted separately.

Now $s=2m+k-\sum B-\sum T$, so
$$
s-3m/2=\sum_{\text{infected runs}}(3r/2-B)
       +\sum_{\text{uninfected runs}}(\ell/2-T).
$$
Assign each infected-run endpoint count to the adjacent uninfected run and combine its constant $-1/2$ with one uninfected run (there are equally many of each). The two displayed inequalities then give $s-3m/2\ge\sum(r-1)/2\ge0$.

To attain the bound, choose the middle seeds to be a maximum independent subset $M$ of the circumference cycle, of size $\lfloor m/2\rfloor$. In both boundary cycles, make exactly the columns of $M$ **uninfected** and every other boundary vertex initially infected. The uninfected boundary vertices are isolated. The remaining middle uninfected vertices form disjoint finite paths (the complement of a nonempty independent subset of the cycle), with no edge to an uninfected boundary vertex. This seed set percolates by Section 1, and has size $2m-|M|=\lceil3m/2\rceil$. Together with the lower bound, this proves the formula for every $m\ge3$. The independent transfer checks include this analytic case but are not needed for the argument.

## 1b. The exceptional width four: direct lower and constructive upper

The exact formula for circumference four also admits a short proof independent of the full finite-state enumeration. Every circumference row must contain a seed (otherwise it contains an uninfected cycle), and both end rows must contain at least two. If two consecutive rows each contain one seed, their uninfected triples each form a connected path along a 4-cycle. They share at least two column positions, so the two paths together with the two axial edges at those positions contain an uninfected cycle. Such a pair of rows is impossible. Therefore at most $\lceil(n-2)/2\rceil$ rows can have just one seed. All other rows have at least two seeds, giving
$$s(4,n)\ge 2n-\lceil(n-2)/2\rceil=\lfloor3n/2\rfloor+1.$$
For $n=3$, Section 1a gives the stronger value 6.

Here are direct upper constructions meeting that bound. A row mask $d$ denotes infected vertices at its set-bit positions in the least-significant-bit-first ordering of four cycle positions. Let a finite list raised to a nonnegative integer power denote repetition of the list, not exponentiation of its entries.
- $n=2$: masks $[5,10]$.
- $n=4$: masks $[5,10,8,5]$.
- $n=5$: masks $[5,2,5,8,5]$.
- even $n\ge6$: $[5,8,5]$, followed by $(n-4)/2$ copies of $[2,12]$, followed by $[10]$.
- odd $n\ge7$: $[10,1,10]$, followed by $(n-5)/2$ copies of $[4,10]$, followed by $[8,5]$.

These lists have the asserted number of rows and exactly $\lfloor3n/2\rfloor+1$ seeds. For completeness, the following short component-state checks prove that arbitrarily many repetitions are valid. State notation is that of Section 2, with zero an infected vertex and signed component number negative exactly when the component contains one end-boundary root. Starting from the empty state and marking the first row as boundary, even-prefix states after masks $5,8,5$ are $(0,-1,0,-2)$, $(-1,-1,-1,0)$, $(0,-1,0,2)$. The first pair $2,12$ yields $(1,0,1,1)$ then $(1,1,0,0)$; from the latter state any further pair $2,12$ gives the same two states. Appending the final boundary mask $10$ gives $(-1,0,-2,0)$.

For odd length the prefix $10,1,10$ yields $(-1,0,-2,0)$, $(0,-1,-1,-1)$, $(1,0,-2,0)$. The first pair $4,10$ gives $(1,1,0,1)$ then $(1,0,2,0)$; any further pair $4,10$ gives the same two states. The penultimate mask $8$ yields $(1,1,1,0)$; the final boundary mask $5$ gives $(0,-1,0,-2)$. These finite transitions can each be checked by joining the uninfected edges of two consecutive 4-cycles using the rule in Section 2, never joining already-connected vertices or two rooted components. The small lists for $n=2,4,5$ give valid states directly (or percolate by literal infection). The case $n=3$ follows independently from Section 1a. Consequently the width-four result is analytic with explicit repeating witnesses.

## 2. Finite-state transfer in the axial direction

We process one circumference row at a time, beginning at an end of the cylinder. A frontier state has $m$ slots (one per vertex of the most recently processed row). Each slot is either zero (initially infected), or a component label of the uninfected graph induced by the prefix. A label additionally records whether that component already contains a boundary vertex. Labels are renumbered by order of first occurrence. The entire prefix outside the frontier can be discarded, except for these connectivity and root flags: no future edge is incident to a forgotten vertex. Previously closed components have already been checked for acyclicity and the boundary condition, and cannot change.

Initialize by choosing all possible uninfected masks of the first row, inserting cycle edges of that row and marking each uninfected vertex as a separate root. For any later row choose its uninfected mask. Insert its internal circumference cycle edges and the axial edges joining to uninfected vertices in the previous row. For a final row mark each newly uninfected vertex as a root before inserting edges; for an interior row do not do so. To update, first reconstruct the old frontier components as disjoint sets carrying their root flags. When adding an edge between two uninfected vertices, reject the extension if their representatives are equal (a cycle), or if both components already contain a root (two boundary vertices). Otherwise merge and add root flags. A forest extension is valid if and only if no edge is rejected: a new cycle needs an edge whose endpoints were already connected, and any first root violation is detected at the merger of two rooted trees. Forget the old frontier, retain the new one and canonicalize the labels. The transition's integer cost is the number of initially infected vertices in the introduced row, $m-|U_{\rm new}|$.

The final step is a separate transition rule. For each interior frontier state compute the minimum cost of any legal final-row mask; it is finite because an all-infected final row is always legal. The initial state list consists exactly of valid first-row masks. Thus the unrestricted dynamic program computes exactly $s(m,n)$ after $n-2$ interior transitions followed by one final transition. The proof works at $n=2$ with no interior transitions.

The C++ implementation also identifies states under dihedral symmetries of the circumference (rotations and reflections), which preserve the boundary, adjacency, component root flags, legal transitions and seed costs. This is a quotient of the labelled transition graph: the legal moves from one member of a symmetry orbit are in cost-preserving correspondence with moves from any other member. The future minimum depends only on the orbit. Parallel transitions to the same orbit can be replaced by a minimum-cost one, without altering any achievable minimum. We retain an explicit unquotiented Python implementation as an independent control at small $m$.

## 3. Independent-direction transfer in circumference direction

Fix $n$, and process axial columns of length $n$ along the circumference. All top and bottom vertices are boundary, so each uninfected vertex in those positions is marked as a root at introduction. The first and latest columns are retained throughout as a $2n$-slot frontier. Initially enumerate the masks of the first two columns, with path edges within them and edges joining corresponding vertices. Subsequent steps introduce a new column, its internal path edges and axial-coordinate-matched edges joining it to the latest column. Check cycles/root violations by component merging exactly as above and then forget the previous latest (but never the first) column. When at least three distinct columns have been introduced, close the cylinder by inserting the edges between first and latest columns, with the same checks. These are precisely the wraparound edges of $C_m$. Closing costs zero. At $m=3$ no edge is inserted twice, and $m=2$ is explicitly excluded. Because all other processed vertices have no future incident edges, this transfer gives an exact independent minimum. It uses no circumference quotient and works in the opposite direction, checking every intersection of the two tables.

## 4. Finite periodicity certificate (not extrapolation)

A finite number of frontier states is insufficient by itself to assert a periodic optimum, because normalized path costs need not remain bounded. We instead use an explicit finite exact verification.

For the variable dimension $k$ (number of rows or columns), choose positive integers $a,b$ and normalize the total objective to an integer $h=b|S|-ak$. Each introduced layer of ordinary cost $w$ has normalized weight $bw-a$, including top and bottom layers; circumference closure has weight zero. The starting cost includes the first one or two layers as appropriate. The choices $a/b$ are $m/3$ for fixed circumference except $m=4$, for which $a/b=3/2$; and $((n+1)/3)$ for fixed axial length except $n=3$, for which $a/b=3/2$. These choices aid periodicity but are not assumed to be optimal. The certificate will establish the claimed formula.

Assign each state $i$ a finite integer potential $d_i$. For every ordinary transition $i\to j$ of normalized cost $w'$, check $d_i\le w'+d_j$. For any legal final-row transition or zero-cost circumference closure, check $d_i\le w'_{\rm final}$. The programs obtain these values by repeated shortest-to-finish relaxation and then explicitly test all inequalities. No convergence claim is used without an actual finite check. Every complete continuation from $i$ has normalized additional cost at least $d_i$, by telescoping the inequalities along that finite path. Consequently a prefix of normalized cost $h$ at $i$ with $h+d_i>K$ cannot contribute to a final answer of cost at most $K$, for any future length.

For a fixed cutoff $K=2m+8$ axially, or $K=2n+12$ circumferentially, maintain the vector $V_i$ of minimum normalized prefix costs which have not been discarded; impossible states are marked infinity. Each step performs the exact minimum/add operation, discarding a candidate only when $h+d_j>K$. Keeping only the least cost per state is valid since future options depend only on the state; a larger cost cannot facilitate future transitions or help pass the cutoff. The same argument applies to discarding initial states. Every valid complete solution with final normalized cost at most $K$ survives this pruning or is replaced by a prefix with no greater cost. Thus if the final minimum from this vector is at most $K$, it is the unrestricted exact minimum: larger complete costs cannot be smaller. In the displayed finite checks, each tested final result meets the cutoff.

The update map is time-independent after initialization and operates on complete vectors with exact integer entries. We iterate until two **identical entire vectors** are observed at lengths $k_0$ and $k_0+p$. Equality is exact, not a hash comparison. From determinism, every subsequent vector and normalized final minimum repeats with period $p$. The initial finite prefix plus a full period is therefore a mathematical certificate for every subsequent dimension; feasibility below the cutoff persists by periodicity. Returning to unnormalized objective gives $|S|=(h+ak)/b$. The output logs record the finite initial segment, repeat index, period, and every normalized minimum. The formula checker compares the closed forms against those recorded values for the preperiod and common residue classes.

All arithmetic in the transfer, the potentials, vector comparison, and objective evaluation is integer-only. The code uses small bounded integer values in these runs. Unreachable states use a sentinel strictly above every finite objective; no unreachable state is propagated by ordinary transitions. The potential relaxation in the circumference direction explicitly skips unreachable provisional destinations.

## 5. Validation and scope

- The circumference certificate includes all $m=3,\ldots,12$, with 5 to 8,219 quotient states and 18 to 7,716,812 arcs; the longest observed vector period is six.
- The opposite-direction certificate includes all $n=2,\ldots,6$, with 9 to 37,817 frontier states and 21 to 1,138,436 arcs; it reproduces the 50 intersections exactly.
- A direct unquotiented circumference transfer produces identical normalized answers for $m=3,\ldots,8$, confirming the dihedral quotient and minimum parallel-arc simplification.
- A separate literal bootstrap simulator (no forest characterization or transfer) enumerates candidate seed sets in size order from the proven lower bound for all 26 pairs with $m\ge3,n\ge2,mn\le24$, stopping at the first truly percolating set. All 26 minima agree.
- Explicit analytic-family constructions were replayed by literal queue simulation on 595 parameter pairs: both n=2,3 at every m=3..200 and m=4 at every n=2..200.
- Independent review reproduced the original C++ and literal logs, and independently implemented super-root multigraph BFS transfers. Their distinct state graphs and exact periodicity checks agree for circumference 3..8 and length 2..6. See INDEPENDENT_AUDIT.md and the two SUPERROOT logs.
- The exact certificate constitutes a partial answer on thin cylinders, not a formula for $m\ge13,n\ge7$. Results apply to synchronous deterministic 3-neighbour infection on simple Cartesian cylinders only, not random-site percolation thresholds.

## References

1. N. Bushaw, A. Clifton. *3-Neighbor bootstrap percolation on two-dimensional grids*. arXiv:2608.06133v2, 10 Nov 2026, Lemma 1.6 and Question 3.2. https://arxiv.org/abs/2608.06133v2
2. P. J. Dukes, J. A. Noel, A. E. Romer. *Extremal Bounds for Three-Neighbour Bootstrap Percolation in Dimensions Two and Three*. SIAM J. Discrete Math. 37(3), 2088–2125 (2023). https://doi.org/10.1137/22M1534195
3. B. Brešar, J. Hedžet. *Bootstrap percolation in strong products of graphs*. Electronic J. Combin. 31(4), P4.35 (2024). https://www.combinatorics.org/ojs/index.php/eljc/article/view/v31i4p35
