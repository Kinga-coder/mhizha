"""Evaluation only. Requires scipy 1.17.0 and numpy 2.3.5 (observed).
Run python scripts/evaluate_dc_linear_algebra.py; prints results, no writes.
Nonzero exit on failed assertion or missing dependency. Not a production solver.
"""
from scipy.linalg import solve

for voltage, resistance in [(12, 100), (6, 100), (12, 220), (9, 220)]:
    node_voltage, source_current = solve(
        [[1 / resistance, 1], [1, 0]], [0, voltage]
    )
    current = -source_current
    assert abs(current - voltage / resistance) < 1e-12
    print(voltage, resistance, current, node_voltage * current)
