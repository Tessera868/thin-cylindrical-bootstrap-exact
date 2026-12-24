# Thin cylindrical 3-neighbour bootstrap percolation

Computer-assisted exact minimum initial infected set sizes for C_m × P_n for all m ≥ 3, n ≥ 2 with either m ≤ 12 or n ≤ 6. This is a partial answer to Bushaw & Clifton, Question 3.2 (arXiv:2608.06133v2, November 2026). See PROOF.md for the mathematical argument, complete formulas, method, and scope. Purely analytic proofs are also included for n=2,3 and m=4, with explicit periodic witness patterns.

## Reproduce

On a machine with a C++17 compiler and Python 3.9+ (standard library only):

```sh
g++ -O3 -std=c++17 sym.cpp -o sym
./sym 3 4 5 6 7 8 9 10 11 12 > SYM.new.log
diff -u SYM.log SYM.new.log

python3 axial.py 2 3 4 5 6 > AXIAL.new.log
diff -u AXIAL.log AXIAL.new.log

python3 periodic.py 3 4 5 6 7 8 > UNQUOTIENTED.new.log
diff -u UNQUOTIENTED.log UNQUOTIENTED.new.log

g++ -O3 -std=c++17 direct.cpp -o direct
./direct > DIRECT.new.log
diff -u DIRECT.log DIRECT.new.log

python3 compare_logs.py
python3 check_controls.py
python3 analytic_controls.py
python3 superroot_rows.py > SUPERROOT_ROWS.new.log
diff -u SUPERROOT_ROWS.log SUPERROOT_ROWS.new.log
python3 superroot_columns.py > SUPERROOT_COLUMNS.new.log
diff -u SUPERROOT_COLUMNS.log SUPERROOT_COLUMNS.new.log
```

All calculations are deterministic integer arithmetic. Source files require no data downloads or random seed. The maximum quotient graph size is 8,219 states and 7,716,812 distinct arcs; the opposite-direction maximum is 37,817 states and 1,138,436 arcs. The largest-width runs may take a few minutes; run sequentially. No giant binary witness or external data is required.

- sym.cpp: primary circumference quotient and exact periodicity proof.
- axial.py: independent opposite-direction transfer and exact periodicity proof.
- dp.py, periodic.py: unquotiented circumference transfer controls.
- direct.cpp: separate literal simulation and small exhaustive optimum verification.
- superroot_rows.py, superroot_columns.py: independently implemented super-root/BFS verifiers, with their own exact period certificates. See INDEPENDENT_AUDIT.md.
- analytic_controls.py: 595 explicit analytic-family witnesses replayed in literal queue simulation.
- formulas.py: exact closed-form evaluator on the stated domain.
- compare_logs.py, check_controls.py: exact log and cross-method checks.

The results concern simple Cartesian cylinders, not infinite random percolation, toroidal grids, or strong graph products. This is not a solution for m ≥ 13 and n ≥ 7. Original source code is MIT licensed; original prose is CC BY 4.0. The cited external papers are not redistributed.
