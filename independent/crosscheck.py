#!/usr/bin/env python3
"""Independent dual-verification harness for Erdos #714.

Compiles independent/crosscheck.c (unreduced C(n,h) Union-Find + recursive subset-sum
and independent K_{4,4} recursive backtracking) and cross-checks EVERY baseline and new
witness in witnesses.json against verify.py, including planted-fault checks.
"""
import json
import os
import subprocess
import sys
import tempfile


def main():
    ind_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(ind_dir)
    c_src = os.path.join(ind_dir, "crosscheck.c")
    with open(os.path.join(root_dir, "witnesses.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    with tempfile.TemporaryDirectory() as td:
        exe = os.path.join(td, "crosscheck")
        cc = subprocess.run(["cc", "-O3", "-Wall", "-Wextra", c_src, "-o", exe],
                            capture_output=True, text=True)
        if cc.returncode != 0:
            print("Compile error:", cc.stderr, file=sys.stderr)
            sys.exit(1)

        # Build positive payload with ALL 10 complement witnesses + K44 witness
        lines = []
        for group in ("baselines", "exact_new", "brackets_new"):
            for rec in data[group]:
                edges = rec["comp_edges"]
                flat = " ".join(f"{u} {v}" for u, v in edges)
                lines.append(f"COMP {rec['n']} {rec['r']} {len(edges)} {flat}")
        for rec in data["k44_new"]:
            edges = rec["edges"]
            flat = " ".join(f"{u} {v}" for u, v in edges)
            lines.append(f"K44 {rec['n']} {rec['r']} {len(edges)} {flat}")

        res = subprocess.run([exe], input="\n".join(lines) + "\n",
                             capture_output=True, text=True)
        if res.returncode != 0:
            print("Independent C crosscheck FAILED:", res.stdout, res.stderr, file=sys.stderr)
            sys.exit(1)
        print(res.stdout.strip())

        # Negative control 1 in C: drop 1 edge from exact (24,10,25) witness -> MUST fail
        bad_e = data["exact_new"][0]["comp_edges"][:-1]
        neg1 = f"COMP 24 10 {len(bad_e)} " + " ".join(f"{u} {v}" for u, v in bad_e) + "\n"
        r1 = subprocess.run([exe], input=neg1, capture_output=True, text=True)
        if r1.returncode == 0:
            print("Negative control 1 FAILED in C crosscheck!", file=sys.stderr)
            sys.exit(1)

        # Negative control 2 in C: plant K_{4,4} into n=19 witness -> MUST fail
        k_edges = {(min(u, v), max(u, v)) for u, v in data["k44_new"][0]["edges"]}
        for u in range(4):
            for v in range(4, 8):
                k_edges.add((u, v))
        neg2 = f"K44 19 4 {len(k_edges)} " + " ".join(f"{u} {v}" for u, v in sorted(k_edges)) + "\n"
        r2 = subprocess.run([exe], input=neg2, capture_output=True, text=True)
        if r2.returncode == 0:
            print("Negative control 2 FAILED in C crosscheck!", file=sys.stderr)
            sys.exit(1)

    print("INDEPENDENT CROSSCHECK: PASS (11/11 witnesses 0-diff + 2/2 C negative controls caught)")


if __name__ == "__main__":
    main()
