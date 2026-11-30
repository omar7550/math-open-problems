/* Independent classification of ternary codes of length 19 whose pairwise
 * differences have composition (13,3,3) ("+10 codes"), and of their completions
 * to 19-row matrices with pairwise compositions (13,3,3) or (3,8,8).
 *
 * Equivalence: coordinate permutations, translations (independent cyclic shift
 * of the symbols in each coordinate) and row permutations; optionally global
 * negation.  Canonical form: nauty on a coloured digraph with one vertex per
 * row and a directed 3-cycle of symbol vertices per coordinate (no base row).
 *
 * modes:
 *   classify levels OUT          classes of +10 codes of sizes 1..14
 *   classify complete a LEV OUT part nparts   completions of all size-a codes
 *   classify compare BUNDLE OUT1 OUT2 ...     compare with a list of matrices
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include "nauty.h"
#include "nautinv.h"

#define N 19
#define FULL ((1u<<N)-1u)
#define MAXR 19
#define NVMAX (MAXR+3*N)
#define MWMAX 2

typedef struct { uint32_t m1, m2; } vec;
typedef struct { vec r[MAXR]; } code_t;
typedef struct { uint64_t h; int n; setword w[NVMAX*MWMAX]; } canon_t;
typedef struct { canon_t *c; int n, cap; } cset;

static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static inline int val(vec v, int c){ return ((v.m1>>c)&1u) ? 1 : (((v.m2>>c)&1u) ? 2 : 0); }
static inline void prof(vec u, vec v, int *c1, int *c2){
    uint32_t u0 = FULL & ~(u.m1|u.m2), v0 = FULL & ~(v.m1|v.m2);
    uint32_t d1 = (u0 & v.m1) | (u.m1 & v.m2) | (u.m2 & v0);
    uint32_t d2 = (u0 & v.m2) | (u.m1 & v0) | (u.m2 & v.m1);
    *c1 = __builtin_popcount(d1); *c2 = __builtin_popcount(d2);
}
static inline int plus10(vec u, vec v){ int a,b; prof(u,v,&a,&b); return a==3 && b==3; }
static inline int minus5(vec u, vec v){ int a,b; prof(u,v,&a,&b); return a==8 && b==8; }

static void canon_rows(const vec *rows, int m, int negate, canon_t *out){
    static graph g[NVMAX*MWMAX], cg[NVMAX*MWMAX];
    static int lab[NVMAX], ptn[NVMAX], orbits[NVMAX];
    static DEFAULTOPTIONS_DIGRAPH(options);
    statsblk stats;
    int n = m + 3*N, mm = SETWORDSNEEDED(n);
    options.getcanon = TRUE; options.defaultptn = FALSE;
    EMPTYGRAPH(g, mm, n);
    for (int c=0;c<N;c++) for (int x=0;x<3;x++) ADDONEARC(g, m+3*c+x, m+3*c+(x+1)%3, mm);
    for (int i=0;i<m;i++) for (int c=0;c<N;c++){
        int x = val(rows[i], c); if (negate) x = (3-x)%3;
        ADDONEARC(g, i, m+3*c+x, mm); ADDONEARC(g, m+3*c+x, i, mm);
    }
    for (int i=0;i<n;i++){ lab[i]=i; ptn[i]=1; }
    ptn[m-1]=0; ptn[n-1]=0;
    densenauty(g, lab, ptn, orbits, &options, &stats, mm, n, cg);
    memset(out, 0, sizeof *out);
    out->n = n;
    memcpy(out->w, cg, sizeof(setword)*(size_t)mm*n);
    uint64_t h = 1469598103934665603ULL;
    for (int i=0;i<mm*n;i++){ h ^= (uint64_t)out->w[i]; h *= 1099511628211ULL; h ^= h>>29; }
    out->h = h;
}
static int canon_eq(const canon_t *a, const canon_t *b){ return a->h==b->h && a->n==b->n && !memcmp(a->w,b->w,sizeof a->w); }
static int cset_find(const cset *s, const canon_t *x){ for (int i=0;i<s->n;i++) if (canon_eq(&s->c[i],x)) return i; return -1; }
static int cset_add(cset *s, const canon_t *x){
    if (s->n==s->cap){ s->cap = s->cap ? 2*s->cap : 64; s->c = realloc(s->c, sizeof(canon_t)*s->cap); if(!s->c){perror("realloc");exit(1);} }
    s->c[s->n] = *x; return s->n++;
}
static void print_row(FILE *f, vec v){ for (int c=0;c<N;c++) fputc('0'+val(v,c), f); fputc('\n', f); }
static int parse_row(const char *s, vec *v){
    v->m1 = v->m2 = 0;
    for (int c=0;c<N;c++){ if (s[c]=='1') v->m1 |= 1u<<c; else if (s[c]=='2') v->m2 |= 1u<<c; else if (s[c]!='0') return 0; }
    return (s[N]=='\n' || s[N]=='\0' || s[N]=='\r');
}

/* ------------------------------------------------------------ levels */
static uint32_t sub3[969]; static int nsub3;
static void build_sub3(void){ nsub3=0; for (int a=0;a<N;a++) for (int b=a+1;b<N;b++) for (int c=b+1;c<N;c++) sub3[nsub3++] = (1u<<a)|(1u<<b)|(1u<<c); }

