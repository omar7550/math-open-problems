import itertools


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def make_adj(n, edges):
    adj = [0] * n
    for u, v in edges:
        require(0 <= u < n and 0 <= v < n and u != v, "invalid edge")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def is_connected(n, adj):
    if n <= 1:
        return True
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        nbrs = adj[u] & (~seen)
        while nbrs:
            lsb = nbrs & (-nbrs)
            v = lsb.bit_length() - 1
            seen |= lsb
            stack.append(v)
            nbrs ^= lsb
    return seen == (1 << n) - 1


def connected_components_mask(adj, allowed_mask):
    comps = []
    rem = allowed_mask
    while rem:
        lsb = rem & (-rem)
        start = lsb.bit_length() - 1
        comp = lsb
        stack = [start]
        rem ^= lsb
        while stack:
            u = stack.pop()
            nbrs = adj[u] & rem
            while nbrs:
                b = nbrs & (-nbrs)
                v = b.bit_length() - 1
                comp |= b
                rem ^= b
                stack.append(v)
                nbrs ^= b
        comps.append(comp)
    return comps


def mask_to_list(mask):
    out = []
    while mask:
        lsb = mask & (-mask)
        out.append(lsb.bit_length() - 1)
        mask ^= lsb
    return out


def induced_subgraph(adj, verts):
    m = len(verts)
    sub = [0] * m
    for i in range(m):
        vi = verts[i]
        for j in range(i + 1, m):
            if (adj[vi] >> verts[j]) & 1:
                sub[i] |= 1 << j
                sub[j] |= 1 << i
    return sub


def is_complete(n, adj):
    full = (1 << n) - 1
    for u in range(n):
        if adj[u] != (full ^ (1 << u)):
            return False
    return True


def is_chordal(n, adj):
    rem = (1 << n) - 1
    while rem:
        found = -1
        cur = rem
        while cur:
            lsb = cur & (-cur)
            u = lsb.bit_length() - 1
            cur ^= lsb
            nbrs = adj[u] & rem
            ok = True
            t = nbrs
            while t:
                b = t & (-t)
                w = b.bit_length() - 1
                t ^= b
                if (adj[w] & nbrs) != (nbrs ^ b):
                    ok = False
                    break
            if ok:
                found = u
                break
        if found == -1:
            return False
        rem ^= 1 << found
    return True


def has_induced_claw(n, adj):
    for u in range(n):
        nbrs = mask_to_list(adj[u])
        d = len(nbrs)
        if d < 3:
            continue
        for i in range(d):
            a = nbrs[i]
            aa = adj[a]
            for j in range(i + 1, d):
                b = nbrs[j]
                if (aa >> b) & 1:
                    continue
                ab = adj[b]
                for k in range(j + 1, d):
                    c = nbrs[k]
                    if not (((aa >> c) & 1) or ((ab >> c) & 1)):
                        return True
    return False


def has_induced_tent(n, adj):
    if n < 6:
        return False
    for a1 in range(n):
        m1 = adj[a1]
        for a2 in range(a1 + 1, n):
            if not ((m1 >> a2) & 1):
                continue
            m2 = adj[a2]
            common12 = m1 & m2
            c_list = mask_to_list(common12)
            for a3 in c_list:
                if a3 <= a2:
                    continue
                m3 = adj[a3]
                tri = (1 << a1) | (1 << a2) | (1 << a3)
                cand1 = (m2 & m3) & (~m1) & (~tri)
                if not cand1:
                    continue
                cand2 = (m1 & m3) & (~m2) & (~tri)
                if not cand2:
                    continue
                cand3 = (m1 & m2) & (~m3) & (~tri)
                if not cand3:
                    continue
                for b1 in mask_to_list(cand1):
                    mb1 = adj[b1]
                    for b2 in mask_to_list(cand2 & (~mb1)):
                        mb2 = adj[b2]
                        if cand3 & (~mb1) & (~mb2):
                            return True
    return False


def has_induced_net(n, adj):
    if n < 6:
        return False
    for a1 in range(n):
        m1 = adj[a1]
        for a2 in range(a1 + 1, n):
            if not ((m1 >> a2) & 1):
                continue
            m2 = adj[a2]
            common12 = m1 & m2
            for a3 in mask_to_list(common12):
                if a3 <= a2:
                    continue
                m3 = adj[a3]
                tri = (1 << a1) | (1 << a2) | (1 << a3)
                cand1 = m1 & (~m2) & (~m3) & (~tri)
                if not cand1:
                    continue
                cand2 = m2 & (~m1) & (~m3) & (~tri)
                if not cand2:
                    continue
                cand3 = m3 & (~m1) & (~m2) & (~tri)
                if not cand3:
                    continue
                for b1 in mask_to_list(cand1):
                    mb1 = adj[b1]
                    for b2 in mask_to_list(cand2 & (~mb1)):
                        mb2 = adj[b2]
                        if cand3 & (~mb1) & (~mb2):
                            return True
    return False


def is_strongly_chordal_general(n, adj):
    # Farber characterization: every induced subgraph has a simple vertex.
    rem = (1 << n) - 1
    while rem:
        found = -1
        cur = rem
        while cur:
            lsb = cur & (-cur)
            u = lsb.bit_length() - 1
            cur ^= lsb
            closed_u = (adj[u] & rem) | lsb
            nb_sets = []
            t = closed_u
            while t:
                b = t & (-t)
                w = b.bit_length() - 1
                t ^= b
                nb_sets.append((adj[w] & rem) | b)
            # Check total order by inclusion
            ok = True
            k = len(nb_sets)
            for i in range(k):
                si = nb_sets[i]
                for j in range(i + 1, k):
                    sj = nb_sets[j]
                    if (si & sj) != si and (si & sj) != sj:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found = u
                break
        if found == -1:
            return False
        rem ^= 1 << found
    return True


def maximal_cliques_masks(n, adj):
    cliques = []

    def bk(r_mask, p_mask, x_mask):
        if p_mask == 0 and x_mask == 0:
            cliques.append(r_mask)
            return
        ux = p_mask | x_mask
        pivot = (ux & (-ux)).bit_length() - 1
        cand = p_mask & (~adj[pivot])
        while cand:
            lsb = cand & (-cand)
            v = lsb.bit_length() - 1
            cand ^= lsb
            bk(r_mask | lsb, p_mask & adj[v], x_mask & adj[v])
            p_mask ^= lsb
            x_mask |= lsb

    bk(0, (1 << n) - 1, 0)
    cliques.sort()
    return cliques


def clique_number(n, adj):
    if n == 0:
        return 0
    cliques = maximal_cliques_masks(n, adj)
    return max(c.bit_count() for c in cliques)


