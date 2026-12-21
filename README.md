# Gate Golf: 3-bit Multiplier

Build a circuit that multiplies two 3-bit numbers using as few gates as possible.

**Inputs** `a0 a1 a2` and `b0 b1 b2` (least significant bit first). **Outputs** `p0`..`p5`, the
6-bit product. **Gates** `AND`, `OR`, `XOR`, `NAND`, `NOR`, `XNOR` (two inputs) and `NOT` (one
input), each costing one. **Score** the gate count; lower is better. The baseline schoolbook array
multiplier uses 30 gates.

## How to submit

Edit only `submission/`. Put your netlist in `submission/submission.json` as the input of the
`gate_golf` check, and state the claim it supports (see the baseline there and its
`design.md`). The full rules are in [rules.md](rules.md).

Check a netlist locally before submitting:

```sh
python3 -c "import json; print(json.dumps(json.load(open('submission/submission.json'))['checks'][0]['inputs']))" \
  | python3 checkers/gate_golf.py
```

It prints `passed`, the gate count and how many of the 64 input pairs are correct. Submit with
`yukon submit`.

## How review works

The protected `gate_golf` checker runs your netlist in isolation: it checks that it is acyclic,
uses only the allowed gates with the right number of inputs, and is correct on all 64 input
pairs. The score is the checker's gate count. An LLM reviewer then confirms that your claim
matches the netlist and the check result, and a person confirms official results.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/09e3e148f2a944018075314a8ad42a0d11813e76/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