static int do_levels(const char *outfile){
    build_sub3();
    vec *base = malloc(sizeof(vec)*969*560); int nbase=0;
    for (int i=0;i<nsub3;i++) for (int j=0;j<nsub3;j++) if (!(sub3[i]&sub3[j])){ base[nbase].m1=sub3[i]; base[nbase].m2=sub3[j]; nbase++; }
    printf("base vectors with composition (13,3,3): %d\n", nbase);
    code_t *reps[16]; int nreps[16]; cset sets[16];
    memset(nreps,0,sizeof nreps); memset(sets,0,sizeof sets); memset(reps,0,sizeof reps);
    reps[1] = calloc(1,sizeof(code_t)); nreps[1]=1;
    { canon_t cf; canon_rows(reps[1][0].r,1,0,&cf); cset_add(&sets[1],&cf); }
    double t0=now();
    for (int m=1;m<=14;m++){
        int cap=0; long calls=0; long totcand=0;
        for (int ri=0;ri<nreps[m];ri++){
            code_t R = reps[m][ri];
            for (int bi=0;bi<nbase;bi++){
                vec w = base[bi]; int ok=1;
                for (int i=1;i<m;i++) if (!plus10(R.r[i],w)){ ok=0; break; }
                if (!ok) continue;
                totcand++;
                if (m+1 > MAXR) continue;
                code_t C = R; C.r[m]=w; canon_t cf; canon_rows(C.r,m+1,0,&cf); calls++;
                if (cset_find(&sets[m+1],&cf)<0){
                    cset_add(&sets[m+1],&cf);
                    if (nreps[m+1]==cap){ cap = cap?2*cap:64; reps[m+1]=realloc(reps[m+1],sizeof(code_t)*cap); }
                    reps[m+1][nreps[m+1]++] = C;
                }
            }
        }
        printf("size %2d -> %2d: classes(no conj) at size %d = %d   extensions tested = %ld   t=%.1fs\n", m, m+1, m+1, nreps[m+1], calls, now()-t0);
        fflush(stdout);
        if (nreps[m+1]==0) break;
    }
    printf("\nsize : classes without negation : self-conjugate : classes with negation\n");
    for (int m=1;m<=15;m++){
        if (m>1 && nreps[m-1]==0) break;
        int self=0;
        for (int i=0;i<nreps[m];i++){
            canon_t cf; canon_rows(reps[m][i].r,m,1,&cf);
            int j = cset_find(&sets[m],&cf);
            if (j<0){ printf("ERROR: negated class missing at size %d rep %d\n", m, i); return 1; }
            if (j==i) self++;
        }
        printf("%2d : %4d : %4d : %4d\n", m, nreps[m], self, (nreps[m]+self)/2);
    }
    FILE *f = fopen(outfile,"w"); if(!f){perror(outfile);return 1;}
    for (int m=1;m<=14;m++) for (int i=0;i<nreps[m];i++){
        fprintf(f,"CODE size=%d idx=%d\n", m, i);
        for (int k=0;k<m;k++) print_row(f, reps[m][i].r[k]);
    }
    fclose(f);
    return 0;
}

/* ------------------------------------------------------------ completions */
static uint64_t *adj; static int W, nR, K, A; static vec *Rl; static int cur[MAXR];
static uint64_t *cstack[MAXR+1];
static code_t seed; static cset found; static long *found_hits; static code_t *found_rep; static int found_cap;
static long hits_seed; static FILE *outf; static int seed_idx;

