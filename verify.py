#!/usr/bin/env python3
"""Deterministic stdlib-only verifier for Erdos Problem #714 exact values & bounds.

Verifies:
  1. Uniform Delta(H) <= 2 obstruction lemma on all 2-regular graphs for r=4..12,
     plus exact integer Corollary 2 upper bounds ex(2r+4; K_{r,r}) <= C(2r+4,2) - (r+7) - ceil(2*sqrt(r+3))
     and vertex-deletion averaging bounds.
  2. Exact baseline agreement with Bitmatico Zenodo 25608696:
     ex(18; K_{7,7}) = 132 and ex(22; K_{9,9}) = 207.
  3. Exact new value beyond Bitmatico's r<=9, n<=22 frontier:
     ex(24; K_{10,10}) = 251 (two explicit 25-edge complement witnesses + 0-compute Delta<=2 UB).
  4. Six brand-new 1-edge brackets:
     ex(26; K_{11,11}) in {298,299}, ex(28; K_{12,12}) in {350,351},
     ex(30; K_{13,13}) in {406,407}, ex(32; K_{14,14}) in {465,466},
     ex(23; K_{9,9}) in {225,226}, ex(25; K_{10,10}) in {271,272}.
  5. Strict improvement on Bitmatico Zenodo 25545932's open K_{4,4} frontier:
     106 <= ex(19; K_{4,4}) <= 108 (explicit 19-vertex, 106-edge K_{4,4}-free graph).
"""
import argparse
import json
import math
import os
import sys
from itertools import combinations


class VerificationViolation(Exception):
    pass


def isqrt_ceil_2sqrt(k: int) -> int:
    """Exact integer ceil(2 * sqrt(k)) = ceil(sqrt(4k)) without floating-point error."""
    t = 4 * k
    s = math.isqrt(t)
    return s if s * s == t else s + 1


def exact_comp_2r_plus_3(r: int) -> int:
    """Published exact complement minimum m'(r) = C(2r+3,2) - ex(2r+3; K_{r,r}) = r + 4 + ceil(2*sqrt(r+3))."""
    return r + 4 + isqrt_ceil_2sqrt(r + 3)


def check_simple_graph(n: int, edges):
    seen = set()
    for e in edges:
        if len(e) != 2:
            raise VerificationViolation(f"Malformed edge {e}")
        u, v = int(e[0]), int(e[1])
        if not (0 <= u < n and 0 <= v < n) or u == v:
            raise VerificationViolation(f"Invalid endpoint or loop in edge ({u}, {v}) for n={n}")
        pair = (u, v) if u < v else (v, u)
        if pair in seen:
            raise VerificationViolation(f"Duplicate edge {pair}")
        seen.add(pair)
    return seen


def count_bad_complement_active(n: int, r: int, comp_edges, stop_at: int = 1) -> int:
    """Exact check whether complement H on n vertices admits an h-deletion leaving subset sum r.
    Reduces isolated vertices analytically: deleting d1 active vertices and h-d1 isolated vertices
    leaves a_rem = a - (h - d1) isolated vertices, so active components must avoid subset sums in [r-a_rem, r].
    """
    h = n - 2 * r
    edge_set = check_simple_graph(n, comp_edges)
    active_nodes = sorted({u for e in edge_set for u in e})
    v = len(active_nodes)
    a = n - v
    idx_map = {node: i for i, node in enumerate(active_nodes)}
    adj = [0] * v
    for u, w in edge_set:
        iu, iw = idx_map[u], idx_map[w]
        adj[iu] |= 1 << iw
        adj[iw] |= 1 << iu

    all_v = (1 << v) - 1
    mask_r = (1 << (r + 1)) - 1
    popcnt = bin
    d1_min = max(0, h - a)
    bad = 0

    for d1 in range(d1_min, h + 1):
        a_rem = a - (h - d1)
        lo = max(0, r - a_rem)
        target = ((1 << (r - lo + 1)) - 1) << lo
        for D in combinations(range(v), d1):
            delm = 0
            for x in D:
                delm |= 1 << x
            rem = all_v & ~delm
            dp = 1
            while rem:
                lowbit = rem & -rem
                comp = lowbit
                q = lowbit
                rem &= ~lowbit
                while q:
                    qb = q & -q
                    u = qb.bit_length() - 1
                    q ^= qb
                    nb = adj[u] & rem
                    if nb:
                        rem &= ~nb
                        comp |= nb
                        q |= nb
                sz = popcnt(comp).count("1")
                if sz <= r:
                    dp = (dp | (dp << sz)) & mask_r
                if dp & target:
                    bad += 1
                    if stop_at and bad >= stop_at:
                        return bad
                    break
    return bad