def is_closed_order(n, adj, order):
    for i in range(n):
        vi = order[i]
        for k in range(i + 2, n):
            vk = order[k]
            if (adj[vi] >> vk) & 1:
                for j in range(i + 1, k):
                    vj = order[j]
                    if not (((adj[vi] >> vj) & 1) and ((adj[vj] >> vk) & 1)):
                        return False
    return True


def find_closed_labeling(n, adj):
    # Constructive closed (proper interval) recognition via clique path.
    if not (is_chordal(n, adj) and (not has_induced_claw(n, adj)) and (not has_induced_tent(n, adj)) and (not has_induced_net(n, adj))):
        return None
    full_mask = (1 << n) - 1
    comps = connected_components_mask(adj, full_mask)
    full_order = []
    for cm in comps:
        verts = mask_to_list(cm)
        m = len(verts)
        if m == 1:
            full_order.append(verts[0])
            continue
        sub = induced_subgraph(adj, verts)
        cliques = maximal_cliques_masks(m, sub)
        k = len(cliques)
        if k == 1:
            full_order.extend(verts)
            continue
        # Find clique path: unique clique tree must be a path.
        tree_adj = find_any_clique_tree(m, sub, cliques)
        require(tree_adj is not None, "chordal component must have clique tree")
        degs = [len(tree_adj[i]) for i in range(k)]
        require(max(degs) <= 2, "closed component clique tree must be a path")
        leaves = [i for i in range(k) if degs[i] == 1]
        require(len(leaves) == 2, "path must have 2 leaves")
        path = []
        prev = -1
        cur = leaves[0]
        while True:
            path.append(cur)
            nxts = [w for w in tree_adj[cur] if w != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
        left = [k] * m
        right = [-1] * m
        for idx, ci in enumerate(path):
            cmask = cliques[ci]
            for v in mask_to_list(cmask):
                if idx < left[v]:
                    left[v] = idx
                if idx > right[v]:
                    right[v] = idx
        local_order = sorted(range(m), key=lambda v: (left[v], right[v], v))
        require(is_closed_order(m, sub, local_order), "constructed labeling must be closed")
        for v in local_order:
            full_order.append(verts[v])
    require(is_closed_order(n, adj, full_order), "combined labeling must be closed")
    return full_order


def is_closed_graph(n, adj):
    return find_closed_labeling(n, adj) is not None


def is_clique_tree(n, cliques, edges):
    k = len(cliques)
    if len(edges) != k - 1:
        return False
    tadj = [[] for _ in range(k)]
    for a, b in edges:
        tadj[a].append(b)
        tadj[b].append(a)
    # Check tree connected
    seen = [False] * k
    seen[0] = True
    stack = [0]
    cnt = 1
    while stack:
        u = stack.pop()
        for w in tadj[u]:
            if not seen[w]:
                seen[w] = True
                cnt += 1
                stack.append(w)
    if cnt != k:
        return False
    # Check each vertex induces a connected subtree
    for v in range(n):
        bit = 1 << v
        nodes = [i for i in range(k) if cliques[i] & bit]
        if len(nodes) <= 1:
            continue
        node_set = set(nodes)
        vis = {nodes[0]}
        st = [nodes[0]]
        while st:
            u = st.pop()
            for w in tadj[u]:
                if w in node_set and w not in vis:
                    vis.add(w)
                    st.append(w)
        if len(vis) != len(node_set):
            return False
    return True


def find_any_clique_tree(n, adj, cliques):
    # Prim's maximum-weight spanning tree on clique intersection graph.
    k = len(cliques)
    if k == 0:
        return []
    if k == 1:
        return [[]]
    in_tree = [False] * k
    in_tree[0] = True
    best_w = [-1] * k
    best_p = [-1] * k
    for j in range(1, k):
        best_w[j] = (cliques[0] & cliques[j]).bit_count()
        best_p[j] = 0
    edges = []
    for _ in range(k - 1):
        u = -1
        bw = -1
        for j in range(k):
            if not in_tree[j] and best_w[j] > bw:
                bw = best_w[j]
                u = j
        in_tree[u] = True
        edges.append((best_p[u], u))
        for j in range(k):
            if not in_tree[j]:
                w = (cliques[u] & cliques[j]).bit_count()
                if w > best_w[j]:
                    best_w[j] = w
                    best_p[j] = u
    if not is_clique_tree(n, cliques, edges):
        return None
    tadj = [[] for _ in range(k)]
    for a, b in edges:
        tadj[a].append(b)
        tadj[b].append(a)
    return tadj


def all_clique_trees(n, cliques):
    # Exact enumeration of all clique trees via Prufer / spanning tree enumeration
    # restricted to pairs of cliques with non-empty intersection (for connected chordal graphs).
    k = len(cliques)
    if k <= 1:
        return [[]]
    cand_edges = []
    for i in range(k):
        for j in range(i + 1, k):
            if cliques[i] & cliques[j]:
                cand_edges.append((i, j))
    # Target total intersection weight for any clique tree:
    target_w = 0
    for v in range(n):
        bit = 1 << v
        c = sum(1 for cl in cliques if cl & bit)
        if c > 0:
            target_w += c - 1
    trees = []
    m = len(cand_edges)
    weights = [(cliques[a] & cliques[b]).bit_count() for a, b in cand_edges]
    parent = list(range(k))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    chosen = []

    def dfs(idx, needed, cur_w):
        if needed == 0:
            if cur_w == target_w:
                trees.append(list(chosen))
            return
        if m - idx < needed:
            return
        a, b = cand_edges[idx]
        ra = find(a)
        rb = find(b)
        if ra != rb:
            old_p = parent[rb]
            parent[rb] = ra
            chosen.append((a, b))
            dfs(idx + 1, needed - 1, cur_w + weights[idx])
            chosen.pop()
            parent[rb] = old_p
        dfs(idx + 1, needed, cur_w)

    dfs(0, k - 1, 0)
    for ed in trees:
        require(is_clique_tree(n, cliques, ed), "max-weight spanning tree must be clique tree")
    return trees


def check_theorem1_conditions_for_tree(n, adj, cliques, edges):
    k = len(cliques)
    if k <= 1:
        return True
    tadj = [[] for _ in range(k)]
    for a, b in edges:
        tadj[a].append(b)
        tadj[b].append(a)
    # Condition (i): at every branching clique (deg >= 3), incident separators are pairwise disjoint.
    for c in range(k):
        if len(tadj[c]) >= 3:
            used = 0
            for nb in tadj[c]:
                sep = cliques[c] & cliques[nb]
                if used & sep:
                    return False
                used |= sep
    # Condition (ii): every maximal branch-free path P induces a closed subgraph G[P].
    # Maximal branch-free paths partition E(T): start from every non-deg-2 vertex along each incident edge.
    visited_edges = set()
    for start in range(k):
        if len(tadj[start]) == 2:
            continue
        for nxt in tadj[start]:
            e = (start, nxt) if start < nxt else (nxt, start)
            if e in visited_edges:
                continue
            path = [start]
            prev = start
            cur = nxt
            visited_edges.add(e)
            while True:
                path.append(cur)
                if len(tadj[cur]) != 2:
                    break
                n2 = tadj[cur][0] if tadj[cur][1] == prev else tadj[cur][1]
                e2 = (cur, n2) if cur < n2 else (n2, cur)
                visited_edges.add(e2)
                prev, cur = cur, n2
            vmask = 0
            for ci in path:
                vmask |= cliques[ci]
            verts = mask_to_list(vmask)
            sub = induced_subgraph(adj, verts)
            if not is_closed_graph(len(verts), sub):
                return False
    require(len(visited_edges) == k - 1, "maximal branch-free paths must partition tree edges")
    return True


def has_incomparable_adjacent_separators(cliques, edges):
    k = len(cliques)
    tadj = [[] for _ in range(k)]
    for a, b in edges:
        tadj[a].append(b)
        tadj[b].append(a)
    for c in range(k):
        nbs = tadj[c]
        for i in range(len(nbs)):
            s1 = cliques[c] & cliques[nbs[i]]
            for j in range(i + 1, len(nbs)):
                s2 = cliques[c] & cliques[nbs[j]]
                if (s1 & s2) == s1 or (s1 & s2) == s2:
                    return False
    return True


def min_st_vertex_cut(n, adj, s, t):
    # Exact integer max-flow on vertex-splitting network for non-adjacent s, t.
    # Node u_in = 2*u, u_out = 2*u + 1.
    N = 2 * n
    cap = [dict() for _ in range(N)]

    def add_edge(u, v, c):
        cap[u][v] = cap[u].get(v, 0) + c
        if u not in cap[v]:
            cap[v][u] = 0

    inf = n + 5
    for u in range(n):
        c = inf if (u == s or u == t) else 1
        add_edge(2 * u, 2 * u + 1, c)
    for u in range(n):
        for v in mask_to_list(adj[u]):
            add_edge(2 * u + 1, 2 * v, inf)

    src = 2 * s + 1
    snk = 2 * t
    flow = 0
    while True:
        parent = [-1] * N
        parent[src] = src
        queue = [src]
        head = 0
        while head < len(queue) and parent[snk] == -1:
            u = queue[head]
            head += 1
            for v, c in cap[u].items():
                if c > 0 and parent[v] == -1:
                    parent[v] = u
                    queue.append(v)
        if parent[snk] == -1:
            break
        cur = snk
        while cur != src:
            p = parent[cur]
            cap[p][cur] -= 1
            cap[cur][p] += 1
            cur = p
        flow += 1

    # Reachable from src in residual graph gives min vertex cut: u_in reachable, u_out not reachable.
    reach = [False] * N
    reach[src] = True
    st = [src]
    while st:
        u = st.pop()
        for v, c in cap[u].items():
            if c > 0 and not reach[v]:
                reach[v] = True
                st.append(v)
    cut_mask = 0
    for u in range(n):
        if u != s and u != t and reach[2 * u] and not reach[2 * u + 1]:
            cut_mask |= 1 << u
    require(cut_mask.bit_count() == flow, "min cut size must equal max flow")
    return flow, cut_mask


def vertex_connectivity_and_cut(n, adj):
    if n <= 1:
        return 0, 0
    if not is_connected(n, adj):
        return 0, 0
    if is_complete(n, adj):
        return n - 1, None
    best_k = n
    best_cut = 0
    for s in range(n):
        for t in range(s + 1, n):
            if (adj[s] >> t) & 1:
                continue
            k, cmask = min_st_vertex_cut(n, adj, s, t)
            if k < best_k:
                best_k = k
                best_cut = cmask
    # Verify cut actually disconnects G
    comps = connected_components_mask(adj, ((1 << n) - 1) ^ best_cut)
    require(len(comps) >= 2, "returned cut must disconnect graph")
    return best_k, best_cut


def vertex_connectivity_bruteforce(n, adj):
    if n <= 1 or not is_connected(n, adj):
        return 0
    if is_complete(n, adj):
        return n - 1
    full = (1 << n) - 1
    for k in range(1, n):
        for comb in itertools.combinations(range(n), k):
            cm = 0
            for v in comb:
                cm |= 1 << v
            if len(connected_components_mask(adj, full ^ cm)) >= 2:
                return k
    return n - 1


def maximal_r_connected_subgraphs(n, adj, r, include_small_cliques=False):
    # Exact recursive min-cut decomposition returning inclusion-maximal vertex masks.
    found = set()

    def recurse(vmask):
        verts = mask_to_list(vmask)
        m = len(verts)
        if m == 0:
            return
        sub = induced_subgraph(adj, verts)
        if is_complete(m, sub):
            if include_small_cliques or m > r:
                found.add(vmask)
            return
        k, cut_local = vertex_connectivity_and_cut(m, sub)
        if k >= r and m > r:
            found.add(vmask)
            return
        cut_global = 0
        for u in mask_to_list(cut_local):
            cut_global |= 1 << verts[u]
        rem_mask = vmask ^ cut_global
        comps = connected_components_mask(adj, rem_mask)
        for comp in comps:
            recurse(comp | cut_global)

    recurse((1 << n) - 1)
    cand = sorted(found, key=lambda x: (-x.bit_count(), x))
    maximal = []
    for cm in cand:
        if any((cm & other) == cm for other in maximal):
            continue
        maximal.append(cm)
    maximal.sort()
    return maximal


def are_isomorphic(n1, adj1, n2, adj2):
    if n1 != n2:
        return False
    d1 = [adj1[u].bit_count() for u in range(n1)]
    d2 = [adj2[u].bit_count() for u in range(n2)]
    if sorted(d1) != sorted(d2):
        return False
    # Bucket vertices by (degree, sorted neighbor degrees)
    sig1 = [(d1[u], tuple(sorted(d1[w] for w in mask_to_list(adj1[u])))) for u in range(n1)]
    sig2 = [(d2[u], tuple(sorted(d2[w] for w in mask_to_list(adj2[u])))) for u in range(n2)]
    if sorted(sig1) != sorted(sig2):
        return False
    buckets2 = {}
    for v in range(n2):
        buckets2.setdefault(sig2[v], []).append(v)
    order1 = sorted(range(n1), key=lambda u: (len(buckets2[sig1[u]]), -d1[u], u))
    mapping = [-1] * n1
    used = [False] * n2

    def bt(pos):
        if pos == n1:
            return True
        u = order1[pos]
        for v in buckets2[sig1[u]]:
            if used[v]:
                continue
            ok = True
            for prev_pos in range(pos):
                pu = order1[prev_pos]
                pv = mapping[pu]
                if ((adj1[u] >> pu) & 1) != ((adj2[v] >> pv) & 1):
                    ok = False
                    break
            if ok:
                mapping[u] = v
                used[v] = True
                if bt(pos + 1):
                    return True
                used[v] = False
                mapping[u] = -1
        return False

    return bt(0)


def build_path_power(n, d):
    edges = []
    for i in range(n):
        for j in range(i + 1, min(n, i + d + 1)):
            edges.append((i, j))
    return n, make_adj(n, edges)


def build_tn(r, k):
    # Padded generalized thick net TN_{r, k} with 3*r <= k, r >= 1.
    # Central K_k on {0, ..., k-1}, disjoint r-cliques A1=[0..r-1], A2=[r..2r-1], A3=[2r..3r-1],
    # plus 3 pendant vertices k, k+1, k+2 attached to A1, A2, A3 respectively.
    require(r >= 1 and 3 * r <= k, "invalid TN_{r,k} parameters")
    n = k + 3
    edges = []
    for i in range(k):
        for j in range(i + 1, k):
            edges.append((i, j))
    for i in range(r):
        edges.append((k, i))
        edges.append((k + 1, r + i))
        edges.append((k + 2, 2 * r + i))
    return n, make_adj(n, edges)


def build_s3_blowup(t1, t2, t3):
    # Blow-up S_3(t1, t2, t3) of the 3-sun (tent):
    # Core clique C0 = A1 U A2 U A3 (sizes t1, t2, t3; total k = t1+t2+t3),
    # Outer cliques B1, B2, B3 (sizes t1, t2, t3; total 2k vertices),
    # where B_i is complete to C0 \ A_i and non-adjacent to A_i and B_j (j != i).
    require(t1 >= 1 and t2 >= 1 and t3 >= 1, "blow-up weights must be >= 1")
    k = t1 + t2 + t3
    n = 2 * k
    a1 = list(range(0, t1))
    a2 = list(range(t1, t1 + t2))
    a3 = list(range(t1 + t2, k))
    b1 = list(range(k, k + t1))
    b2 = list(range(k + t1, k + t1 + t2))
    b3 = list(range(k + t1 + t2, 2 * k))
    cliques = [
        a1 + a2 + a3,
        b1 + a2 + a3,
        b2 + a1 + a3,
        b3 + a1 + a2,
    ]
    edge_set = set()
    for cl in cliques:
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                u, v = cl[i], cl[j]
                edge_set.add((u, v) if u < v else (v, u))
    return n, make_adj(n, sorted(edge_set))


def check_1_exhaustive_n_le_6():
    total_conn = 0
    total_conn_chordal = 0
    total_cf_chordal = 0
    total_cf_sc = 0
    total_cf_w_le_5 = 0
    total_cf_sc_w_le_5 = 0
    by_n = []

    for n in range(1, 7):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(pairs)
        n_cc = 0
        n_cfc = 0
        n_cfsc = 0
        for bits in range(1 << m):
            adj = [0] * n
            for idx in range(m):
                if (bits >> idx) & 1:
                    u, v = pairs[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if not is_connected(n, adj):
                continue
            total_conn += 1
            cf = not has_induced_claw(n, adj)
            chordal = is_chordal(n, adj)
            if not chordal:
                # Theorem 3(1) without pre-assuming chordality: a non-chordal claw-free graph with w<=5
                # must have at least one non-closed block.
                if cf:
                    w = clique_number(n, adj)
                    if w <= 5:
                        total_cf_w_le_5 += 1
                        blocks = maximal_r_connected_subgraphs(n, adj, 2, include_small_cliques=True)
                        all_blocks_closed = True
                        for bm in blocks:
                            bverts = mask_to_list(bm)
                            if not is_closed_graph(len(bverts), induced_subgraph(adj, bverts)):
                                all_blocks_closed = False
                                break
                        require(not all_blocks_closed, f"non-chordal graph cannot have all blocks closed (n={n}, bits={bits})")
                continue

            n_cc += 1
            sc = is_strongly_chordal_general(n, adj)
            cliques = maximal_cliques_masks(n, adj)
            w = max(c.bit_count() for c in cliques)
            trees = all_clique_trees(n, cliques)
            require(len(trees) >= 1, "connected chordal graph must have a clique tree")

            if cf:
                n_cfc += 1
                # Lemma 1 & Lemma 2: unique clique tree and incomparable adjacent separators
                require(len(trees) == 1, f"claw-free chordal graph on n={n} must have unique clique tree")
                require(has_incomparable_adjacent_separators(cliques, trees[0]), "adjacent separators must be incomparable")
                # Corollary 2.4 of LMMP26: strongly chordal iff tent-free on claw-free chordal
                require(sc == (not has_induced_tent(n, adj)), "strongly chordal iff tent-free on claw-free chordal")
                if sc:
                    n_cfsc += 1
                if w <= 5:
                    total_cf_w_le_5 += 1
                    if sc:
                        total_cf_sc_w_le_5 += 1
                    blocks = maximal_r_connected_subgraphs(n, adj, 2, include_small_cliques=True)
                    all_blocks_closed = True
                    for bm in blocks:
                        bverts = mask_to_list(bm)
                        bsub = induced_subgraph(adj, bverts)
                        if not is_closed_graph(len(bverts), bsub):
                            all_blocks_closed = False
                            break
                    require(sc == all_blocks_closed, f"Theorem 3(1) block iff failed at n={n}, w={w}")

            # Theorem 1 iff on ALL connected chordal graphs (WITHOUT assuming uniqueness of T)
            lhs = cf and sc
            rhs = any(check_theorem1_conditions_for_tree(n, adj, cliques, t) for t in trees)
            require(lhs == rhs, f"Theorem 1 iff failed at n={n}, bits={bits}")

        total_conn_chordal += n_cc
        total_cf_chordal += n_cfc
        total_cf_sc += n_cfsc
        by_n.append((n, n_cc, n_cfc, n_cfsc))

    print(
        f"CHECK 1 (Exhaustive n<=6: Lemmas 1-2, Theorem 1 iff, Theorem 3(1) w<=5): PASS "
        f"[conn_all={total_conn}, conn_chordal={total_conn_chordal}, claw_free_chordal={total_cf_chordal}, "
        f"claw_free_strongly_chordal={total_cf_sc}, cf_all_w<=5={total_cf_w_le_5}, "
        f"cfsc_w<=5={total_cf_sc_w_le_5}, by_n={by_n}]"
    )


def is_claw_avoiding_simplicial_edge(n, adj, u, v):
    # LMMP26 Definition 2.5: e = {u, v} is contained in exactly one maximal clique of G,
    # G \ e is chordal, and e does not belong to any induced claw of G.
    if not ((adj[u] >> v) & 1):
        return False
    cliques = maximal_cliques_masks(n, adj)
    ebit = (1 << u) | (1 << v)
    containing = [c for c in cliques if (c & ebit) == ebit]
    if len(containing) != 1:
        return False
    adj_del = list(adj)
    adj_del[u] ^= 1 << v
    adj_del[v] ^= 1 << u
    if not is_chordal(n, adj_del):
        return False
    # Check directly that no induced claw in G contains the edge {u, v}
    # (either centered at u with leaf v, or centered at v with leaf u).
    for center, leaf in ((u, v), (v, u)):
        other_nbrs = mask_to_list(adj[center] & (~(1 << leaf)) & (~adj[leaf]))
        for i in range(len(other_nbrs)):
            a = other_nbrs[i]
            for j in range(i + 1, len(other_nbrs)):
                b = other_nbrs[j]
                if not ((adj[a] >> b) & 1):
                    return False
    return True


def check_2_thick_net_and_minimality():
    # Exact 21 edges of the thick net TN in LMMP26 Example 5.2 (vertices 1..9 shifted to 0..8).
    tn_edges_1based = [
        (6, 2), (2, 3), (3, 5), (6, 5), (2, 5), (6, 3),
        (8, 7), (8, 6), (1, 2), (1, 3), (9, 5), (9, 4),
        (7, 6), (2, 7), (3, 7), (4, 7), (6, 4), (2, 4),
        (3, 4), (4, 5), (5, 7),
    ]
    edges = [(u - 1, v - 1) for u, v in tn_edges_1based]
    require(len(edges) == 21 and len(set((min(u, v), max(u, v)) for u, v in edges)) == 21, "TN must have 21 distinct edges")
    n = 9
    adj = make_adj(n, edges)

    require(is_connected(n, adj), "TN connected")
    require(is_chordal(n, adj), "TN chordal")
    require(not has_induced_claw(n, adj), "TN claw-free")
    require(not has_induced_tent(n, adj), "TN tent-free")
    require(is_strongly_chordal_general(n, adj), "TN strongly chordal")
    require(has_induced_net(n, adj), "TN has induced net")
    require(not is_closed_graph(n, adj), "TN not closed")

    # Verify exact induced net {1, 2, 4, 7, 8, 9} (0-based: {0, 1, 3, 6, 7, 8})
    net_verts = [0, 1, 3, 6, 7, 8]
    net_sub = induced_subgraph(adj, net_verts)
    require(has_induced_net(6, net_sub), "TN[{1,2,4,7,8,9}] must be a net")
    net_edge_cnt = sum(x.bit_count() for x in net_sub) // 2
    require(net_edge_cnt == 6, "induced net must have exactly 6 edges")

    # Verify clique number = 6, maximal cliques, unique clique tree, connectivity = 2
    cliques = maximal_cliques_masks(n, adj)
    cliques_1based = sorted(sorted(v + 1 for v in mask_to_list(c)) for c in cliques)
    require(
        cliques_1based == [[1, 2, 3], [2, 3, 4, 5, 6, 7], [4, 5, 9], [6, 7, 8]],
        f"unexpected TN maximal cliques: {cliques_1based}",
    )
    require(clique_number(n, adj) == 6, "omega(TN) must be 6")
    kap_flow, _ = vertex_connectivity_and_cut(n, adj)
    kap_bf = vertex_connectivity_bruteforce(n, adj)
    require(kap_flow == 2 and kap_bf == 2, "kappa(TN) must be 2")

    trees = all_clique_trees(n, cliques)
    require(len(trees) == 1, "TN must have unique clique tree")
    require(check_theorem1_conditions_for_tree(n, adj, cliques, trees[0]), "TN satisfies Theorem 1(b)")

    # Verify TN is isomorphic to TN_{2, 6}
    n26, adj26 = build_tn(2, 6)
    require(are_isomorphic(n, adj, n26, adj26), "TN must be isomorphic to TN_{2,6}")

    # Verify maximal 3-connected subgraphs under both conventions
    m3_std = maximal_r_connected_subgraphs(n, adj, 3, include_small_cliques=False)
    m3_std_1b = sorted(sorted(v + 1 for v in mask_to_list(c)) for c in m3_std)
    require(m3_std_1b == [[2, 3, 4, 5, 6, 7]], f"standard max 3-conn of TN: {m3_std_1b}")

    m3_nsc = maximal_r_connected_subgraphs(n, adj, 3, include_small_cliques=True)
    m3_nsc_1b = sorted(sorted(v + 1 for v in mask_to_list(c)) for c in m3_nsc)
    require(m3_nsc_1b == cliques_1based, f"no-small-cutset max 3-conn of TN: {m3_nsc_1b}")

    # Verify successive claw-avoiding simplicial edge deletions from LMMP26 Example 5.2:
    # e1 = {5,9} (0-based: {4,8}) in TN, then e2 = {4,9} (0-based: {3,8}) in TN \ {e1}.
    require(is_claw_avoiding_simplicial_edge(n, adj, 4, 8), "e1={5,9} must be claw-avoiding simplicial in TN")
    rem_edges_1 = [e for e in edges if set(e) != {4, 8}]
    adj_del_1 = make_adj(n, rem_edges_1)
    require(is_claw_avoiding_simplicial_edge(n, adj_del_1, 3, 8), "e2={4,9} must be claw-avoiding simplicial in TN \\ {e1}")
    rem_edges = [e for e in rem_edges_1 if set(e) != {3, 8}]
    adj_del = make_adj(n, rem_edges)
    require(is_closed_graph(n, adj_del), "TN \\ {{5,9},{4,9}} must be closed")

    # Exhaustive 2^12 = 4096 subgraphs of TN keeping the 3 pendant triangles {1,2,3}, {4,5,9}, {6,7,8}
    base_edges = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 8), (4, 8), (5, 6), (5, 7), (6, 7)]
    cross_edges = [
        (1, 3), (1, 4), (1, 5), (1, 6),
        (2, 3), (2, 4), (2, 5), (2, 6),
        (3, 5), (3, 6), (4, 5), (4, 6),
    ]
    require(len(cross_edges) == 12, "12 cross edges")
    survivors = 0
    for bits in range(1 << 12):
        es = list(base_edges)
        for idx in range(12):
            if (bits >> idx) & 1:
                es.append(cross_edges[idx])
        a = make_adj(n, es)
        if not is_connected(n, a):
            continue
        k_val, _ = vertex_connectivity_and_cut(n, a)
        if k_val < 2:
            continue
        if is_chordal(n, a) and (not has_induced_claw(n, a)) and (not has_induced_tent(n, a)) and (not is_closed_graph(n, a)):
            survivors += 1
            require(bits == (1 << 12) - 1, "only full TN should survive 4096 subgraph test")
    require(survivors == 1, "expected exactly 1 survivor in 4096 sub-TN search")

    # Exhaustive star-clique-tree test for k in {4, 5, 6}, r >= 2 (3 pendant vertices attached to subsets of K_k of size >= 2)
    star_counts = {}
    for k in (4, 5, 6):
        subsets = []
        for sz in range(2, k):
            for comb in itertools.combinations(range(k), sz):
                subsets.append(comb)
        valid = 0
        for s1, s2, s3 in itertools.combinations_with_replacement(subsets, 3):
            es = [(i, j) for i in range(k) for j in range(i + 1, k)]
            for u in s1:
                es.append((k, u))
            for u in s2:
                es.append((k + 1, u))
            for u in s3:
                es.append((k + 2, u))
            a = make_adj(k + 3, es)
            if (not has_induced_claw(k + 3, a)) and (not has_induced_tent(k + 3, a)):
                require(are_isomorphic(k + 3, a, n26, adj26), "every valid k=6 star config must be isomorphic to TN_{2,6}")
                valid += 1
        star_counts[k] = valid
    require(star_counts == {4: 0, 5: 0, 6: 15}, f"unexpected star counts: {star_counts}")

    print(
        f"CHECK 2 (LMMP26 Example 5.2 TN = TN_{{2,6}} & minimality): PASS "
        f"[omega=6, kappa=2, simplicial_deletions=2, sub_TN_4096_survivors={survivors}, "
        f"star_unordered_triple_counts={star_counts}]"
    )