static void gram_type(const vec *rows, int m, char *buf){
    int par[MAXR]; for (int i=0;i<m;i++) par[i]=i;
    int bad=0;
    for (int i=0;i<m;i++) for (int j=i+1;j<m;j++){
        if (plus10(rows[i],rows[j])){ int a=i,b=j; while(par[a]!=a)a=par[a]; while(par[b]!=b)b=par[b]; if(a!=b)par[b]=a; }
        else if (!minus5(rows[i],rows[j])) bad=1;
    }
    int root[MAXR], sz[MAXR]; memset(sz,0,sizeof sz);
    for (int i=0;i<m;i++){ int a=i; while(par[a]!=a)a=par[a]; root[i]=a; sz[a]++; }
    int clique=1;
    for (int i=0;i<m;i++) for (int j=i+1;j<m;j++) if (root[i]==root[j] && !plus10(rows[i],rows[j])) clique=0;
    int s[MAXR], ns=0; for (int i=0;i<m;i++) if (sz[i]) s[ns++]=sz[i];
    for (int i=0;i<ns;i++) for (int j=i+1;j<ns;j++) if (s[j]>s[i]){int t=s[i];s[i]=s[j];s[j]=t;}
    char *p=buf; p+=sprintf(p,"(");
    for (int i=0;i<ns;i++) p+=sprintf(p,"%s%d", i?",":"", s[i]);
    p+=sprintf(p,")%s%s", clique?"":" NOT-CLIQUE-UNION", bad?" BAD-PAIR":"");
}

