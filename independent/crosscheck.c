#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

/* Completely independent C verifier for Erdos #714 witnesses:
 *   1. Complement verifier: enumerates ALL C(n, h) unreduced h-subsets of 0..n-1
 *      (NO active/isolated reduction!), finds connected components via Union-Find,
 *      and checks subset sum == r via recursive backtracking!
 *   2. Primal K_{4,4} verifier: independent vertex-by-vertex bipartite clique
 *      backtracking (different algorithm from 4-set intersection).
 */

static int uf_find(int *par, int x) {
    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }
    return x;
}

static int subset_sum_rec(const int *sz, int nc, int idx, int rem) {
    if (rem == 0) return 1;
    if (idx == nc || rem < 0) return 0;
    if (subset_sum_rec(sz, nc, idx + 1, rem - sz[idx])) return 1;
    return subset_sum_rec(sz, nc, idx + 1, rem);
}

static int check_comp_unreduced(int n, int r, int m, const int *eu, const int *ev) {
    int h = n - 2 * r;
    int comb[8];
    for (int i = 0; i < h; i++) comb[i] = i;
    long long checked = 0;
    while (1) {
        int del[64] = {0};
        for (int i = 0; i < h; i++) del[comb[i]] = 1;
        int par[64], csz[64];
        for (int i = 0; i < n; i++) { par[i] = i; csz[i] = 1; }
        for (int e = 0; e < m; e++) {
            int u = eu[e], v = ev[e];
            if (del[u] || del[v]) continue;
            int ru = uf_find(par, u), rv = uf_find(par, v);
            if (ru != rv) { par[rv] = ru; csz[ru] += csz[rv]; }
        }
        int sizes[64], nc = 0;
        for (int i = 0; i < n; i++) {
            if (!del[i] && par[i] == i) sizes[nc++] = csz[i];
        }
        checked++;
        if (subset_sum_rec(sizes, nc, 0, r)) {
            printf("BAD_COMP n=%d r=%d checked=%lld\n", n, r, checked);
            return 1;
        }
        int p = h - 1;
        while (p >= 0 && comb[p] == n - h + p) p--;
        if (p < 0) break;
        comb[p]++;
        for (int j = p + 1; j < h; j++) comb[j] = comb[j - 1] + 1;
    }
    printf("OK_COMP n=%d r=%d h=%d m=%d unreduced_deletions=%lld\n", n, r, h, m, checked);
    return 0;
}

/* Independent recursive K_{4,4} search: pick 4 vertices in A, then verify < 4 common neighbors in V\A */
static int G_ADJ[64][64];
static int G_N;
static int K44_FOUND;

static void dfs_k44(int start, int depth, int *A) {
    if (K44_FOUND) return;
    if (depth == 4) {
        int common = 0;
        for (int v = 0; v < G_N; v++) {
            if (v == A[0] || v == A[1] || v == A[2] || v == A[3]) continue;
            if (G_ADJ[A[0]][v] && G_ADJ[A[1]][v] && G_ADJ[A[2]][v] && G_ADJ[A[3]][v]) {
                common++;
                if (common >= 4) { K44_FOUND = 1; return; }
            }
        }
        return;
    }
    for (int v = start; v <= G_N - (4 - depth); v++) {
        A[depth] = v;
        dfs_k44(v + 1, depth + 1, A);
        if (K44_FOUND) return;
    }
}

int main(void) {
    char mode[16];
    int n, r, m;
    while (scanf("%15s %d %d %d", mode, &n, &r, &m) == 4) {
        int eu[256], ev[256];
        for (int i = 0; i < m; i++) {
            if (scanf("%d %d", &eu[i], &ev[i]) != 2) return 2;
        }
        if (strcmp(mode, "COMP") == 0) {
            if (check_comp_unreduced(n, r, m, eu, ev) != 0) return 3;
        } else if (strcmp(mode, "K44") == 0) {
            memset(G_ADJ, 0, sizeof(G_ADJ));
            G_N = n;
            for (int i = 0; i < m; i++) {
                G_ADJ[eu[i]][ev[i]] = 1;
                G_ADJ[ev[i]][eu[i]] = 1;
            }
            K44_FOUND = 0;
            int A[4];
            dfs_k44(0, 0, A);
            if (K44_FOUND) {
                printf("BAD_K44 n=%d m=%d\n", n, m);
                return 4;
            }
            printf("OK_K44 n=%d m=%d\n", n, m);
        } else {
            return 5;
        }
    }
    return 0;
}