def check_3_theorem2_extremal_families():
    tn_summary = []
    for k in range(3, 11):
        r = k // 3
        n, adj = build_tn(r, k)
        require(n == k + 3, "TN vertex count")
        w = clique_number(n, adj)
        require(w == k, f"omega(TN_{{{r},{k}}}) must be {k}")
        kap, _ = vertex_connectivity_and_cut(n, adj)
        require(kap == r, f"kappa(TN_{{{r},{k}}}) must be {r}")
        if k <= 7:
            require(vertex_connectivity_bruteforce(n, adj) == r, "bruteforce kappa cross-check")
        require(is_chordal(n, adj), "TN_{r,k} chordal")
        require(not has_induced_claw(n, adj), "TN_{r,k} claw-free")
        require(not has_induced_tent(n, adj), "TN_{r,k} tent-free")
        require(is_strongly_chordal_general(n, adj), "TN_{r,k} strongly chordal")
        require(has_induced_net(n, adj), "TN_{r,k} contains induced net")
        require(not is_closed_graph(n, adj), "TN_{r,k} not closed")
        cliques = maximal_cliques_masks(n, adj)
        require(len(cliques) == 4, "TN_{r,k} has 4 maximal cliques")
        trees = all_clique_trees(n, cliques)
        require(len(trees) == 1, "TN_{r,k} unique clique tree")
        require(check_theorem1_conditions_for_tree(n, adj, cliques, trees[0]), "TN_{r,k} satisfies Theorem 1(b)")
        tn_summary.append((k, r, n))

    s3_summary = []
    for k in range(3, 10):
        t1 = k // 3
        t2 = (k + 1) // 3
        t3 = (k + 2) // 3
        require(t1 + t2 + t3 == k, "t1+t2+t3 == k")
        n, adj = build_s3_blowup(t1, t2, t3)
        require(n == 2 * k, "S_3 blowup vertex count")
        w = clique_number(n, adj)
        require(w == k, f"omega(S_3({t1},{t2},{t3})) must be {k}")
        kap, _ = vertex_connectivity_and_cut(n, adj)
        expected_kap = (2 * k) // 3
        require(kap == expected_kap, f"kappa(S_3({t1},{t2},{t3}))={kap} != {expected_kap}")
        if k <= 6:
            require(vertex_connectivity_bruteforce(n, adj) == expected_kap, "bruteforce kappa cross-check")
        require(is_chordal(n, adj), "balanced S_3 blowup chordal")
        require(not has_induced_claw(n, adj), "balanced S_3 blowup claw-free")
        require(has_induced_tent(n, adj), "balanced S_3 blowup has induced tent")
        require(not is_strongly_chordal_general(n, adj), "balanced S_3 blowup not strongly chordal")
        require(not is_closed_graph(n, adj), "balanced S_3 blowup not closed")
        cliques = maximal_cliques_masks(n, adj)
        require(len(cliques) == 4, "balanced S_3 blowup has 4 maximal cliques")
        trees = all_clique_trees(n, cliques)
        require(len(trees) == 1, "balanced S_3 blowup unique clique tree")
        require(not check_theorem1_conditions_for_tree(n, adj, cliques, trees[0]), "balanced S_3 blowup fails Theorem 1(b)")
        s3_summary.append((k, expected_kap, (t1, t2, t3)))

    print(
        f"CHECK 3 (Theorem 2 sharp families TN_{{floor(k/3),k}} & balanced S_3): PASS "
        f"[TN_tested={len(tn_summary)} (k=3..10), S3_tested={len(s3_summary)} (k=3..9)]"
    )


