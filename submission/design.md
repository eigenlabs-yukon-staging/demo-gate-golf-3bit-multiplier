# 25-gate 3-bit unsigned multiplier

This netlist computes the 6-bit unsigned product `p0..p5` of two 3-bit unsigned
numbers `a = a0 + 2*a1 + 4*a2` and `b = b0 + 2*b1 + 4*b2` using 25 two-input
gates from the allowed basis (`7 AND`, `6 NAND`, `7 XOR`, `3 OR`, `1 NOR`,
`1 XNOR`; no `NOT` gates). Gates `g0..g24` are listed in topological order, so
the circuit is acyclic. No optimality is claimed.

## Structure

1. **Mixed-polarity partial products (9 gates):**
   - Positive polarity: `g20 = AND(b0, a0)` (`p0`), `g4 = AND(a1, b1)`,
     `g7 = AND(b2, a0)`, `g0 = AND(a2, b1)`, `g6 = AND(a2, b2)`.
   - Inverted polarity: `g8 = NAND(a0, b1)`, `g2 = NAND(b0, a1)`,
     `g3 = NAND(b0, a2)`, `g1 = NAND(a1, b2)`.

2. **Column 1 (`p1` and carry `c1`, 2 gates):**
   - `g9 = XOR(g8, g2) = (a0 & b1) ^ (a1 & b0)` gives `p1`.
   - `g10 = NOR(g2, g8) = (a1 & b0) & (a0 & b1)` recovers the column-1 carry
     `c1` directly from the inverted partial products.

3. **Column 2 (`p2`, 3 gates):**
   - `g5 = XOR(g3, g4) = ~((a2 & b0) ^ (a1 & b1))`
   - `g11 = XOR(g7, g10) = (a0 & b2) ^ c1`
   - `g12 = XNOR(g5, g11) = (a2 & b0) ^ (a1 & b1) ^ (a0 & b2) ^ c1` gives `p2`.

4. **Columns 3 to 5 (`p3`, `p4`, `p5`, 11 gates):**
   - Using the inverted partial products `g1`, `g2` and column-2 signals `g5`,
     `g10`, `g12`, gates `g13..g17` compress the column-2 carries together with
     `a2 & b1` and `a1 & b2` to produce `p3 = g17`.
   - Gates `g18`, `g19`, `g21`, `g22` form the remaining carry signals feeding
     bit 4, and `g23 = XOR(g6, g21)` and `g24 = AND(g6, g22)` produce `p4` and
     `p5`, exploiting the fact that `p5 = 1` requires `g6 = a2 & b2 = 1`.

Exhaustive verification over all 64 input pairs `(a, b) in {0..7}^2` is
performed by the `gate_golf` checker.
