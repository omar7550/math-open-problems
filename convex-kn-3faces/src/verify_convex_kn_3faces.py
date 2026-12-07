"""Exact integer and algebraic-field verification for triangular faces in
convex, generic convex, and regular rectilinear drawings of K_n.

Uses pure Python built-in arbitrary-precision integers with zero imports,
zero floating-point arithmetic, zero true-division (/), zero exponentiation (**),
and zero assert statements. Every check raises RuntimeError on mismatch.
"""


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rat_norm(num, den):
    if den == 0:
        raise RuntimeError("Zero denominator in exact rational")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = gcd_int(num, den)
    return (num // g, den // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    if b[0] == 0:
        raise RuntimeError("Division by zero in exact rational")
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def comb2(n):
    if n < 2:
        return 0
    return (n * (n - 1)) // 2


def comb4(n):
    if n < 4:
        return 0
    return (n * (n - 1) * (n - 2) * (n - 3)) // 24


def seg_inter_rat(p1, p2, p3, p4):
    """Exact intersection of open segments p1-p2 and p3-p4 over Q."""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4
    dx1 = rat_sub(x2, x1)
    dy1 = rat_sub(y2, y1)
    dx2 = rat_sub(x4, x3)
    dy2 = rat_sub(y4, y3)
    den = rat_sub(rat_mul(dx1, dy2), rat_mul(dy1, dx2))
    if den[0] == 0:
        return None
    rx = rat_sub(x3, x1)
    ry = rat_sub(y3, y1)
    t_num = rat_sub(rat_mul(rx, dy2), rat_mul(ry, dx2))
    u_num = rat_sub(rat_mul(rx, dy1), rat_mul(ry, dx1))
    t = rat_div(t_num, den)
    u = rat_div(u_num, den)
    zero = (0, 1)
    one = (1, 1)
    if rat_cmp(zero, t) < 0 and rat_cmp(t, one) < 0 and rat_cmp(zero, u) < 0 and rat_cmp(u, one) < 0:
        px = rat_add(x1, rat_mul(t, dx1))
        py = rat_add(y1, rat_mul(t, dy1))
        return ((px, py), t, u)
    return None


def merge_sort(items, cmp_fn):
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], cmp_fn)
    right = merge_sort(items[mid:], cmp_fn)
    out = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if cmp_fn(left[i], right[j]) <= 0:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def is_strictly_convex_ccw_rat(pts):
    n = len(pts)
    for i in range(n):
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n]
        dx1 = rat_sub(p2[0], p1[0])
        dy1 = rat_sub(p2[1], p1[1])
        dx2 = rat_sub(p3[0], p2[0])
        dy2 = rat_sub(p3[1], p2[1])
        cross = rat_sub(rat_mul(dx1, dy2), rat_mul(dy1, dx2))
        if cross[0] <= 0:
            return False
    return True


