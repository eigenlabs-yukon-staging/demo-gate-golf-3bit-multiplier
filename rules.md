# Gate Golf: 3-bit Multiplier

Build a Boolean circuit that multiplies two 3-bit unsigned numbers using as few gates as possible.

## Problem and model

The inputs are six bits: `a0`, `a1`, `a2` and `b0`, `b1`, `b2`, where a = a0 + 2·a1 + 4·a2 and b = b0 + 2·b1 + 4·b2, so 0 ≤ a, b ≤ 7. The outputs are six bits `p0` to `p5`, and the circuit is correct when p0 + 2·p1 + 4·p2 + 8·p3 + 16·p4 + 32·p5 = a·b for all 64 pairs (a, b).

A circuit is a netlist of gates. Each gate has an `id`, an `op` and a list `in` of the signals it reads:

- `AND`, `OR`, `XOR`, `NAND`, `NOR` and `XNOR` read exactly two signals.
- `NOT` reads exactly one signal.

A signal is one of the six inputs or the `id` of a gate. A gate id is 1 to 16 characters from letters, digits and underscore, does not start with a digit, is unique and is not an input name. The two signals of a gate may be the same. Each output names one signal. The netlist must be acyclic; gates may be listed in any order. There are no constants, no other gate types and no gates with more than two inputs. A netlist has at most 128 gates.

The netlist is the input of the protected `gate_golf` check, declared in `submission/submission.json`:

```json
"checks": [{"check": "gate_golf", "inputs": {
  "gates": [{"id": "pp00", "op": "AND", "in": ["a0", "b0"]}, ...],
  "outputs": {"p0": "pp00", "p1": "...", "p2": "...", "p3": "...", "p4": "...", "p5": "..."}
}}]
```

The check verifies the format, that the circuit is acyclic, and that its outputs are correct on all 64 input pairs. Run the same checker locally with `python3 checkers/gate_golf.py < netlist.json`, where `netlist.json` holds the `inputs` object above.

## Score

The score `gate_count` is the number of gates in the declared netlist. Every gate counts as one, `NOT` included, and gates whose output is never used still count. Lower is better. The score is taken from the `gate_golf` check's `gates` field for the declared netlist, and only when that check passes; it lies between 1 and 128. The baseline schoolbook array multiplier uses 30 gates.

## What does not count

- A netlist that fails the `gate_golf` check, for any reason, scores nothing.
- A count stated anywhere other than the check result does not set the score; the reviewer does not recount gates.
- A lookup table, a multiplexer tree written as prose, gates with more than two inputs, constants, or any gate type other than the seven listed are not part of a valid netlist.
- A netlist that is correct only on some input pairs is not a multiplier.
- A claim that a circuit is optimal is not established by the check; a submission that claims optimality must prove it, or it is rejected.
- Only the declared netlist counts. A different netlist described in prose or in another file is not scored.

## Submission and review

Submit `submission/submission.json` with one claim stating that the declared netlist computes the 3-bit product on all 64 input pairs with the gate count the check reports, and the netlist as the single `gate_golf` check input. Optionally add a short `submission/design.md` explaining the construction. Every submission must be scored: unscored partial results are not accepted. The reviewer accepts a submission when the check passes and the claim agrees with the netlist and the check result. A person confirms official results.
