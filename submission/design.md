# Schoolbook array multiplier (30 gates)

Partial products: `ppij = AND(ai, bj)` for i, j in 0..2 (9 gates). `p0 = pp00`.

A half adder `HA(x, y)` is `s = XOR(x, y)`, `c = AND(x, y)` (2 gates). A full adder
`FA(x, y, z)` is `t = XOR(x, y)`, `s = XOR(t, z)`, `c = OR(AND(x, y), AND(t, z))` (5 gates).

First row adds `(pp10, pp20)` to `(pp01, pp11, pp21)`:

- column 1: `HA(pp10, pp01)` gives `p1` and carry `c1`
- column 2: `FA(pp20, pp11, c1)` gives `s2`, `c2`
- column 3: `HA(pp21, c2)` gives `s3`, `c3`

Second row adds `(s2, s3, c3)` to `(pp02, pp12, pp22)`:

- column 2: `HA(s2, pp02)` gives `p2`, `d2`
- column 3: `FA(s3, pp12, d2)` gives `p3`, `d3`
- column 4: `FA(c3, pp22, d3)` gives `p4` and `p5`

Total: 9 + 3 × 2 + 3 × 5 = 30 gates. Gate ids in the netlist follow this text
(`h1s`, `h1c`, `f2t`, `f2s`, `f2c1`, `f2c2`, `f2c`, ...).