def planarize_convex_rat(pts):
    """Exact rational planarization and face extraction for a convex drawing of K_n."""
    n = len(pts)
    require(is_strictly_convex_ccw_rat(pts), "Points are not in strictly convex CCW order")
    vmap = {}
    vlist = []
    for i in range(n):
        vmap[pts[i]] = i
        vlist.append(pts[i])
    edge_pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            edge_pts[(i, j)] = [((0, 1), i), ((1, 1), j)]
    v_chords = {}
    for i in range(n):
        v_chords[i] = set()
    for i in range(n):
        for k in range(i + 1, n):
            for j in range(k + 1, n):
                for l in range(j + 1, n):
                    res = seg_inter_rat(pts[i], pts[j], pts[k], pts[l])
                    require(res is not None, "Expected crossing of alternating chords")
                    p, t, u = res
                    if p not in vmap:
                        vid = len(vlist)
                        vmap[p] = vid
                        vlist.append(p)
                        v_chords[vid] = set()
                    vid = vmap[p]
                    v_chords[vid].add((i, j))
                    v_chords[vid].add((k, l))
                    edge_pts[(i, j)].append((t, vid))
                    edge_pts[(k, l)].append((u, vid))

    adj = [set() for _ in range(len(vlist))]
    def cmp_t(a, b):
        return rat_cmp(a[0], b[0])

    for e in edge_pts:
        sorted_lst = merge_sort(edge_pts[e], cmp_t)
        uniq = []
        for _, vid in sorted_lst:
            if not uniq or uniq[-1] != vid:
                uniq.append(vid)
        for idx in range(len(uniq) - 1):
            a = uniq[idx]
            b = uniq[idx + 1]
            adj[a].add(b)
            adj[b].add(a)

    ordered_adj = []
    for u in range(len(vlist)):
        ux, uy = vlist[u]
        def make_cmp(ux0, uy0):
            def cmp_v(v1, v2):
                dx1 = rat_sub(vlist[v1][0], ux0)
                dy1 = rat_sub(vlist[v1][1], uy0)
                dx2 = rat_sub(vlist[v2][0], ux0)
                dy2 = rat_sub(vlist[v2][1], uy0)
                h1 = 0 if (dy1[0] > 0 or (dy1[0] == 0 and dx1[0] > 0)) else 1
                h2 = 0 if (dy2[0] > 0 or (dy2[0] == 0 and dx2[0] > 0)) else 1
                if h1 != h2:
                    return -1 if h1 < h2 else 1
                c = rat_sub(rat_mul(dx1, dy2), rat_mul(dy1, dx2))
                if c[0] > 0:
                    return -1
                if c[0] < 0:
                    return 1
                return 0
            return cmp_v
        ordered_adj.append(merge_sort(list(adj[u]), make_cmp(ux, uy)))

    pos = []
    for lst in ordered_adj:
        d = {}
        for idx in range(len(lst)):
            d[lst[idx]] = idx
        pos.append(d)

    visited = set()
    faces = []
    for u in range(len(vlist)):
        for v in ordered_adj[u]:
            if (u, v) in visited:
                continue
            face = []
            cu = u
            cv = v
            while (cu, cv) not in visited:
                visited.add((cu, cv))
                face.append(cu)
                lst = ordered_adj[cv]
                nxt = lst[(pos[cv][cu] - 1) % len(lst)]
                cu, cv = cv, nxt
            # Exact signed area test (> 0 for bounded CCW face)
            area2 = (0, 1)
            m = len(face)
            for idx in range(m):
                a = face[idx]
                b = face[(idx + 1) % m]
                term = rat_sub(rat_mul(vlist[a][0], vlist[b][1]), rat_mul(vlist[b][0], vlist[a][1]))
                area2 = rat_add(area2, term)
            if area2[0] > 0:
                faces.append(face)

    mults = []
    for v in range(n, len(vlist)):
        deg = len(ordered_adj[v])
        require(deg % 2 == 0 and deg >= 4, "Invalid interior vertex degree")
        mults.append(deg // 2)

    return {
        "n": n,
        "vlist": vlist,
        "faces": faces,
        "mults": mults,
        "v_chords": v_chords,
        "ordered_adj": ordered_adj,
    }


def face_counts(faces):
    fc = {}
    for f in faces:
        k = len(f)
        fc[k] = fc.get(k, 0) + 1
    return fc


def check_theorem1_on_drawing(info, label):
    n = info["n"]
    faces = info["faces"]
    mults = info["mults"]
    v_chords = info["v_chords"]
    fc = face_counts(faces)

    bnd_faces = []
    int_faces = []
    for f in faces:
        if any(v < n for v in f):
            bnd_faces.append(f)
        else:
            int_faces.append(f)

    if n >= 4:
        require(len(bnd_faces) == n * (n - 3), label + ": boundary-incident face count != n(n-3)")
        outer_edge_tris = 0
        wedge_tris = 0
        for f in bnd_faces:
            require(len(f) == 3, label + ": non-triangular boundary-incident face")
            ov = [v for v in f if v < n]
            if len(ov) == 2:
                outer_edge_tris += 1
            else:
                require(len(ov) == 1, label + ": unexpected outer vertex count in boundary face")
                wedge_tris += 1
                v0 = ov[0]
                iv = [v for v in f if v >= n]
                shared = v_chords[iv[0]] & v_chords[iv[1]]
                ear = ((v0 - 1) % n, (v0 + 1) % n)
                if ear[0] > ear[1]:
                    ear = (ear[1], ear[0])
                require(ear in shared, label + ": wedge opposite side is not ear-diagonal")
        require(outer_edge_tris == n, label + ": outer-edge 3-face count != n")
        require(wedge_tris == n * (n - 4), label + ": vertex-wedge 3-face count != n(n-4)")

    f3 = fc.get(3, 0)
    f3_int = sum(1 for f in int_faces if len(f) == 3)
    excess_ge5 = sum((k - 4) * cnt for k, cnt in fc.items() if k >= 5)
    heavy_sum = sum(m - 2 for m in mults)

    # Equation (1): f3 == (n-2)^2 + 2*heavy_sum + excess_ge5
    require(
        f3 == (n - 2) * (n - 2) + 2 * heavy_sum + excess_ge5,
        label + ": Euler master identity (1) failed",
    )
    if n >= 4:
        # Equation (2): excess_ge5 + 2*heavy_sum == (n-4) + f3_int
        require(
            excess_ge5 + 2 * heavy_sum == (n - 4) + f3_int,
            label + ": Euler interior deficit identity (2) failed",
        )
    return fc, f3_int, heavy_sum


def make_Dn_ts(n):
    ts = [0, 1]
    for _ in range(n - 2):
        prev = ts[-1]
        ts.append(4 * prev * prev)
    return ts


def make_Dn_star_rat_ts(n):
    require(n >= 6, "D_n^* requires n >= 6")
    ts = [(0, 1), (1, 1), (2, 1), (16, 1)]
    for _ in range(n - 6):
        prev = ts[-1][0]
        ts.append((4 * prev * prev, 1))
    # Now ts has indices 0 .. n-3
    ta = ts[n - 3]
    tc = (4 * ta[0] * ta[0], 1)
    # rhs = 1 + 2*(ta - 2) / (tc + 2 - ta)
    num_d = rat_mul((2, 1), rat_sub(ta, (2, 1)))
    den_d = rat_sub(rat_add(tc, (2, 1)), ta)
    rhs = rat_add((1, 1), rat_div(num_d, den_d))
    # t_star = ta - 1 + (ta - 1) / rhs
    ta_m1 = rat_sub(ta, (1, 1))
    t_star = rat_add(ta_m1, rat_div(ta_m1, rhs))
    ts.append(t_star)
    ts.append(tc)
    return ts


def pts_parabola_from_ints(ts):
    return [((t, 1), (t * t, 1)) for t in ts]


def pts_parabola_from_rats(ts):
    return [(t, rat_mul(t, t)) for t in ts]


def suite_1_universal_euler():
    # 1. D_n for n = 4..8
    for n in range(4, 9):
        pts = pts_parabola_from_ints(make_Dn_ts(n))
        info = planarize_convex_rat(pts)
        check_theorem1_on_drawing(info, "D_" + str(n))

    # 2. D_n^* (non-generic, 1 heavy crossing) for n = 6..8
    for n in range(6, 9):
        pts = pts_parabola_from_rats(make_Dn_star_rat_ts(n))
        info = planarize_convex_rat(pts)
        check_theorem1_on_drawing(info, "D_star_" + str(n))

    # 3. Integer parabola (i, i^2) for n = 6..9 (includes heavy crossings at n = 9)
    for n in range(6, 10):
        pts = [((i, 1), (i * i, 1)) for i in range(n)]
        info = planarize_convex_rat(pts)
        check_theorem1_on_drawing(info, "IntParabola_" + str(n))

    # 4. Centrally symmetric stretched 2m-gons on rational unit circle (heavy crossing mult = m)
    for m in (3, 4, 5):
        us = [(1, 10)]
        for _ in range(m - 1):
            us.append((1, us[-1][1] * 10))
        us = list(reversed(us))
        pts_pos = []
        for u in us:
            u2 = rat_mul(u, u)
            x = rat_div(rat_sub((1, 1), u2), rat_add((1, 1), u2))
            y = rat_div(rat_mul((2, 1), u), rat_add((1, 1), u2))
            pts_pos.append((x, y))
        pts_neg = [(rat_sub((0, 1), x), rat_sub((0, 1), y)) for x, y in pts_pos]
        info = planarize_convex_rat(pts_pos + pts_neg)
        _, _, hv = check_theorem1_on_drawing(info, "CentSym_" + str(2 * m))
        require(hv >= m - 2, "Expected central heavy crossing of multiplicity >= m")

    # 5. Non-conic convex polygons (piecewise convex curves, n = 6, 7, 8)
    non_conic_cases = [
        [(0, 0), (3, 1), (7, 4), (10, 10), (11, 25), (12, 80)],
        [(0, 0), (2, 1), (5, 3), (9, 8), (11, 17), (13, 39), (14, 100)],
        [(0, 0), (1, 0), (3, 1), (6, 4), (8, 9), (10, 20), (11, 45), (12, 120)],
    ]
    for idx in range(len(non_conic_cases)):
        pts = [((x, 1), (y, 1)) for x, y in non_conic_cases[idx]]
        info = planarize_convex_rat(pts)
        check_theorem1_on_drawing(info, "NonConic_" + str(idx))
    print("Suite 1 PASS: Universal boundary 3-faces and exact Euler deficit verified across 18 generic and non-generic drawings.")


def suite_2_stretched_Dn():
    for n in range(5, 10):
        ts = make_Dn_ts(n)
        # Verify Lemma 1 exact crossing order and bucket property
        def X_val(a, b, c, d):
            num = ts[c] * ts[d] - ts[a] * ts[b]
            den = (ts[c] + ts[d]) - (ts[a] + ts[b])
            return rat_norm(num, den)

        for a in range(n):
            for b in range(a + 2, n):
                if a == 0 and b == n - 1:
                    continue
                items = []
                for u in range(a):
                    for w in range(a + 1, b):
                        xv = X_val(u, w, a, b)
                        # bucket must be a
                        require(rat_cmp((ts[a], 1), xv) < 0 and rat_cmp(xv, (ts[a + 1], 1)) < 0, "Bucket bound L failed")
                        items.append((xv, (0, w, -u)))
                for c in range(a + 1, b):
                    for d in range(b + 1, n):
                        xv = X_val(a, b, c, d)
                        require(rat_cmp((ts[c], 1), xv) < 0 and rat_cmp(xv, (ts[c + 1], 1)) < 0, "Bucket bound R failed")
                        items.append((xv, (1, c, -d)))
                items.sort(key=lambda z: z[1])
                for idx in range(len(items) - 1):
                    require(rat_cmp(items[idx][0], items[idx + 1][0]) < 0, "Canonical order violated in D_" + str(n))

        # Full exact planarization and face vector check
        pts = pts_parabola_from_ints(ts)
        info = planarize_convex_rat(pts)
        fc, f3_int, heavy_sum = check_theorem1_on_drawing(info, "Suite2_D_" + str(n))
        require(heavy_sum == 0, "D_" + str(n) + " must be generic")
        f3 = fc.get(3, 0)
        f4 = fc.get(4, 0)
        f5 = fc.get(5, 0)
        require(f3_int == comb2(n - 4), "f3_int mismatch on D_" + str(n))
        require(2 * f3 == 3 * n * n - 15 * n + 20, "f3 formula mismatch on D_" + str(n))
        require(f5 == comb2(n - 3), "f5 formula mismatch on D_" + str(n))
        require(2 * f4 == 2 * comb4(n) - 3 * n * n + 19 * n - 30, "f4 formula mismatch on D_" + str(n))
        for k in fc:
            require(k <= 5, "Unexpected k>=6 face in D_" + str(n))

        # Verify exact bucket multiset invariant (I1) for every interior face!
        vlist = info["vlist"]
        def bucket_of(vid):
            xv = vlist[vid][0]
            for c in range(n - 1):
                if rat_cmp((ts[c], 1), xv) < 0 and rat_cmp(xv, (ts[c + 1], 1)) < 0:
                    return c
            raise RuntimeError("Interior crossing outside all buckets")

        allowed = {
            (3, (0, 1, 1)),
            (5, (0, 0, 0, 1, 1)),
            (4, (0, 0, 0, 0)),
            (4, (0, 0, 1, 1)),
        }
        for f in info["faces"]:
            if any(v < n for v in f):
                continue
            bs = sorted(bucket_of(v) for v in f)
            b0 = bs[0]
            sig = (len(f), tuple(b - b0 for b in bs))
            require(sig in allowed, "Unexpected bucket signature " + str(sig) + " in D_" + str(n))

    print("Suite 2 PASS: Lemma 1 crossing order, Theorem 2 exact face vector, and bucket invariants verified for D_5..D_9.")


def faces_from_combinatorial_orders(n, orders):
    chord_seq = {}
    for e in orders:
        chord_seq[e] = (e[0],) + orders[e] + (e[1],)
    adj = {}
    for v in range(n):
        nbrs = []
        for s in range(1, n):
            u = (v + s) % n
            if v < u:
                nbrs.append(chord_seq[(v, u)][1])
            else:
                nbrs.append(chord_seq[(u, v)][-2])
        adj[v] = nbrs
    pic = {}
    for e, seq in chord_seq.items():
        d = {}
        for idx in range(len(seq)):
            d[seq[idx]] = idx
        pic[e] = d
    for i in range(n):
        for k in range(i + 1, n):
            for j in range(k + 1, n):
                for l in range(j + 1, n):
                    c = (i, k, j, l)
                    s1 = chord_seq[(i, j)]
                    p1 = pic[(i, j)][c]
                    s2 = chord_seq[(k, l)]
                    p2 = pic[(k, l)][c]
                    adj[c] = [s1[p1 - 1], s2[p2 - 1], s1[p1 + 1], s2[p2 + 1]]
    pos = {}
    for u, lst in adj.items():
        d = {}
        for idx in range(len(lst)):
            d[lst[idx]] = idx
        pos[u] = d
    visited = set()
    faces = []
    for u, lst in adj.items():
        for v in lst:
            if (u, v) in visited:
                continue
            face = []
            cu = u
            cv = v
            while (cu, cv) not in visited:
                visited.add((cu, cv))
                face.append(cu)
                nxt_lst = adj[cv]
                nxt = nxt_lst[(pos[cv][cu] - 1) % len(nxt_lst)]
                cu, cv = cv, nxt
            if len(face) == n and all(isinstance(x, int) for x in face):
                continue
            faces.append(face)
    return faces


def chords_of_comb_edge(u, v):
    su = None if isinstance(u, int) else {(u[0], u[2]), (u[1], u[3])}
    sv = None if isinstance(v, int) else {(v[0], v[2]), (v[1], v[3])}
    if su is None and sv is None:
        return (u, v) if u < v else (v, u)
    if su is None:
        for e in sv:
            if u in e:
                return e
    if sv is None:
        for e in su:
            if v in e:
                return e
    common = su & sv
    for e in common:
        return e
    raise RuntimeError("No shared chord")


def flip_tri_comb(orders, tri):
    c0, c1, c2 = tri
    s0 = {(c0[0], c0[2]), (c0[1], c0[3])}
    s1 = {(c1[0], c1[2]), (c1[1], c1[3])}
    s2 = {(c2[0], c2[2]), (c2[1], c2[3])}
    e01 = next(iter(s0 & s1))
    e12 = next(iter(s1 & s2))
    e20 = next(iter(s2 & s0))
    new_orders = dict(orders)
    for e, a, b in ((e01, c0, c1), (e12, c1, c2), (e20, c2, c0)):
        lst = list(new_orders[e])
        ia = lst.index(a)
        ib = lst.index(b)
        require(abs(ia - ib) == 1, "Non-adjacent crossings in R3 flip")
        lst[ia], lst[ib] = lst[ib], lst[ia]
        new_orders[e] = tuple(lst)
    return new_orders


def check_levi_diagonal_on_geometric(info, label):
    n = info["n"]
    v_chords = info["v_chords"]
    faces = info["faces"]
    d_int = {}
    int_tri_cnt = 0
    for f in faces:
        if len(f) == 3 and all(v >= n for v in f):
            int_tri_cnt += 1
            for idx in range(3):
                a = f[idx]
                b = f[(idx + 1) % 3]
                shared = v_chords[a] & v_chords[b]
                require(len(shared) == 1, label + ": ambiguous chord on interior triangle")
                e = next(iter(shared))
                d_int[e] = d_int.get(e, 0) + 1
    for i in range(n):
        for j in range(i + 3, n):
            if j - i <= n - 3:
                require(d_int.get((i, j), 0) >= 1, label + ": distance>=3 diagonal has 0 interior 3-faces")
    lb = (n * (n - 5) + 5) // 6
    require(int_tri_cnt >= lb, label + ": int_tri below ceil(n(n-5)/6)")


def suite_3_levi_diagonal_and_k7_bfs():
    # 1. Check Levi-Diagonal property on D_6..D_9 and non-conic generic drawings
    for n in range(6, 10):
        info = planarize_convex_rat(pts_parabola_from_ints(make_Dn_ts(n)))
        check_levi_diagonal_on_geometric(info, "Levi_D_" + str(n))

    non_conic_generic = [
        [(0, 0), (3, 1), (7, 4), (10, 10), (11, 25), (12, 80)],
        [(0, 0), (2, 1), (5, 3), (9, 8), (11, 17), (13, 39), (14, 100)],
        [(0, 0), (1, 0), (3, 1), (6, 4), (8, 9), (10, 20), (11, 45), (12, 120)],
    ]
    for idx in range(len(non_conic_generic)):
        pts = [((x, 1), (y, 1)) for x, y in non_conic_generic[idx]]
        info = planarize_convex_rat(pts)
        require(all(m == 2 for m in info["mults"]), "Non-conic test must be generic")
        check_levi_diagonal_on_geometric(info, "Levi_NonConic_" + str(idx))

    # 2. Exhaustive BFS over ALL combinatorial types of generic pseudoline K_7 from D_7
    n = 7
    start_orders = {}
    for a in range(n):
        for b in range(a + 1, n):
            cs = []
            for w in range(a + 1, b):
                for u in range(a - 1, -1, -1):
                    cs.append((u, a, w, b))
            for c in range(a + 1, b):
                for d in range(n - 1, b, -1):
                    cs.append((a, c, b, d))
            start_orders[(a, b)] = tuple(cs)

    def state_key(orders):
        return tuple((e, orders[e]) for e in sorted(orders))

    seen = {state_key(start_orders)}
    queue = [start_orders]
    head = 0
    dist_it = {}
    min_states = {}
    min_nbr_sigs = {}
    while head < len(queue):
        cur = queue[head]
        head += 1
        faces = faces_from_combinatorial_orders(n, cur)
        int_tris = [f for f in faces if len(f) == 3 and all(isinstance(x, tuple) for x in f)]
        it = len(int_tris)
        dist_it[it] = dist_it.get(it, 0) + 1
        # Verify Levi-Diagonal property on EVERY combinatorial state of K_7!
        d_int = {}
        for f in int_tris:
            for idx in range(3):
                e = chords_of_comb_edge(f[idx], f[(idx + 1) % 3])
                d_int[e] = d_int.get(e, 0) + 1
        for i in range(n):
            for j in range(i + 3, n):
                if j - i <= n - 3:
                    require(d_int.get((i, j), 0) >= 1, "K_7 BFS state failed Levi-Diagonal")
        if it == 3:
            k_cur = state_key(cur)
            min_states[k_cur] = cur
            e2f = {}
            for fid in range(len(faces)):
                f = faces[fid]
                m = len(f)
                for idx in range(m):
                    e2f[(f[idx], f[(idx + 1) % m])] = fid
            sig_list = []
            for f in int_tris:
                ns = []
                for idx in range(3):
                    a = f[idx]
                    b = f[(idx + 1) % 3]
                    ns.append(len(faces[e2f[(b, a)]]))
                sig_list.append(tuple(sorted(ns)))
            sig_key = tuple(sorted(sig_list))
            min_nbr_sigs[k_cur] = sig_key
        for tri in int_tris:
            nxt = flip_tri_comb(cur, tri)
            k = state_key(nxt)
            if k not in seen:
                seen.add(k)
                queue.append(nxt)

    require(len(seen) == 29, "Expected exactly 29 combinatorial states for K_7, got " + str(len(seen)))
    require(dist_it == {3: 14, 4: 7, 5: 7, 7: 1}, "Unexpected K_7 interior-triangle distribution: " + str(dist_it))

    # Explicitly verify dihedral group D_7 action (rotations + reflections) on the 14 minimal states!
    def apply_dihedral(orders, shift, reflect):
        def mp(v):
            return ((shift - v) % n) if reflect else ((v + shift) % n)
        out = {}
        for (a, b), cs in orders.items():
            na = mp(a)
            nb = mp(b)
            # If na > nb, chord direction reverses so crossing order along (nb, na) reverses!
            rev = na > nb
            ne = (nb, na) if rev else (na, nb)
            mapped = [tuple(sorted((mp(c[0]), mp(c[1]), mp(c[2]), mp(c[3])))) for c in cs]
            if rev:
                mapped.reverse()
            out[ne] = tuple(mapped)
        return state_key(out)

    remaining = set(min_states.keys())
    orbits = []
    while remaining:
        rep_key = next(iter(remaining))
        rep_orders = min_states[rep_key]
        orb = set()
        has_refl_stab = False
        for reflect in (False, True):
            for shift in range(n):
                img = apply_dihedral(rep_orders, shift, reflect)
                require(img in min_states, "Dihedral image of minimal K_7 state not in minimal set")
                orb.add(img)
                if reflect and img == rep_key:
                    has_refl_stab = True
        require(has_refl_stab, "Expected reflection symmetry for minimal K_7 orbit")
        sig_set = {min_nbr_sigs[k] for k in orb}
        require(len(sig_set) == 1, "Inconsistent neighbor signatures within dihedral orbit")
        orbits.append((len(orb), next(iter(sig_set)), state_key(start_orders) in orb))
        remaining -= orb

    orbits.sort(key=lambda z: z[1])
    require(
        orbits == [
            (7, ((4, 4, 5), (4, 4, 5), (5, 5, 5)), False),
            (7, ((4, 5, 5), (4, 5, 5), (5, 5, 5)), True),
        ],
        "Unexpected dihedral orbit decomposition of minimal K_7 states: " + str(orbits),
    )
    print("Suite 3 PASS: Theorem 3(1) Levi-Diagonal verified on geometric drawings and exhaustively over all 29 generic K_7 types (explicit D_7 action confirms 2 reflection-symmetric orbits of size 7, min f3 = 31).")


def suite_4_nongeneric_Dn_star():
    for n in range(6, 10):
        ts = make_Dn_star_rat_ts(n)
        # Verify strict ordering t_0 < ... < t_{n-1}
        for i in range(n - 1):
            require(rat_cmp(ts[i], ts[i + 1]) < 0, "D_n^* abscissae not strictly increasing")
        # Verify eq. (10): 2*t_{n-3} - 3 < t_{n-2}^* < 2*t_{n-3} - 2
        ta = ts[n - 3]
        t_star = ts[n - 2]
        lo = rat_sub(rat_mul((2, 1), ta), (3, 1))
        hi = rat_sub(rat_mul((2, 1), ta), (2, 1))
        require(rat_cmp(lo, t_star) < 0 and rat_cmp(t_star, hi) < 0, "t_star bounds failed")

        # Full exact planarization of D_n^*
        pts = pts_parabola_from_rats(ts)
        info = planarize_convex_rat(pts)
        fc, f3_int, heavy_sum = check_theorem1_on_drawing(info, "Suite4_D_star_" + str(n))
        heavy_mults = [m for m in info["mults"] if m > 2]
        require(heavy_mults == [3], "D_n^* must have exactly one heavy crossing of multiplicity 3")
        require(heavy_sum == 1, "heavy_sum must be 1")
        f3 = fc.get(3, 0)
        f4 = fc.get(4, 0)
        f5 = fc.get(5, 0)
        require(f3_int == comb2(n - 4) - 1, "f3_int mismatch on D_star_" + str(n))
        require(2 * f3 == 3 * n * n - 15 * n + 18, "f3 mismatch on D_star_" + str(n))
        require(f5 == comb2(n - 3) - 3, "f5 mismatch on D_star_" + str(n))
        require(2 * f4 == 2 * comb4(n) - 3 * n * n + 19 * n - 24, "f4 mismatch on D_star_" + str(n))
        for k in fc:
            require(k <= 5, "Unexpected k>=6 face in D_star_" + str(n))

        # Verify exact 3-chord concurrency q^* = (0,n-3) ∩ (1,n-2) ∩ (2,n-1)
        heavy_vids = [v for v in range(n, len(info["vlist"])) if len(info["ordered_adj"][v]) > 4]
        require(len(heavy_vids) == 1, "Expected 1 heavy vertex id")
        require(
            info["v_chords"][heavy_vids[0]] == {(0, n - 3), (1, n - 2), (2, n - 1)},
            "Heavy crossing chords mismatch",
        )

    print("Suite 4 PASS: Theorem 3(2) exact non-generic D_n^* face vector and single triple crossing verified for n=6..9.")


# =========================================================================
# Exact algebraic-field arithmetic in Q(sqrt(D)) for Reg_6, Reg_8, Reg_12!
# Element represented as (a, b, den) meaning (a + b*sqrt(D)) / den, den > 0
# =========================================================================
def qf_norm(a, b, den, D):
    if den == 0:
        raise RuntimeError("Zero denominator in Q(sqrt(D))")
    if den < 0:
        a = -a
        b = -b
        den = -den
    if a == 0 and b == 0:
        return (0, 0, 1)
    g = gcd_int(gcd_int(a, b), den)
    return (a // g, b // g, den // g)


def qf_add(x, y, D):
    return qf_norm(x[0] * y[2] + y[0] * x[2], x[1] * y[2] + y[1] * x[2], x[2] * y[2], D)


def qf_sub(x, y, D):
    return qf_norm(x[0] * y[2] - y[0] * x[2], x[1] * y[2] - y[1] * x[2], x[2] * y[2], D)


def qf_mul(x, y, D):
    a = x[0] * y[0] + D * x[1] * y[1]
    b = x[0] * y[1] + x[1] * y[0]
    return qf_norm(a, b, x[2] * y[2], D)


def qf_div(x, y, D):
    # (a + b*sD) / (c + d*sD) = (a + b*sD)(c - d*sD) / (c^2 - D*d^2)
    c, d, dy = y
    norm_y = c * c - D * d * d
    if norm_y == 0:
        raise RuntimeError("Division by zero in Q(sqrt(D))")
    num_a = (x[0] * c - D * x[1] * d) * dy
    num_b = (x[1] * c - x[0] * d) * dy
    return qf_norm(num_a, num_b, x[2] * norm_y, D)


def qf_sign(x, D):
    # Exact sign of a + b*sqrt(D) (since den > 0)
    a, b, _ = x
    if a == 0 and b == 0:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    lhs = a * a
    rhs = D * b * b
    if a > 0:
        return 1 if lhs > rhs else -1
    return 1 if rhs > lhs else -1


def qf_cmp(x, y, D):
    return qf_sign(qf_sub(x, y, D), D)


def planarize_convex_qf(pts, D):
    n = len(pts)
    zero = (0, 0, 1)
    one = (1, 0, 1)
    vmap = {}
    vlist = []
    for i in range(n):
        vmap[pts[i]] = i
        vlist.append(pts[i])
    edge_pts = {}
    for i in range(n):
        for j in range(i + 1, n):
            edge_pts[(i, j)] = [(zero, i), (one, j)]

    for i in range(n):
        for k in range(i + 1, n):
            for j in range(k + 1, n):
                for l in range(j + 1, n):
                    x1, y1 = pts[i]
                    x2, y2 = pts[j]
                    x3, y3 = pts[k]
                    x4, y4 = pts[l]
                    dx1 = qf_sub(x2, x1, D)
                    dy1 = qf_sub(y2, y1, D)
                    dx2 = qf_sub(x4, x3, D)
                    dy2 = qf_sub(y4, y3, D)
                    den = qf_sub(qf_mul(dx1, dy2, D), qf_mul(dy1, dx2, D), D)
                    require(qf_sign(den, D) != 0, "Parallel crossing chords in Q(sqrt(D))")
                    rx = qf_sub(x3, x1, D)
                    ry = qf_sub(y3, y1, D)
                    t = qf_div(qf_sub(qf_mul(rx, dy2, D), qf_mul(ry, dx2, D), D), den, D)
                    u = qf_div(qf_sub(qf_mul(rx, dy1, D), qf_mul(ry, dx1, D), D), den, D)
                    require(
                        qf_cmp(zero, t, D) < 0 and qf_cmp(t, one, D) < 0
                        and qf_cmp(zero, u, D) < 0 and qf_cmp(u, one, D) < 0,
                        "Intersection outside open segment in Q(sqrt(D))",
                    )
                    p = (qf_add(x1, qf_mul(t, dx1, D), D), qf_add(y1, qf_mul(t, dy1, D), D))
                    if p not in vmap:
                        vmap[p] = len(vlist)
                        vlist.append(p)
                    vid = vmap[p]
                    edge_pts[(i, j)].append((t, vid))
                    edge_pts[(k, l)].append((u, vid))

    adj = [set() for _ in range(len(vlist))]
    def cmp_t(a, b):
        return qf_cmp(a[0], b[0], D)

    for e in edge_pts:
        sl = merge_sort(edge_pts[e], cmp_t)
        uniq = []
        for _, vid in sl:
            if not uniq or uniq[-1] != vid:
                uniq.append(vid)
        for idx in range(len(uniq) - 1):
            a = uniq[idx]
            b = uniq[idx + 1]
            adj[a].add(b)
            adj[b].add(a)

    ordered_adj = []
    for u in range(len(vlist)):
        ux, uy = vlist[u]
        def make_cmp(ux0, uy0):
            def cmp_v(v1, v2):
                dx1 = qf_sub(vlist[v1][0], ux0, D)
                dy1 = qf_sub(vlist[v1][1], uy0, D)
                dx2 = qf_sub(vlist[v2][0], ux0, D)
                dy2 = qf_sub(vlist[v2][1], uy0, D)
                s_dy1 = qf_sign(dy1, D)
                s_dy2 = qf_sign(dy2, D)
                h1 = 0 if (s_dy1 > 0 or (s_dy1 == 0 and qf_sign(dx1, D) > 0)) else 1
                h2 = 0 if (s_dy2 > 0 or (s_dy2 == 0 and qf_sign(dx2, D) > 0)) else 1
                if h1 != h2:
                    return -1 if h1 < h2 else 1
                c = qf_sub(qf_mul(dx1, dy2, D), qf_mul(dy1, dx2, D), D)
                sc = qf_sign(c, D)
                if sc > 0:
                    return -1
                if sc < 0:
                    return 1
                return 0
            return cmp_v
        ordered_adj.append(merge_sort(list(adj[u]), make_cmp(ux, uy)))

    pos = []
    for lst in ordered_adj:
        d = {}
        for idx in range(len(lst)):
            d[lst[idx]] = idx
        pos.append(d)

    visited = set()
    faces = []
    for u in range(len(vlist)):
        for v in ordered_adj[u]:
            if (u, v) in visited:
                continue
            face = []
            cu = u
            cv = v
            while (cu, cv) not in visited:
                visited.add((cu, cv))
                face.append(cu)
                lst = ordered_adj[cv]
                nxt = lst[(pos[cv][cu] - 1) % len(lst)]
                cu, cv = cv, nxt
            area2 = zero
            m = len(face)
            for idx in range(m):
                a = face[idx]
                b = face[(idx + 1) % m]
                term = qf_sub(qf_mul(vlist[a][0], vlist[b][1], D), qf_mul(vlist[b][0], vlist[a][1], D), D)
                area2 = qf_add(area2, term, D)
            if qf_sign(area2, D) > 0:
                faces.append(face)

    mults = [len(ordered_adj[v]) // 2 for v in range(n, len(vlist))]
    return len(vlist) - n, face_counts(faces), mults


def poonen_rubinstein_I(n):
    def d(m):
        return 1 if (n % m == 0) else 0
    # Compute 24 * I(n) exactly in integers!
    val24 = 24 * comb4(n)
    val24 += (-5 * n * n * n + 45 * n * n - 70 * n + 24) * d(2)
    val24 -= 36 * n * d(4)
    val24 += 4 * (-45 * n * n + 262 * n) * d(6)
    val24 += 24 * (
        42 * d(12) + 60 * d(18) + 35 * d(24)
        - 38 * d(30) - 82 * d(42) - 330 * d(60)
        - 144 * d(84) - 96 * d(90) - 144 * d(120) - 96 * d(210)
    ) * n
    require(val24 % 24 == 0, "Poonen-Rubinstein I(n) not integral")
    return val24 // 24


def suite_5_regular_lemmas_and_exact_reg():
    # 1. Verify Lemma 3 parallel-family bijection for n = 4..40
    for n in range(4, 41):
        seen_pairs = set()
        for s in range(n):
            ms = []
            for a in range(n):
                for b in range(a + 1, n):
                    if (a + b) % n == s:
                        m = (b - a) if (a + b == s) else (n - (b - a))
                        ms.append(m)
                        seen_pairs.add((a, b))
            expected = [m for m in range(1, n) if (m % 2 == s % 2)]
            require(sorted(ms) == expected, "Parallel family bijection failed for n=" + str(n) + " s=" + str(s))
        require(len(seen_pairs) == comb2(n), "Parallel families did not partition chords for n=" + str(n))

    # 2. Verify Lemma 4 heavy-crossing upper bound over full period n = 4..2520
    for n in range(4, 2521):
        In = poonen_rubinstein_I(n)
        diff = comb4(n) - In
        require(diff >= 0, "I(n) > C(n,4) at n=" + str(n))
        # H(n) <= diff // 2, check 24 * diff <= 5*n^3 + 480*n^2 + 28800*n (which implies diff/2 <= 5/48 n^3 + 10 n^2 + 600 n)
        require(
            24 * diff <= 5 * n * n * n + 480 * n * n + 28800 * n,
            "Lemma 4 bound failed at n=" + str(n),
        )

    # 3. Exact algebraic-field verification of Reg_4, Reg_6, Reg_8, Reg_12!
    # Reg_4 in Q(sqrt(2)) (actually integers)
    reg4 = [((1, 0, 1), (0, 0, 1)), ((0, 0, 1), (1, 0, 1)), ((-1, 0, 1), (0, 0, 1)), ((0, 0, 1), (-1, 0, 1))]
    I4, fc4, m4 = planarize_convex_qf(reg4, 2)
    require(I4 == 1 and fc4 == {3: 4}, "Reg_4 mismatch")

    # Reg_6 in Q(sqrt(3)): cos(k*pi/3), sin(k*pi/3)
    reg6 = [
        ((1, 0, 1), (0, 0, 1)),
        ((1, 0, 2), (0, 1, 2)),
        ((-1, 0, 2), (0, 1, 2)),
        ((-1, 0, 1), (0, 0, 1)),
        ((-1, 0, 2), (0, -1, 2)),
        ((1, 0, 2), (0, -1, 2)),
    ]
    I6, fc6, m6 = planarize_convex_qf(reg6, 3)
    require(I6 == poonen_rubinstein_I(6) and I6 == 13 and fc6 == {3: 18, 4: 6}, "Reg_6 mismatch")
    require(fc6[3] == 16 + 2 * sum(m - 2 for m in m6), "Reg_6 Euler mismatch")

    # Reg_8 in Q(sqrt(2)): cos(k*pi/4), sin(k*pi/4)
    reg8 = [
        ((1, 0, 1), (0, 0, 1)),
        ((0, 1, 2), (0, 1, 2)),
        ((0, 0, 1), (1, 0, 1)),
        ((0, -1, 2), (0, 1, 2)),
        ((-1, 0, 1), (0, 0, 1)),
        ((0, -1, 2), (0, -1, 2)),
        ((0, 0, 1), (-1, 0, 1)),
        ((0, 1, 2), (0, -1, 2)),
    ]
    I8, fc8, m8 = planarize_convex_qf(reg8, 2)
    require(I8 == poonen_rubinstein_I(8) and I8 == 49 and fc8 == {3: 56, 4: 24}, "Reg_8 mismatch")
    require(fc8[3] == 36 + 2 * sum(m - 2 for m in m8), "Reg_8 Euler mismatch")

    # Reg_12 in Q(sqrt(3)): cos(k*pi/6), sin(k*pi/6)
    reg12 = [
        ((1, 0, 1), (0, 0, 1)),
        ((0, 1, 2), (1, 0, 2)),
        ((1, 0, 2), (0, 1, 2)),
        ((0, 0, 1), (1, 0, 1)),
        ((-1, 0, 2), (0, 1, 2)),
        ((0, -1, 2), (1, 0, 2)),
        ((-1, 0, 1), (0, 0, 1)),
        ((0, -1, 2), (-1, 0, 2)),
        ((-1, 0, 2), (0, -1, 2)),
        ((0, 0, 1), (-1, 0, 1)),
        ((1, 0, 2), (0, -1, 2)),
        ((0, 1, 2), (-1, 0, 2)),
    ]
    I12, fc12, m12 = planarize_convex_qf(reg12, 3)
    require(I12 == poonen_rubinstein_I(12) and I12 == 301 and fc12 == {3: 276, 4: 168}, "Reg_12 mismatch")
    require(fc12[3] == 100 + 2 * sum(m - 2 for m in m12), "Reg_12 Euler mismatch")

    print("Suite 5 PASS: Lemma 3 bijection (n=4..40), Lemma 4 over full period (n=4..2520), and exact Q(sqrt(D)) Reg_4/6/8/12 verified.")


def suite_6_theorem4_explicit_constants():
    """Exact rational verification of every numerical bound in Theorem 4 for n >= 10^9."""
    # Rigorous brackets: 314159/100000 < pi < 314160/100000; 141421/100000 < sqrt(2) < 141422/100000
    pi_lo = (314159, 100000)
    pi_hi = (314160, 100000)
    n0 = 1000000000  # 10^9
    eta = (1, 10)
    eta_max = (101, 1000)
    C = (1000, 1)

    # 1. R_0 = eta - C/n0^2 > 0.9999 * eta
    r0_n0 = rat_sub(eta, rat_div(C, (n0 * n0, 1)))
    require(rat_cmp(r0_n0, rat_mul((9999, 10000), eta)) > 0, "R_0 > 0.9999*eta failed")

    # 2. D = floor(n/18) > 0.0555*n for n >= 10^9 => 1/18 - 1/n0 > 555/10000
    d_ratio_lo = rat_sub((1, 18), (1, n0))
    require(rat_cmp(d_ratio_lo, (555, 10000)) > 0, "D/n > 0.0555 failed")

    # 3. mu = C*D / (pi*n) > 17.6
    mu_lo = rat_div(rat_mul(C, d_ratio_lo), pi_hi)
    require(rat_cmp(mu_lo, (176, 10)) > 0, "mu > 17.6 failed")

    # 4. (R_0/eta)^2 - 8*R_0/(eta^2*n0) > 0.999
    r0_rat = rat_div(r0_n0, eta)
    step1_fac = rat_sub(
        rat_mul(r0_rat, r0_rat),
        rat_div(rat_mul((8, 1), r0_n0), rat_mul(rat_mul(eta, eta), (n0, 1))),
    )
    require(rat_cmp(step1_fac, (999, 1000)) > 0, "Step 1 factor > 0.999 failed")
    ER_lo = rat_mul(mu_lo, (999, 1000))
    require(rat_cmp(ER_lo, (175, 10)) > 0, "E[R] > 17.5 failed")

    # 5. eta_plus <= 0.1 + 1000/n0 < 0.10001 < 0.101 = eta_max
    eta_plus_hi = rat_add(eta, rat_div(C, (n0, 1)))
    require(rat_cmp(eta_plus_hi, (10001, 100000)) < 0, "eta_plus < 0.10001 failed")
    require(rat_cmp((10001, 100000), eta_max) < 0, "0.10001 < eta_max failed")

    # 6. Main second-moment factor: (1.0001)^2 / (1 - 0.101^2) < 1.011
    num_m = rat_mul((10001, 10000), (10001, 10000))
    den_m = rat_sub((1, 1), rat_mul(eta_max, eta_max))
    require(rat_cmp(rat_div(num_m, den_m), (1011, 1000)) < 0, "Main factor < 1.011 failed")

    # 7. Delta_min * n = 2*pi*sqrt(1 - 0.101^2) > 6.2 (check (2*pi_lo)^2 * (1 - 0.101^2) > 6.2^2 = 38.44)
    dmin_sq_lo = rat_mul(rat_mul((4, 1), rat_mul(pi_lo, pi_lo)), den_m)
    require(rat_cmp(dmin_sq_lo, (3844, 100)) > 0, "Delta_min*n > 6.2 failed")
    # Check 6*eta_plus / Delta_min + 1 < 0.10 * n: 6 * 0.10001 / 6.2 + 1/n0 < 0.10
    term_6 = rat_add(rat_div(rat_mul((6, 1), (10001, 100000)), (62, 10)), (1, n0))
    require(rat_cmp(term_6, (1, 10)) < 0, "6*eta_plus/Delta_min + 1 < 0.10*n failed")

    # 8. Error term at n0 = 10^9 (using ln(10^9) < 21, since e^21 > 2.71^21 > 10^9):
    # Verify (271/100)^21 > 10^9 in exact integers!
    p_num = 1
    p_den = 1
    for _ in range(21):
        p_num *= 271
        p_den *= 100
    require(p_num > n0 * p_den, "e^21 > 10^9 check failed")
    # Also (ln n + 1)/n is decreasing for n >= 1, so for all n >= 10^9, (ln n + 1)/n <= 22 / 10^9!
    err_ub = rat_div(
        rat_mul(rat_mul((40, 1), pi_hi), (22, 1)),
        rat_mul((555, 10000), (n0, 1)),
    )
    require(rat_cmp(err_ub, (1, 1000)) < 0, "Second-moment error term < 0.001 failed")

    # 9. Chebyshev variance ratio: 1.012 / 0.999^2 - 1 + 1/17.5 < 0.073 < 1/6
    var_ub = rat_add(
        rat_sub(rat_div((1012, 1000), rat_mul((999, 1000), (999, 1000))), (1, 1)),
        rat_div((1, 1), (175, 10)),
    )
    require(rat_cmp(var_ub, (73, 1000)) < 0, "Var/E^2 < 0.073 failed")
    require(rat_cmp((73, 1000), (1, 6)) < 0, "0.073 < 1/6 failed")

    # 10. Angle intersection radius: sqrt(2)/2 < 0.71 and 2 / (1 - 0.71) < 9
    require(2 * 100 * 100 < 2 * 71 * 71 * 2, "sqrt(2)/2 < 0.71 failed")  # 2 < 4 * 0.71^2 = 2.0164
    require(rat_cmp(rat_div((2, 1), rat_sub((1, 1), (71, 100))), (9, 1)) < 0, "2/(1-0.71) < 9 failed")

    # 11. Packing size and heavy subtraction: pi / (7.2 * 10^9) > 4.3 * 10^-10, H(n)/n^4 < 1.1 * 10^-10, diff > 10^-10
    pack_lo = rat_div(pi_lo, (7200000000, 1))
    require(rat_cmp(pack_lo, (43, 100000000000)) > 0, "Packing density > 4.3e-10 failed")
    heavy_coeff_hi = rat_add(rat_add((5, 48), (10, n0)), (600, n0 * n0))
    require(rat_cmp(heavy_coeff_hi, (11, 100)) < 0, "H(n)/n^3 < 0.11 failed")
    heavy_over_n4_hi = rat_div(heavy_coeff_hi, (n0, 1))
    require(rat_cmp(heavy_over_n4_hi, (11, 100000000000)) < 0, "H(n)/n^4 < 1.1e-10 failed")
    final_lb = rat_sub(pack_lo, heavy_over_n4_hi)
    require(rat_cmp(final_lb, (1, 10000000000)) > 0, "Final lower bound pack_lo - H(n)/n^4 > 1e-10 failed")

    print("Suite 6 PASS: All explicit numerical inequalities in Theorem 4 verified in exact rational arithmetic for n >= 10^9.")


def main():
    suite_1_universal_euler()
    suite_2_stretched_Dn()
    suite_3_levi_diagonal_and_k7_bfs()
    suite_4_nongeneric_Dn_star()
    suite_5_regular_lemmas_and_exact_reg()
    suite_6_theorem4_explicit_constants()
    print("ALL 6 EXACT VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
