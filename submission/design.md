# 23-gate 3-bit unsigned multiplier

This netlist computes the 6-bit unsigned product `p0..p5` of two 3-bit unsigned
numbers `a = a0 + 2*a1 + 4*a2` and `b = b0 + 2*b1 + 4*b2` using 23 two-input
gates from the allowed basis (`8 AND`, `4 NAND`, `5 XNOR`, `3 XOR`, `2 NOR`,
`1 OR`; no `NOT` gates). Gates `g0..g22` are listed in strict topological order,
so the circuit is acyclic, and every gate is used. No optimality is claimed.

## Structure

1. **Mixed-polarity partial products (9 gates):**
   - Positive polarity (6): `g1 = AND(a0, b0)` (`p0`), `g0 = AND(a1, b0)`,
     `g2 = AND(b0, a2)`, `g3 = AND(b1, a2)`, `g5 = AND(b2, a1)`,
     `g13 = AND(a2, b2)`.
   - Inverted polarity (3): `g12 = NAND(b1, a0)`, `g4 = NAND(a1, b1)`,
     `g7 = NAND(b2, a0)`.

2. **Column 1 (`p1`, 1 gate) and absorbed carry `c1`:**
   - `g21 = XNOR(g0, g12) = (a1 & b0) ^ (a0 & b1)` gives `p1`.
   - The column-1 carry `c1 = (a0 & b0) & (a1 & b1)` satisfies `c1 <= (a1 & b1)`,
     so `(a1 & b1) ^ c1 = (a1 & b1) & ~(a0 & b0)`. Rather than computing `c1`
     separately, `g6 = OR(g4, g1) = ~(a1 & b1) | (a0 & b0) = ~((a1 & b1) ^ c1)`
     computes the inverted sum directly in a single `OR` gate.

3. **Column 2 (`p2`, 3 gates including `g6`):**
   - `g6 = OR(g4, g1) = ~((a1 & b1) ^ c1)`
   - `g8 = XNOR(g7, g6) = ~((a0 & b2) ^ (a1 & b1) ^ c1)`
   - `g16 = XNOR(g2, g8) = (a2 & b0) ^ (a0 & b2) ^ (a1 & b1) ^ c1` gives `p2`.

4. **Column 2 carry and Column 3 (`p3`, 5 gates):**
   - `g10 = XNOR(g2, g7) = (a2 & b0) ^ (a0 & b2)`
   - `g11 = NOR(g8, g10)`
   - `g15 = XOR(g11, g4)` gives the inverted parity of the total carry entering
     column 3 (`~((p3 ^ (a2 & b1) ^ (a1 & b2)))`).
   - `g9 = XNOR(g3, g5) = ~((a2 & b1) ^ (a1 & b2))`
   - `g18 = XOR(g9, g15)` gives `p3`.

5. **Columns 4 and 5 (`p4` and `p5`, 5 gates):**
   - `g14 = AND(g13, g6)`
   - `g17 = NOR(g9, g15)` (sharing inputs `(g9, g15)` with `g18`)
   - `g19 = XOR(g14, g17)` gives `p4`.
   - `g20 = NAND(g19, g4) = ~p4 | (a1 & b1)`
   - `g22 = AND(g20, g13) = (a2 & b2) & (~p4 | (a1 & b1))` gives `p5`,
     exploiting the arithmetic fact that when `a2 & b2 = 1`, `a*b >= 32` holds
     for all pairs with `a1 & b1 = 1` (`36, 42, 49`), while for `a1 & b1 = 0`
     the product lies in `[16, 35]` so `p5 = 1` iff `p4 = 0` (the pairs
     `5*7 = 7*5 = 35`).

Exhaustive verification over all 64 input pairs `(a, b) in {0..7}^2` is
performed by the `gate_golf` checker.