def check_4_theorem3_nogo_and_rkminus1():
    # Verbatim failure without claw-freeness for all r >= 2: K_{1,3}
    n_claw = 4
    adj_claw = make_adj(4, [(0, 1), (0, 2), (0, 3)])
    require(is_chordal(n_claw, adj_claw), "K_{1,3} chordal")
    require(clique_number(n_claw, adj_claw) == 2, "omega(K_{1,3}) == 2")
    require(has_induced_claw(n_claw, adj_claw), "K_{1,3} has claw")
    for r in (2, 3):
        m_std = maximal_r_connected_subgraphs(n_claw, adj_claw, r, include_small_cliques=False)
        require(m_std == [], f"K_{{1,3}} standard max {r}-conn must be empty, got {m_std}")
        m_nsc = maximal_r_connected_subgraphs(n_claw, adj_claw, r, include_small_cliques=True)
        m_nsc_lists = sorted(mask_to_list(vm) for vm in m_nsc)
        require(m_nsc_lists == [[0, 1], [0, 2], [0, 3]], f"K_{{1,3}} no-small-cutset max {r}-conn must be 3 edges")
        for vm in m_nsc:
            verts = mask_to_list(vm)
            require(is_closed_graph(len(verts), induced_subgraph(adj_claw, verts)), "K_{1,3} edge closed")

    # Converse failure at k = 3, r >= 3: tent S_3 = S_3(1, 1, 1)
    n_s3, adj_s3 = build_s3_blowup(1, 1, 1)
    require(clique_number(n_s3, adj_s3) == 3, "omega(S_3) == 3")
    kap_s3, _ = vertex_connectivity_and_cut(n_s3, adj_s3)
    require(kap_s3 == 2 and is_chordal(n_s3, adj_s3) and (not has_induced_claw(n_s3, adj_s3)) and (not is_strongly_chordal_general(n_s3, adj_s3)), "S_3 properties")
    s3_cliques = sorted(maximal_cliques_masks(n_s3, adj_s3))
    require(len(s3_cliques) == 4 and all(c.bit_count() == 3 for c in s3_cliques), "S_3 has four K_3 maximal cliques")
    for r in (3, 4):
        require(maximal_r_connected_subgraphs(n_s3, adj_s3, r, include_small_cliques=False) == [], "S_3 standard max r-conn empty")
        mr_s3_nsc = maximal_r_connected_subgraphs(n_s3, adj_s3, r, include_small_cliques=True)
        require(mr_s3_nsc == s3_cliques, "S_3 no-small-cutset max r-conn must be its 4 K_3 cliques")
        for vm in mr_s3_nsc:
            verts = mask_to_list(vm)
            require(is_closed_graph(len(verts), induced_subgraph(adj_s3, verts)), "S_3 clique closed")

    # Forward failure for k >= 3r: TN_{r, k} witnesses (r=1 for k=3..8, r=2 for k=6..8, r=3 for k=9..10)
    tn_nogo_cases = (
        [(1, k) for k in range(3, 9)]
        + [(2, k) for k in range(6, 9)]
        + [(3, k) for k in range(9, 11)]
    )
    for r, k in tn_nogo_cases:
        n_tn, adj_tn = build_tn(r, k)
        require(clique_number(n_tn, adj_tn) == k, f"omega(TN_{{{r},{k}}}) == {k}")
        require(is_strongly_chordal_general(n_tn, adj_tn) and (not has_induced_claw(n_tn, adj_tn)), "TN_{r,k} CFSC")
        require(not is_closed_graph(n_tn, adj_tn), "TN_{r,k} not closed")
        full_mask = (1 << n_tn) - 1
        for inc in (False, True):
            mr_tn = maximal_r_connected_subgraphs(n_tn, adj_tn, r, include_small_cliques=inc)
            require(mr_tn == [full_mask], f"TN_{{{r},{k}}} must be its own unique maximal {r}-conn subgraph")

    # S_3(1, 1, k-2) for k = 4..8: universal converse-failure witness for all r >= 3
    tested_asym = []
    for k in range(4, 9):
        n, adj = build_s3_blowup(1, 1, k - 2)
        require(n == 2 * k, "asym S_3 vertex count")
        require(clique_number(n, adj) == k, "asym S_3 omega == k")
        kap, _ = vertex_connectivity_and_cut(n, adj)
        require(kap == 2, f"kappa(S_3(1,1,{k-2})) must be 2")
        require(is_chordal(n, adj), "asym S_3 chordal")
        require(not has_induced_claw(n, adj), "asym S_3 claw-free")
        require(has_induced_tent(n, adj), "asym S_3 has tent")
        require(not is_strongly_chordal_general(n, adj), "asym S_3 not strongly chordal")

        n_pk, adj_pk = build_path_power(k + 2, k - 1)
        n_kk, adj_kk = build_path_power(k, k - 1)

        for r in range(3, k):
            for inc in (False, True):
                mr = maximal_r_connected_subgraphs(n, adj, r, include_small_cliques=inc)
                require(len(mr) == 2, f"S_3(1,1,{k-2}) max {r}-conn count must be 2")
                sizes = sorted(vm.bit_count() for vm in mr)
                require(sizes == [k, k + 2], f"S_3(1,1,{k-2}) max {r}-conn sizes must be [{k}, {k+2}]")
                got_kk = False
                got_pk = False
                for vm in mr:
                    verts = mask_to_list(vm)
                    sub = induced_subgraph(adj, verts)
                    require(is_closed_graph(len(verts), sub), "max r-conn subgraph must be closed")
                    if len(verts) == k and are_isomorphic(len(verts), sub, n_kk, adj_kk):
                        got_kk = True
                    elif len(verts) == k + 2 and are_isomorphic(len(verts), sub, n_pk, adj_pk):
                        got_pk = True
                require(got_kk and got_pk, "max r-conn subgraphs must be K_k and P_{k+2}^{k-1}")

        # Also check r = k under both conventions
        mr_std_k = maximal_r_connected_subgraphs(n, adj, k, include_small_cliques=False)
        require(len(mr_std_k) == 0, "no standard k-conn subgraphs when omega=k")
        mr_nsc_k = maximal_r_connected_subgraphs(n, adj, k, include_small_cliques=True)
        require(len(mr_nsc_k) == 4 and all(vm.bit_count() == k for vm in mr_nsc_k), "4 maximal K_k cliques at r=k")
        tested_asym.append(k)

    # Balanced S_3(t1, t2, t3) for k = 4..8 at r = k - 1
    bal_shapes = {}
    for k in range(4, 9):
        t1 = k // 3
        t2 = (k + 1) // 3
        t3 = (k + 2) // 3
        n, adj = build_s3_blowup(t1, t2, t3)
        for inc in (False, True):
            mr = maximal_r_connected_subgraphs(n, adj, k - 1, include_small_cliques=inc)
            for vm in mr:
                verts = mask_to_list(vm)
                sub = induced_subgraph(adj, verts)
                require(is_closed_graph(len(verts), sub), "balanced S_3 max (k-1)-conn must be closed")
            if not inc:
                bal_shapes[k] = sorted(vm.bit_count() for vm in mr)
    require(
        bal_shapes == {4: [4, 6], 5: [5, 5, 6], 6: [6, 6, 6, 6], 7: [7, 7, 7, 7], 8: [8, 8, 8, 8]},
        f"unexpected balanced S_3 max (k-1)-conn shapes: {bal_shapes}",
    )

    print(
        f"CHECK 4 (Theorem 3 complete (k,r) classification & r=k-1 verdict): PASS "
        f"[K13_r23_exact=True, S3_k3_exact=True, TN_nogo_cases={len(tn_nogo_cases)}, "
        f"asym_S3_k={tested_asym}, bal_S3_shapes={bal_shapes}]"
    )