static void report(void){
    code_t C = seed;
    for (int i=0;i<K;i++) C.r[A+i] = Rl[cur[i]];
    canon_t cf; canon_rows(C.r, MAXR, 0, &cf);
    int j = cset_find(&found,&cf);
    if (j<0){
        j = cset_add(&found,&cf);
        if (j>=found_cap){ found_cap = found_cap?2*found_cap:64; found_hits=realloc(found_hits,sizeof(long)*found_cap); found_rep=realloc(found_rep,sizeof(code_t)*found_cap); }
        found_hits[j]=0; found_rep[j]=C;
        char gt[128]; gram_type(C.r,MAXR,gt);
        fprintf(outf,"REP a=%d seed=%d type=%s\n", A, seed_idx, gt);
        for (int k=0;k<MAXR;k++) print_row(outf, C.r[k]);
        fflush(outf);
    }
    found_hits[j]++; hits_seed++;
}
static int color_ok(const uint64_t *cand, int need){
    /* greedy colouring; returns 0 if the candidate set is covered by fewer than `need` independent sets */
    uint64_t U[W], Q[W]; memcpy(U,cand,sizeof(uint64_t)*W);
    int colors=0;
    for(;;){
        int any=0; for (int t=0;t<W;t++) if (U[t]){any=1;break;}
        if (!any) return 0;
        colors++; if (colors>=need) return 1;
        memcpy(Q,U,sizeof(uint64_t)*W);
        for (int t=0;t<W;t++) while (Q[t]){
            int v = t*64 + __builtin_ctzll(Q[t]);
            U[t] &= ~(1ULL<<(v&63)); Q[t] &= ~(1ULL<<(v&63));
            const uint64_t *av = adj + (size_t)v*W;
            /* keep in Q only non-neighbours of v */
            for (int s=t;s<W;s++) Q[s] &= ~av[s];
        }
    }
}
static void rec(uint64_t *cand, int depth){
    if (depth==K){ report(); return; }
    int need = K-depth, pc=0;
    for (int t=0;t<W;t++) pc += __builtin_popcountll(cand[t]);
    if (pc<need) return;
    if (need>=2 && !color_ok(cand,need)) return;
    uint64_t *nc = cstack[depth+1];
    for (int t=0;t<W;t++) while (cand[t]){
        int v = t*64 + __builtin_ctzll(cand[t]);
        cand[t] &= cand[t]-1; pc--;
        if (pc < need-1) return;
        const uint64_t *av = adj + (size_t)v*W;
        for (int s=0;s<W;s++) nc[s] = cand[s] & av[s];
        cur[depth]=v; rec(nc, depth+1);
    }
}
static int read_codes(const char *file, int size, code_t **out){
    FILE *f=fopen(file,"r"); if(!f){perror(file);exit(1);}
    char line[256]; int n=0, cap=0, cursz=-1, row=0; code_t C; *out=NULL;
    while (fgets(line,sizeof line,f)){
        if (!strncmp(line,"CODE",4)){ sscanf(line,"CODE size=%d",&cursz); row=0; memset(&C,0,sizeof C); continue; }
        if (cursz==size){
            if (!parse_row(line,&C.r[row])){ fprintf(stderr,"bad row\n"); exit(1); }
            row++;
            if (row==size){ if(n==cap){cap=cap?2*cap:64; *out=realloc(*out,sizeof(code_t)*cap);} (*out)[n++]=C; }
        }
    }
    fclose(f); return n;
}
static int do_complete(int a, const char *levfile, const char *outfile, int part, int nparts){
    code_t *seeds; int ns = read_codes(levfile,a,&seeds);
    A=a; K=MAXR-a;
    build_sub3();
    /* all vectors with composition (3 zeros, 8 ones, 8 twos) */
    size_t nb2=0; vec *b2 = malloc(sizeof(vec)*(size_t)969*12870);
    for (int i=0;i<nsub3;i++){
        int pos[16], np=0; for (int c=0;c<N;c++) if (!((sub3[i]>>c)&1u)) pos[np++]=c;
        for (uint32_t s=0;s<(1u<<16);s++) if (__builtin_popcount(s)==8){
            uint32_t m1=0,m2=0; for (int t=0;t<16;t++){ if ((s>>t)&1u) m1|=1u<<pos[t]; else m2|=1u<<pos[t]; }
            b2[nb2].m1=m1; b2[nb2].m2=m2; nb2++;
        }
    }
    outf=fopen(outfile,"w"); if(!outf){perror(outfile);return 1;}
    printf("a=%d: %d seeds, need %d more rows, base(3,8,8)=%zu, part %d/%d\n", a, ns, K, nb2, part, nparts); fflush(stdout);
    long tothits=0, totR=0; int nseeds=0, maxR=0; double t0=now();
    for (int si=0;si<ns;si++){
        if (si%nparts!=part) continue;
        seed = seeds[si]; seed_idx=si; hits_seed=0; nseeds++;
        if (seed.r[0].m1 || seed.r[0].m2){ fprintf(stderr,"seed without zero vector\n"); return 1; }
        int cap=1024; Rl=malloc(sizeof(vec)*cap); nR=0;
        for (size_t bi=0;bi<nb2;bi++){
            vec w=b2[bi]; int ok=1;
            for (int i=1;i<a;i++) if (!minus5(seed.r[i],w)){ok=0;break;}
            if (!ok) continue;
            if (nR==cap){cap*=2; Rl=realloc(Rl,sizeof(vec)*cap);}
            Rl[nR++]=w;
        }
        totR+=nR; if(nR>maxR)maxR=nR;
        if (nR>=K && K>0){
            W=(nR+63)/64; adj=calloc((size_t)nR*W,sizeof(uint64_t));
            for (int i=0;i<nR;i++) for (int j=i+1;j<nR;j++) if (plus10(Rl[i],Rl[j])||minus5(Rl[i],Rl[j])){
                adj[(size_t)i*W+(j>>6)] |= 1ULL<<(j&63); adj[(size_t)j*W+(i>>6)] |= 1ULL<<(i&63);
            }
            for (int d=0;d<=K;d++) cstack[d]=malloc(sizeof(uint64_t)*W);
            for (int t=0;t<W;t++) cstack[0][t]=~0ULL;
            if (nR&63) cstack[0][W-1] = (1ULL<<(nR&63))-1;
            rec(cstack[0],0);
            for (int d=0;d<=K;d++) free(cstack[d]);
            free(adj);
        }
        free(Rl);
        tothits+=hits_seed;
        printf("seed %3d: |R-|=%5d  completions=%7ld  classes so far=%d  t=%.1fs\n", si, nR, hits_seed, found.n, now()-t0); fflush(stdout);
    }
    fprintf(outf,"SUMMARY a=%d part=%d/%d seeds=%d sumR=%ld maxR=%d completions=%ld classes=%d\n", a, part, nparts, nseeds, totR, maxR, tothits, found.n);
    for (int j=0;j<found.n;j++) fprintf(outf,"CLASSHITS a=%d class=%d hits=%ld\n", a, j, found_hits[j]);
    fclose(outf);
    printf("SUMMARY a=%d part=%d/%d seeds=%d sumR=%ld maxR=%d completions=%ld classes=%d time=%.1fs\n", a, part, nparts, nseeds, totR, maxR, tothits, found.n, now()-t0);
    return 0;
}

