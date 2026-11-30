/* Reads solutions of ext25 (16 column masks per line) for one derived design T and prints one solution per
 * isomorphism class of the resulting symmetric 2-(25,9,3) designs (points and blocks distinguished).
 * Canonical forms by nauty (densenauty, getcanon) on the graph with 51 vertices used in canon.py: points 0..24,
 * blocks 25..49, vertex 50 joined to all points.  Classes are compared by the complete canonical adjacency matrix.
 * usage: canonfilter T.txt < solutions > representatives        (T.txt: 72 integers, the 24 triples)
 * stderr: number of solutions read and number of classes.
 * build: gcc -O2 -I NAUTYDIR canonfilter.c NAUTYDIR/{nauty,nautil,naugraph,schreier,naurng}.o
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "nauty.h"

#define NV 51
#define MW 1

static graph (*seen)[NV * MW];
static long nseen = 0, capseen = 0;

int main(int argc, char **argv) {
    int T[24][3];
    FILE *f = fopen(argv[1], "r");
    if (!f) return 2;
    for (int i = 0; i < 24; i++)
        if (fscanf(f, "%d %d %d", &T[i][0], &T[i][1], &T[i][2]) != 3) return 2;
    fclose(f);
    static DEFAULTOPTIONS_GRAPH(options);
    statsblk stats;
    options.getcanon = TRUE;
    graph g[NV * MW], cg[NV * MW];
    int lab[NV], ptn[NV], orbits[NV];
    if (SETWORDSNEEDED(NV) != MW) return 3;
    nauty_check(WORDSIZE, MW, NV, NAUTYVERSIONID);
    unsigned col[16];
    long nread = 0;
    char line[1024];
    while (fgets(line, sizeof line, stdin)) {
        char *p = line;
        int ok = 1;
        for (int t = 0; t < 16; t++) {
            char *e;
            col[t] = (unsigned)strtoul(p, &e, 10);
            if (e == p) { ok = 0; break; }
            p = e;
        }
        if (!ok) continue;
        nread++;
        EMPTYGRAPH(g, MW, NV);
        for (int q = 0; q < 9; q++) ADDONEEDGE(g, q, 25, MW);
        for (int t = 0; t < 24; t++)
            for (int x = 0; x < 3; x++) ADDONEEDGE(g, T[t][x], 26 + t, MW);
        for (int c = 0; c < 16; c++)
            for (int t = 0; t < 24; t++)
                if ((col[c] >> t) & 1) ADDONEEDGE(g, 9 + c, 26 + t, MW);
        for (int q = 0; q < 25; q++) ADDONEEDGE(g, q, 50, MW);
        densenauty(g, lab, ptn, orbits, &options, &stats, MW, NV, cg);
        int found = 0;
        for (long s = 0; s < nseen && !found; s++)
            if (memcmp(seen[s], cg, sizeof cg) == 0) found = 1;
        if (!found) {
            if (nseen == capseen) {
                capseen = capseen ? 2 * capseen : 256;
                seen = realloc(seen, capseen * sizeof(*seen));
            }
            memcpy(seen[nseen++], cg, sizeof cg);
            fputs(line, stdout);
        }
    }
    fprintf(stderr, "read %ld classes %ld\n", nread, nseen);
    return 0;
}