def check_5_block_gluing_w_le_5():
    # Concrete multi-block and sharpness witnesses on n=8, 9, 10 with omega in {4, 5, 6}:
    # Example A: P_5^3 (omega=4) glued to K_4 at a cut vertex (simplicial endpoint 0 of P_5^3) -> claw-free, blocks closed -> SC!
    # Wait: gluing K_4 at vertex 0 of P_5^3: N(0) in P_5^3 is {1,2,3} (a K_3), and in K_4 is {5,6,7} (a K_3),
    # so N(0) is two disjoint cliques -> claw-free!
    edges_a = [(i, j) for i in range(5) for j in range(i + 1, min(5, i + 4))]
    for u, v in itertools.combinations([0, 5, 6, 7], 2):
        edges_a.append((u, v))
    adj_a = make_adj(8, edges_a)
    require(clique_number(8, adj_a) == 4, "Example A omega == 4")
    require(is_chordal(8, adj_a) and (not has_induced_claw(8, adj_a)) and is_strongly_chordal_general(8, adj_a), "Example A is CFSC")
    blocks_a = maximal_r_connected_subgraphs(8, adj_a, 2, include_small_cliques=True)
    require(len(blocks_a) == 2 and all(is_closed_graph(bm.bit_count(), induced_subgraph(adj_a, mask_to_list(bm))) for bm in blocks_a), "Example A blocks closed")

    # Example B: P_6^4 (omega=5) glued to K_4 at simplicial endpoint 0 of P_6^4 -> n=9, omega=5, CFSC, 2 closed blocks!
    edges_b = [(i, j) for i in range(6) for j in range(i + 1, min(6, i + 5))]
    for u, v in itertools.combinations([0, 6, 7, 8], 2):
        edges_b.append((u, v))
    adj_b = make_adj(9, edges_b)
    require(clique_number(9, adj_b) == 5, "Example B omega == 5")
    require(is_chordal(9, adj_b) and (not has_induced_claw(9, adj_b)) and is_strongly_chordal_general(9, adj_b), "Example B is CFSC")
    blocks_b = maximal_r_connected_subgraphs(9, adj_b, 2, include_small_cliques=True)
    require(len(blocks_b) == 2 and all(is_closed_graph(bm.bit_count(), induced_subgraph(adj_b, mask_to_list(bm))) for bm in blocks_b), "Example B blocks closed")

    # Example C: Glue THREE K_4's at a single cut vertex -> blocks are closed, omega=4, chordal, NOT claw-free!
    edges_c = []
    for cl in ([0, 1, 2, 3], [0, 4, 5, 6], [0, 7, 8, 9]):
        for u, v in itertools.combinations(cl, 2):
            edges_c.append((u, v))
    adj_c = make_adj(10, edges_c)
    require(clique_number(10, adj_c) == 4 and is_chordal(10, adj_c) and has_induced_claw(10, adj_c), "Example C has claw at cut vertex")
    blocks_c = maximal_r_connected_subgraphs(10, adj_c, 2, include_small_cliques=True)
    require(len(blocks_c) == 3 and all(is_closed_graph(bm.bit_count(), induced_subgraph(adj_c, mask_to_list(bm))) for bm in blocks_c), "Example C blocks closed")

    # Example D: S_3(1,1,2) (omega=4, n=8, 2-connected) -> claw-free, chordal, single block NOT closed, NOT SC!
    n_d, adj_d = build_s3_blowup(1, 1, 2)
    require(clique_number(n_d, adj_d) == 4 and (not has_induced_claw(n_d, adj_d)) and (not is_strongly_chordal_general(n_d, adj_d)), "Example D non-SC")
    blocks_d = maximal_r_connected_subgraphs(n_d, adj_d, 2, include_small_cliques=True)
    require(len(blocks_d) == 1 and not is_closed_graph(n_d, adj_d), "Example D single non-closed block")

    # Example E: Sharpness at omega=6: TN_{2,6} is 2-connected, CFSC, yet its unique block is NOT closed!
    n_e, adj_e = build_tn(2, 6)
    blocks_e = maximal_r_connected_subgraphs(n_e, adj_e, 2, include_small_cliques=True)
    require(
        clique_number(n_e, adj_e) == 6
        and is_strongly_chordal_general(n_e, adj_e)
        and (not has_induced_claw(n_e, adj_e))
        and len(blocks_e) == 1
        and (not is_closed_graph(n_e, adj_e)),
        "Example E sharpness at omega=6",
    )

    print("CHECK 5 (Theorem 3(1) omega<=5 block gluing & sharpness at omega=6): PASS [5 concrete witnesses verified]")


