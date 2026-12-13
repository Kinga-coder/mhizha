# Preliminary DC numerical screen
Executed in evaluation container, Python SciPy 1.17.0 NumPy 2.3.5. Matrix [[1/R,1],[1,0]] RHS [0,V], unknowns node voltage and source current; load current negative source current. Absolute current error < 1e-12 A asserted for all four.
| V | R ohm | I A | P W |
|---|---|---|---|
|12|100|0.12|1.44|
|6|100|0.06|0.36|
|12|220|0.05454545454545454|0.6545454545454545|
|9|220|0.04090909090909091|0.36818181818181817|
Reproduce with scripts/evaluate_dc_linear_algebra.py. Only ideal single resistor cases; not independent SPICE, not physical validation, no production solver or safety acceptance. Environment versions observed, not approved dependencies.