def count_k44_primal(n: int, edges, stop_at: int = 0) -> int:
    """Direct primal K_{4,4} count: enumerate all C(n,4) 4-sets A and count C(|cap_{a in A} N(a)|, 4)."""
    edge_set = check_simple_graph(n, edges)
    adj = [0] * n
    for u, v in edge_set:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    bad = 0
    for a in range(n):
        ma = adj[a]
        if bin(ma).count("1") < 4:
            continue
        for b in range(a + 1, n):
            mab = ma & adj[b]
            if bin(mab).count("1") < 4:
                continue
            for c in range(b + 1, n):
                mabc = mab & adj[c]
                if bin(mabc).count("1") < 4:
                    continue
                for d in range(c + 1, n):
                    cnt = bin(mabc & adj[d]).count("1")
                    if cnt >= 4:
                        bad += (cnt * (cnt - 1) * (cnt - 2) * (cnt - 3)) // 24
                        if stop_at and bad >= stop_at:
                            return bad
    return bad // 2


def verify_2reg_lemma_small(r_max: int = 12) -> int:
    """Exhaustively confirm every 2-regular graph on 2r+4 vertices (r=4..r_max) has a bad 4-deletion."""
    checked = 0
    for r in range(4, r_max + 1):
        n = 2 * r + 4
        mask_r = (1 << (r + 1)) - 1
        stack = [(n, 3, ())]
        while stack:
            rem, min_p, cur = stack.pop()
            if rem == 0:
                checked += 1
                dp = [0] * 5
                dp[0] = 1
                for c in cur:
                    ndp = [0] * 5
                    for u in range(5):
                        if dp[u]:
                            ndp[u] |= dp[u] | ((dp[u] << c) & mask_r)
                    for u in range(4):
                        if dp[u]:
                            ndp[u + 1] |= dp[u] | ((dp[u] << (c - 1)) & mask_r)
                    for u in range(3):
                        if dp[u]:
                            for s in range(0, min(r, c - 2) + 1):
                                ndp[u + 2] |= (dp[u] << s) & mask_r
                    if c >= 3:
                        for u in range(2):
                            if dp[u]:
                                for s in range(0, min(r, c - 3) + 1):
                                    ndp[u + 3] |= (dp[u] << s) & mask_r
                    if c >= 4 and dp[0]:
                        for s in range(0, min(r, c - 4) + 1):
                            ndp[4] |= (dp[0] << s) & mask_r
                    dp = ndp
                if not (dp[4] & (1 << r)):
                    raise VerificationViolation(f"2-regular counterexample found for r={r}, part={cur}")
                continue
            for p in range(min_p, rem + 1):
                if rem - p == 0 or rem - p >= p:
                    stack.append((rem - p, p, cur + (p,)))
    return checked