def check_6_theorem4_path_power_rigidity():
    # Part A: Exhaustive verification over ALL labeled graphs on 2 <= n <= 6 for k in {2, 3, 4, 5}.
    cfsc_hits = {2: 0, 3: 0, 4: 0, 5: 0}
    cfc_hits = {2: 0, 3: 0, 4: 0, 5: 0}
    k3_nonclosed_tents = 0

    path_powers = {}
    for k in (2, 3, 4, 5):
        for n in range(k, 7):
            path_powers[(k, n)] = build_path_power(n, k - 1)

    n_s3, adj_s3 = build_s3_blowup(1, 1, 1)

    for n in range(2, 7):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(pairs)
        for bits in range(1 << m):
            adj = [0] * n
            for idx in range(m):
                if (bits >> idx) & 1:
                    u, v = pairs[idx]
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            if not is_connected(n, adj):
                continue
            if not is_chordal(n, adj):
                continue
            if has_induced_claw(n, adj):
                continue
            w = clique_number(n, adj)
            kap, _ = vertex_connectivity_and_cut(n, adj)
            sc = not has_induced_tent(n, adj)

            for k in (2, 3, 4, 5):
                if n < k or w > k or kap < k - 1:
                    continue
                cfc_hits[k] += 1
                np, ap = path_powers[(k, n)]
                is_pp = are_isomorphic(n, adj, np, ap)
                if sc:
                    cfsc_hits[k] += 1
                    require(is_pp, f"Theorem 4(1) failed at k={k}, n={n}, bits={bits}")
                if k != 3:
                    require(is_pp and sc, f"Theorem 4(2) failed at k={k}, n={n}, bits={bits}")
                else:
                    if not sc:
                        require(n == 6 and are_isomorphic(n, adj, n_s3, adj_s3), "only S_3 fails at k=3, n<=6")
                        k3_nonclosed_tents += 1

    require(k3_nonclosed_tents == 120, f"expected 120 labeled copies of S_3 on 6 vertices, got {k3_nonclosed_tents}")

    # Part B: Direct forward check of P_n^{k-1} for k in 2..6, k <= n <= k+5.
    fwd_checked = 0
    for k in range(2, 7):
        for n in range(k, k + 6):
            _, adj = build_path_power(n, k - 1)
            require(clique_number(n, adj) == k, f"omega(P_{n}^{k-1}) == {k}")
            kap, _ = vertex_connectivity_and_cut(n, adj)
            require(kap == k - 1, f"kappa(P_{n}^{k-1}) == {k-1}")
            require(is_chordal(n, adj), "P_n^{k-1} chordal")
            require(not has_induced_claw(n, adj), "P_n^{k-1} claw-free")
            require(not has_induced_tent(n, adj), "P_n^{k-1} tent-free")
            require(is_strongly_chordal_general(n, adj), "P_n^{k-1} strongly chordal")
            require(is_closed_graph(n, adj), "P_n^{k-1} closed")
            fwd_checked += 1

    print(
        f"CHECK 6 (Theorem 4 rigid P_n^(k-1) classification): PASS "
        f"[n<=6_cfsc_hits={cfsc_hits}, n<=6_cfc_hits={cfc_hits}, "
        f"k3_labeled_S3={k3_nonclosed_tents}, forward_Pn_checked={fwd_checked}]"
    )


def main():
    check_1_exhaustive_n_le_6()
    check_2_thick_net_and_minimality()
    check_3_theorem2_extremal_families()
    check_4_theorem3_nogo_and_rkminus1()
    check_5_block_gluing_w_le_5()
    check_6_theorem4_path_power_rigidity()
    print("ALL 6 VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
