"""Gate Golf: 3-bit multiplier checker.

Reads one netlist as JSON on stdin and prints one JSON result on stdout.

Netlist:
  {"gates": [{"id": "g1", "op": "AND", "in": ["a0", "b0"]}, ...],
   "outputs": {"p0": "g1", "p1": ..., "p5": ...}}

Inputs are a0, a1, a2 (a = a0 + 2*a1 + 4*a2) and b0, b1, b2 likewise.
Outputs p0..p5 must equal the bits of a*b (p0 least significant) on all
64 input pairs. Every gate counts as one, NOT included. The circuit must be
acyclic; gates may be listed in any order.

Solvers can run it locally: python3 checkers/gate_golf.py < netlist.json
"""
import json
import re
import sys

INPUTS = ("a0", "a1", "a2", "b0", "b1", "b2")
OUTPUTS = ("p0", "p1", "p2", "p3", "p4", "p5")
MAX_GATES = 128
ID_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]{0,15}$")
OPS = {
    "AND": (2, lambda x, y: x & y),
    "OR": (2, lambda x, y: x | y),
    "XOR": (2, lambda x, y: x ^ y),
    "NAND": (2, lambda x, y: 1 ^ (x & y)),
    "NOR": (2, lambda x, y: 1 ^ (x | y)),
    "XNOR": (2, lambda x, y: 1 ^ x ^ y),
    "NOT": (1, lambda x: 1 ^ x),
}


def check(netlist):
    """Return (gate_count, rows_correct, reason). reason is "" on success."""
    if not isinstance(netlist, dict) or set(netlist) != {"gates", "outputs"}:
        return 0, 0, "netlist must have exactly the keys gates and outputs"
    gates, outputs = netlist["gates"], netlist["outputs"]
    if not isinstance(gates, list) or not 1 <= len(gates) <= MAX_GATES:
        return 0, 0, f"gates must be a list of 1 to {MAX_GATES} gates"
    count = len(gates)

    by_id = {}
    for i, gate in enumerate(gates):
        if not isinstance(gate, dict) or set(gate) != {"id", "op", "in"}:
            return count, 0, f"gate {i} must have exactly the keys id, op and in"
        gid, op, ins = gate["id"], gate["op"], gate["in"]
        if not isinstance(gid, str) or not ID_RE.match(gid):
            return count, 0, f"gate {i} has an invalid id"
        if gid in INPUTS or gid in by_id:
            return count, 0, f"gate id {gid} is an input name or a duplicate"
        if op not in OPS:
            return count, 0, f"gate {gid} has unknown op {op!r}"
        if not isinstance(ins, list) or len(ins) != OPS[op][0]:
            return count, 0, f"gate {gid}: {op} takes exactly {OPS[op][0]} input(s)"
        if not all(isinstance(s, str) for s in ins):
            return count, 0, f"gate {gid} has a non-string input"
        by_id[gid] = (op, ins)

    for gid, (_, ins) in by_id.items():
        for s in ins:
            if s not in INPUTS and s not in by_id:
                return count, 0, f"gate {gid} reads undefined signal {s!r}"

    if not isinstance(outputs, dict) or set(outputs) != set(OUTPUTS):
        return count, 0, "outputs must map exactly p0..p5 to signals"
    for name in OUTPUTS:
        s = outputs[name]
        if not isinstance(s, str) or (s not in INPUTS and s not in by_id):
            return count, 0, f"output {name} names an undefined signal"

    # Topological order (Kahn); anything left over sits on a cycle.
    pending = {gid: sum(1 for s in ins if s in by_id) for gid, (_, ins) in by_id.items()}
    readers = {gid: [] for gid in by_id}
    for gid, (_, ins) in by_id.items():
        for s in ins:
            if s in by_id:
                readers[s].append(gid)
    order = [gid for gid, n in pending.items() if n == 0]
    for gid in order:
        for r in readers[gid]:
            pending[r] -= 1
            if pending[r] == 0:
                order.append(r)
    if len(order) != len(by_id):
        return count, 0, "the circuit has a cycle"

    correct = 0
    first_wrong = None
    for a in range(8):
        for b in range(8):
            val = {f"a{k}": (a >> k) & 1 for k in range(3)}
            val.update({f"b{k}": (b >> k) & 1 for k in range(3)})
            for gid in order:
                op, ins = by_id[gid]
                val[gid] = OPS[op][1](*(val[s] for s in ins))
            got = sum(val[outputs[f"p{k}"]] << k for k in range(6))
            if got == a * b:
                correct += 1
            elif first_wrong is None:
                first_wrong = f"wrong on a={a}, b={b}: got {got}, expected {a * b}"
    if correct != 64:
        return count, correct, first_wrong
    return count, correct, ""


def main():
    try:
        netlist = json.load(sys.stdin)
        count, correct, reason = check(netlist)
    except Exception as exc:  # report, never crash
        count, correct, reason = 0, 0, f"could not read netlist: {type(exc).__name__}"
    count = max(0, min(count, MAX_GATES))
    print(json.dumps({
        "passed": reason == "",
        "gates": count,
        "rows_correct": correct,
        "reason": reason or "all 64 products correct",
    }))


if __name__ == "__main__":
    main()