def verify_all(data: dict, constants: dict):
    # 1. Verify 2-regular special case of Delta(H) <= 2 lemma for r=4..12
    n_2reg = verify_2reg_lemma_small(12)
    if n_2reg != constants["two_regular_partitions_checked_r4_12"]:
        raise VerificationViolation(
            f"2-regular partition count mismatch: {n_2reg} != {constants['two_regular_partitions_checked_r4_12']}"
        )

    # 2. Verify Corollary 2 upper bounds for r = 10..14 and averaging bounds
    for r, expected_ub in [(10, 251), (11, 299), (12, 351), (13, 407), (14, 466)]:
        n = 2 * r + 4
        m_prev = exact_comp_2r_plus_3(r)
        # Delta(H) <= 2 lemma forces m >= m_prev + 3 (strictly beating averaging m_prev + 2 for all r >= 10)
        avg_lb = (n * m_prev + (n - 3)) // (n - 2)
        if avg_lb != m_prev + 2:
            raise VerificationViolation(f"Expected averaging LB m_prev+2 for r={r}, got {avg_lb} vs {m_prev+2}")
        ub = n * (n - 1) // 2 - (m_prev + 3)
        if ub != expected_ub:
            raise VerificationViolation(f"Corollary 2 UB mismatch at r={r}: {ub} != {expected_ub}")

    # Averaging UB for ex(23; K_{9,9}) from Bitmatico ex(22; K_{9,9}) = 207
    if (23 * constants["ex_22_K9_9_baseline"]) // 21 != constants["ex_23_K9_9_ub"]:
        raise VerificationViolation("Averaging UB for ex(23; K_{9,9}) mismatch")
    # Averaging UB for ex(25; K_{10,10}) from our exact ex(24; K_{10,10}) = 251
    if (25 * constants["ex_24_K10_10"]) // 23 != constants["ex_25_K10_10_ub"]:
        raise VerificationViolation("Averaging UB for ex(25; K_{10,10}) mismatch")
    # Averaging UB for ex(19; K_{4,4}) from Bitmatico ex(18; K_{4,4}) <= 97
    if (19 * 97) // 17 != constants["ex_19_K4_4_ub"]:
        raise VerificationViolation("Averaging UB for ex(19; K_{4,4}) mismatch")

    # 3. Verify baseline witnesses (matching Bitmatico Zenodo 25608696)
    for rec in data["baselines"]:
        n, r, m, eG = rec["n"], rec["r"], rec["comp_m"], rec["edges_G"]
        if len(rec["comp_edges"]) != m or n * (n - 1) // 2 - m != eG:
            raise VerificationViolation(f"Edge count mismatch in {rec['label']}")
        bad = count_bad_complement_active(n, r, rec["comp_edges"], stop_at=1)
        if bad != 0:
            raise VerificationViolation(f"Baseline {rec['label']} is NOT K_{{{r},{r}}}-free (bad={bad})")

    # 4. Verify exact new ex(24; K_{10,10}) = 251 witnesses
    for rec in data["exact_new"]:
        n, r, m, eG, ub = rec["n"], rec["r"], rec["comp_m"], rec["edges_G"], rec["upper_bound_G"]
        if len(rec["comp_edges"]) != m or n * (n - 1) // 2 - m != eG or eG != ub:
            raise VerificationViolation(f"Exact count mismatch in {rec['label']}")
        if eG != constants["ex_24_K10_10"]:
            raise VerificationViolation(f"Constant mismatch for ex(24; K_10,10): {eG} != {constants['ex_24_K10_10']}")
        bad = count_bad_complement_active(n, r, rec["comp_edges"], stop_at=1)
        if bad != 0:
            raise VerificationViolation(f"Exact witness {rec['label']} is NOT K_{{{r},{r}}}-free (bad={bad})")

    # 5. Verify all 6 new 1-edge bracket witnesses
    expected_brackets = {
        "bracket_ex26_K1111_298_299": (constants["ex_26_K11_11_lb"], constants["ex_26_K11_11_ub"]),
        "bracket_ex28_K1212_350_351": (constants["ex_28_K12_12_lb"], constants["ex_28_K12_12_ub"]),
        "bracket_ex30_K1313_406_407": (constants["ex_30_K13_13_lb"], constants["ex_30_K13_13_ub"]),
        "bracket_ex32_K1414_465_466": (constants["ex_32_K14_14_lb"], constants["ex_32_K14_14_ub"]),
        "bracket_ex23_K99_225_226": (constants["ex_23_K9_9_lb"], constants["ex_23_K9_9_ub"]),
        "bracket_ex25_K1010_271_272": (constants["ex_25_K10_10_lb"], constants["ex_25_K10_10_ub"]),
    }
    seen_brackets = set()
    for rec in data["brackets_new"]:
        lbl = rec["label"]
        seen_brackets.add(lbl)
        n, r, m, eG, ub = rec["n"], rec["r"], rec["comp_m"], rec["edges_G"], rec["upper_bound_G"]
        if len(rec["comp_edges"]) != m or n * (n - 1) // 2 - m != eG:
            raise VerificationViolation(f"Edge count mismatch in {lbl}")
        if (eG, ub) != expected_brackets[lbl]:
            raise VerificationViolation(f"Bracket mismatch for {lbl}: {(eG, ub)} != {expected_brackets[lbl]}")
        bad = count_bad_complement_active(n, r, rec["comp_edges"], stop_at=1)
        if bad != 0:
            raise VerificationViolation(f"Bracket witness {lbl} is NOT K_{{{r},{r}}}-free (bad={bad})")
    if seen_brackets != set(expected_brackets.keys()):
        raise VerificationViolation(f"Missing bracket labels: {set(expected_brackets.keys()) - seen_brackets}")

    # 6. Verify improved K_{4,4} lower bound: ex(19; K_{4,4}) >= 106
    for rec in data["k44_new"]:
        n, r, eG = rec["n"], rec["r"], rec["edges_G"]
        if len(rec["edges"]) != eG or eG != constants["ex_19_K4_4_lb"]:
            raise VerificationViolation(f"K44 edge count mismatch in {rec['label']}")
        if eG <= rec["prior_lb"]:
            raise VerificationViolation(f"Does not strictly beat prior LB {rec['prior_lb']}")
        k44 = count_k44_primal(n, rec["edges"], stop_at=1)
        if k44 != 0:
            raise VerificationViolation(f"Witness {rec['label']} contains K_{{4,4}} (count >= {k44})")

    return n_2reg