/* ------------------------------------------------------------ compare */
static int read_mats(const char *file, code_t **out){
    FILE *f=fopen(file,"r"); if(!f){perror(file);exit(1);}
    char line[512]; int n=0, cap=0, row=0; code_t C; *out=NULL; memset(&C,0,sizeof C);
    while (fgets(line,sizeof line,f)){
        vec v;
        if (strlen(line)>=N && parse_row(line,&v)){
            C.r[row++]=v;
            if (row==MAXR){ if(n==cap){cap=cap?2*cap:64; *out=realloc(*out,sizeof(code_t)*cap);} (*out)[n++]=C; row=0; }
        } else row=0;
    }
    fclose(f); return n;
}
static int canon_cmp(const canon_t *a, const canon_t *b){ return memcmp(a->w,b->w,sizeof a->w); }
static int do_compare(int argc, char **argv){
    code_t *B; int nb = read_mats(argv[2],&B);
    printf("bundle file %s: %d matrices\n", argv[2], nb);
    canon_t *bc = malloc(sizeof(canon_t)*nb), *bn = malloc(sizeof(canon_t)*nb);
    for (int i=0;i<nb;i++){
        int ok=1; char gt[128];
        if (B[i].r[0].m1||B[i].r[0].m2) ok=0;
        for (int r=0;r<MAXR;r++){ int s=0; for(int c=0;c<N;c++) s+=val(B[i].r[r],c); if (s%3) ok=0; }
        for (int r=0;r<MAXR;r++) for (int q=r+1;q<MAXR;q++) if (!plus10(B[i].r[r],B[i].r[q]) && !minus5(B[i].r[r],B[i].r[q])) ok=0;
        /* column pairs: composition of differences must be a permutation of (13,3,3) or (8,8,3) */
        int colok=1;
        for (int c=0;c<N;c++) for (int d=c+1;d<N;d++){
            int cnt[3]={0,0,0}; for (int r=0;r<MAXR;r++) cnt[(val(B[i].r[r],d)-val(B[i].r[r],c)+3)%3]++;
            int s[3]={cnt[0],cnt[1],cnt[2]}; for(int x=0;x<3;x++)for(int y=x+1;y<3;y++)if(s[y]>s[x]){int t=s[x];s[x]=s[y];s[y]=t;}
            if (!((s[0]==13&&s[1]==3&&s[2]==3)||(s[0]==8&&s[1]==8&&s[2]==3))) colok=0;
        }
        gram_type(B[i].r,MAXR,gt);
        canon_rows(B[i].r,MAXR,0,&bc[i]); canon_rows(B[i].r,MAXR,1,&bn[i]);
        printf("  bundle matrix %d: rows valid=%d  gram type=%s  column pairs ok=%d  self-conjugate=%d\n", i+1, ok, gt, colok, canon_eq(&bc[i],&bn[i]));
    }
    for (int i=0;i<nb;i++) for (int j=i+1;j<nb;j++)
        if (canon_eq(&bc[i],&bc[j])||canon_eq(&bc[i],&bn[j])) printf("  bundle matrices %d and %d are EQUIVALENT\n", i+1, j+1);
    cset mine; memset(&mine,0,sizeof mine); int *minetag=NULL; int tot=0;
    for (int a=3;a<argc;a++){
        code_t *M; int nm = read_mats(argv[a],&M); tot+=nm;
        for (int i=0;i<nm;i++){ canon_t cf; canon_rows(M[i].r,MAXR,0,&cf); if (cset_find(&mine,&cf)<0) cset_add(&mine,&cf); }
        free(M);
    }
    printf("my completion files: %d matrices read, %d distinct classes without negation\n", tot, mine.n);
    /* classes with negation: orbit count */
    int self=0, missing=0; (void)minetag;
    printf("  (negation check uses the bundle matrices; see below)\n");
    int *hit = calloc(mine.n,sizeof(int));
    for (int i=0;i<nb;i++){
        int j1=cset_find(&mine,&bc[i]), j2=cset_find(&mine,&bn[i]);
        printf("  bundle matrix %d: my class index %d ; its negative: my class index %d\n", i+1, j1, j2);
        if (j1<0||j2<0) missing++; if (j1>=0) hit[j1]=1; if (j2>=0) hit[j2]=1; if (j1==j2) self++;
    }
    int uncovered=0; for (int j=0;j<mine.n;j++) if(!hit[j]) uncovered++;
    printf("classes of mine not equivalent (up to negation) to a bundle matrix: %d\n", uncovered);
    printf("bundle matrices (or negatives) missing from my classification: %d\n", missing);
    return 0;
}

int main(int argc, char **argv){
    if (argc>=3 && !strcmp(argv[1],"levels")) return do_levels(argv[2]);
    if (argc>=7 && !strcmp(argv[1],"complete")) return do_complete(atoi(argv[2]),argv[3],argv[4],atoi(argv[5]),atoi(argv[6]));
    if (argc>=3 && !strcmp(argv[1],"compare")) return do_compare(argc,argv);
    fprintf(stderr,"usage: see source\n"); return 2;
}
