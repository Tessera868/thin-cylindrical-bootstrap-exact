# Independent audit

An independently assigned reviewer, not the author of the initial transfer programs, checked the mathematical argument, primary source and reproduction logs. The reviewer confirmed the forest/at-most-one-boundary-root condition, edge-count lower bound, row and column frontier sufficiency, dihedral symmetry quotient, normalized integer cost, potential inequality / finite cutoff, complete-vector equality, and exact periodicity proof. This is an independent AI-assisted mathematical and computational review, not journal peer review.

The reviewer also reviewed the direct run-charge proof for the n=3 family, including singleton middle runs, cyclic m=3 cases and the explicit alternating construction, and the lower bound and repeating witnesses for the circumference-four family. All passed.

## Exact replays

- The reviewer independently compiled and ran the original C++ primary computation for all m=3..12; the output matched SYM.log byte for byte.
- The reviewer independently compiled and ran the original literal exhaustive verifier; DIRECT.log matched byte for byte.
- All formula comparison and control scripts passed, including the 50 intersections.
- Independent literal simulation confirmed the explicit circumference-four repeating seed constructions for every n=6..500.
- The reviewer independently implemented a distinct frontier checker that adds a single extra artificial root joined to every initially uninfected boundary vertex. Its extension rule contracts old frontier components and verifies each connected component in the resulting multigraph by counting vertices and incident edge ends with BFS. The tree condition is exactly E=V−1, rejecting cycles including parallel edges. Connecting the added root to a second boundary vertex in the same original component creates a cycle, so this is equivalent to the original condition. Rooted components may be merged into the artificial root, even if they were distinct in the original graph; a future path merging them creates a cycle in this contracted graph, which is correctly rejected.
- In circumference direction, superroot_rows.py uses this representation and compares **unpruned** full vectors after subtracting the minimum coordinate, rather than the original clipping proof. Exact normalized vector repetition gives eventual linear periodicity independently for m=3..8. SUPERROOT_ROWS.log records the distinct graph sizes, repeat start, actual period and increase of the unnormalized objective.
- In the orthogonal direction, a separate super-root transfer retains the first and latest columns and checks wrapping edges by BFS. The independent finite cutoff proof verifies every n=2..6, including n=6, where it uses 20,825 states and 679,693 arcs (different from the original DSU representation). See the independent source and log.

## Verdict

PASS: the declared formulas are exact in the specified domain, every m>=3 and n>=2 with m<=12 or n<=6. The degenerate length-one case is trivial, and the general case outside the stated domain is not resolved here. The primary source is the latest November 2026 revision of Bushaw & Clifton, Question 3.2; no absolute priority claim is made.

The two independently authored scripts were also saved and replayed in the packaged environment, reproducing both SUPERROOT log files exactly.