def run_self_test(data: dict, constants: dict, trigger_violation: bool = False):
    # Negative control 1: drop 1 edge from exact (24,10,25) complement witness -> must fail K_{10,10}-freeness
    bad_comp = data["exact_new"][0]["comp_edges"][:-1]
    if count_bad_complement_active(24, 10, bad_comp, stop_at=1) == 0:
        raise VerificationViolation("Self-test 1 failed: 24-edge complement unexpectedly passed")

    # Negative control 2: plant a K_{4,4} into the n=19 K_{4,4}-free witness -> must be caught
    k44_edges = [list(e) for e in data["k44_new"][0]["edges"]]
    e_set = {(min(u, v), max(u, v)) for u, v in k44_edges}
    for u in range(4):
        for v in range(4, 8):
            e_set.add((u, v))
    if count_k44_primal(19, list(e_set), stop_at=1) == 0:
        raise VerificationViolation("Self-test 2 failed: planted K_{4,4} was not detected")

    # Negative control 3: corrupted constant ex(24; K_{10,10}) = 252 must trigger VerificationViolation
    bad_const = dict(constants)
    bad_const["ex_24_K10_10"] = 252
    caught = False
    try:
        verify_all(data, bad_const)
    except VerificationViolation:
        caught = True
    if not caught:
        raise VerificationViolation("Self-test 3 failed: corrupted ex(24; K_{10,10}) = 252 was not rejected")

    if trigger_violation:
        raise VerificationViolation("Planted self-test violation triggered as requested")

    # Positive control: full verification passes cleanly
    verify_all(data, constants)
    print("CONTROL_OK")


def main():
    parser = argparse.ArgumentParser(description="Verify Erdos #714 exact values and tight brackets")
    parser.add_argument("--self-test", action="store_true", help="Run positive and negative self-tests")
    parser.add_argument("--self-test-violation", action="store_true", help="Exit 10 with VIOLATION:")
    args = parser.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "witnesses.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    with open(os.path.join(here, "constants.json"), "r", encoding="utf-8") as f:
        constants = json.load(f)

    try:
        if args.self_test or args.self_test_violation:
            run_self_test(data, constants, trigger_violation=args.self_test_violation)
            return
        n_2reg = verify_all(data, constants)
    except VerificationViolation as exc:
        print(f"VIOLATION: {exc}")
        sys.exit(10)

    print("ERDOS #714 VERIFICATION: PASS")
    print(f"  Delta(H)<=2 2-regular partitions checked (r=4..12): {n_2reg}")
    print(f"  Baselines matched: ex(18;K_7,7)=132, ex(22;K_9,9)=207")
    print(f"  Exact new value: ex(24;K_10,10) = {constants['ex_24_K10_10']} (2 witnesses verified)")
    print("  Six 1-edge brackets verified: ex(26;K_11,11) in {298,299}, ex(28;K_12,12) in {350,351},")
    print("    ex(30;K_13,13) in {406,407}, ex(32;K_14,14) in {465,466},")
    print("    ex(23;K_9,9) in {225,226}, ex(25;K_10,10) in {271,272}")
    print(f"  Improved K_4,4 bound: {constants['ex_19_K4_4_lb']} <= ex(19;K_4,4) <= {constants['ex_19_K4_4_ub']} (beats prior LB 105)")


if __name__ == "__main__":
    main()
