#!/usr/bin/env python3
"""
P4-T1 Verification Script: Structural & No-Go Theorems for a Global
Henneaux-Teitelboim Zero-Mode Clock in the 4D de Sitter Static-Patch Algebra.

Computes the identities and examples used in T1_zero_mode_no_go.md.
The note supplies the analytic arguments, operator domains, action assumptions
and normal-form theorem. Failed assertions exit nonzero.
"""

import json
import math
import os
import time
import numpy as np
import sympy as sp
from scipy.linalg import expm


def levi_civita(perm):
    inv = 0
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv % 2) else 1


def build_so1d_generators(d):
    """Build standard defining-rep generators M_{ab} (0 <= a < b <= d) of so(1, d)."""
    dim = d + 1
    eta = sp.diag(-1, *([1] * d))
    gens = []
    names = []
    for a in range(dim):
        for b in range(a + 1, dim):
            M = sp.zeros(dim, dim)
            for c in range(dim):
                for e in range(dim):
                    M[c, e] = (1 if c == a else 0) * eta[b, e] - (1 if c == b else 0) * eta[a, e]
            assert (M.T * eta + eta * M) == sp.zeros(dim, dim)
            gens.append(M)
            names.append(f"B{b}" if a == 0 else f"R{a}{b}")
    return eta, gens, names


def section1_global_ds4_killing_and_komar():
    """
    §1. Global dS4 so(1,4) Killing algebra, vanishing global HT symplectic pairing,
        exact Komar gauge identity d(omega_xi) = iota_xi eps, and half-patch split.
    """
    print("=" * 72)
    print("§1. GLOBAL dS4 so(1,4) KILLING ALGEBRA & KOMAR GAUGE IDENTITY (THEOREM 1)")
    print("=" * 72)

    tau, chi, th, ph = sp.symbols("tau chi theta phi", real=True)
    ell = sp.Symbol("ell", positive=True)
    coords = [tau, chi, th, ph]
    eta, gens, names = build_so1d_generators(4)

    # Ambient hyperboloid embedding -(X0)^2 + X1^2 + X2^2 + X3^2 + X4^2 = ell^2
    X = sp.Matrix([
        ell * sp.sinh(tau),
        ell * sp.cosh(tau) * sp.cos(chi),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.cos(th),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.sin(th) * sp.cos(ph),
        ell * sp.cosh(tau) * sp.sin(chi) * sp.sin(th) * sp.sin(ph),
    ])
    assert sp.simplify(-X[0]**2 + sum(X[i]**2 for i in range(1, 5)) - ell**2) == 0

    J = X.jacobian(coords)
    g = sp.simplify(J.T * eta * J)
    g_inv = sp.simplify(g.inv())
    sqrt_neg_g = ell**4 * sp.cosh(tau)**3 * sp.sin(chi)**2 * sp.sin(th)
    assert sp.simplify(sp.det(g) + sqrt_neg_g**2) == 0

    # Christoffel symbols of global dS4
    Gamma = [
        [
            [
                sp.simplify(
                    sp.Rational(1, 2)
                    * sum(
                        g_inv[rho, sig]
                        * (
                            sp.diff(g[sig, nu], coords[mu])
                            + sp.diff(g[sig, mu], coords[nu])
                            - sp.diff(g[mu, nu], coords[rho])
                        )
                        for sig in range(4)
                    )
                )
                for nu in range(4)
            ]
            for mu in range(4)
        ]
        for rho in range(4)
    ]

    # Pull back all 10 ambient Killing vectors to global coordinates
    KVs = [sp.simplify(g_inv * J.T * eta * M * X) for M in gens]
    Lambda0 = 3 / ell**2

    # 1a. Verify Killing equation L_xi g = 0 for all 10 KVs
    for name, xi in zip(names, KVs):
        for mu in range(4):
            for nu in range(mu, 4):
                lie_g = sum(
                    xi[rho] * sp.diff(g[mu, nu], coords[rho])
                    + g[rho, nu] * sp.diff(xi[rho], coords[mu])
                    + g[mu, rho] * sp.diff(xi[rho], coords[nu])
                    for rho in range(4)
                )
                assert sp.simplify(lie_g) == 0, f"Killing eq failed: {name} ({mu},{nu})"
    print("  [PASS] All 10 so(1,4) Killing vectors satisfy L_xi g^(0) = 0 identically.")

    # 1b. Verify int_{S^3} iota_xi eps^(0) = 0 for all 10 KVs on arbitrary tau slice
    global_integrals = {}
    for name, xi in zip(names, KVs):
        integrand = sp.simplify(xi[0] * sqrt_neg_g)
        I_S3 = sp.integrate(
            sp.integrate(sp.integrate(integrand, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi)),
            (chi, 0, sp.pi),
        )
        assert sp.simplify(I_S3) == 0, f"Nonzero S^3 integral for {name}: {I_S3}"
        global_integrals[name] = 0
    print("  [PASS] int_{S^3} iota_xi eps^(0) = 0 for all 10 Killing vectors (arbitrary tau).")

    # 1c. Verify exact Komar potential identity d(omega_xi) = +iota_xi eps^(0) for all 10 KVs
    # Convention: omega_xi = (1/(2 Lambda0)) nabla^mu xi^nu eps_{mu nu}
    #   with eps_{mu nu} = (1/2) sqrt(-g) eps_tilde_{mu nu a b} dx^a ^ dx^b,
    #   so 2-form antisymmetric components are (omega_xi)_{ab} = (1/(2 Lambda0)) sqrt(-g) eps_tilde_{mu nu a b} nabla^mu xi^nu.
    komar_components_checked = 0
    int_B_static = None
    for name, xi in zip(names, KVs):
        nab = sp.zeros(4, 4)
        for mu in range(4):
            for nu in range(4):
                val = sum(
                    g_inv[mu, rho]
                    * (
                        sp.diff(xi[nu], coords[rho])
                        + sum(Gamma[nu][rho][sig] * xi[sig] for sig in range(4))
                    )
                    for rho in range(4)
                )
                nab[mu, nu] = sp.trigsimp(sp.simplify(val))
        assert sp.trigsimp(sp.simplify(nab + nab.T)) == sp.zeros(4, 4)

        omega2 = sp.zeros(4, 4)
        for a in range(4):
            for b in range(a + 1, 4):
                s_val = sum(
                    levi_civita((mu, nu, a, b)) * nab[mu, nu]
                    for mu in range(4)
                    for nu in range(4)
                    if len({mu, nu, a, b}) == 4
                )
                omega2[a, b] = sp.simplify(sp.Rational(1, 2) * sqrt_neg_g * s_val / Lambda0)
                omega2[b, a] = -omega2[a, b]

        for a in range(4):
            for b in range(a + 1, 4):
                for c in range(b + 1, 4):
                    d_om = (
                        sp.diff(omega2[b, c], coords[a])
                        - sp.diff(omega2[a, c], coords[b])
                        + sp.diff(omega2[a, b], coords[c])
                    )
                    m = ({0, 1, 2, 3} - {a, b, c}).pop()
                    ieps = xi[m] * sqrt_neg_g * levi_civita((m, a, b, c))
                    assert sp.simplify(sp.trigsimp(d_om - ieps)) == 0, (
                        f"Komar identity failed for {name} ({a},{b},{c})"
                    )
                    komar_components_checked += 1

        if name == "B1":
            # Static-patch boost xi_static = B1 / ell
            omega_th_ph_B = sp.simplify((omega2[2, 3] / ell).subs({tau: 0, chi: sp.pi / 2}))
            int_B_static = sp.integrate(
                sp.integrate(omega_th_ph_B, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi)
            )
            assert sp.simplify(int_B_static - sp.Rational(4, 3) * sp.pi * ell**3) == 0

    print(
        f"  [PASS] Exact Komar gauge identity d(omega_xi) = iota_xi eps^(0) verified "
        f"across all {komar_components_checked} components of all 10 KVs."
    )

    # 1d. Half-patch split on tau = 0 slice: S^3 = Sigma_R (chi in [0, pi/2]) U Sigma_L ([pi/2, pi])
    xi_st = KVs[0] / ell
    int_PR = sp.integrate(
        sp.integrate(
            sp.integrate(sp.simplify(xi_st[0] * sqrt_neg_g).subs(tau, 0), (ph, 0, 2 * sp.pi)),
            (th, 0, sp.pi),
        ),
        (chi, 0, sp.pi / 2),
    )
    int_PL = sp.integrate(
        sp.integrate(
            sp.integrate(sp.simplify(xi_st[0] * sqrt_neg_g).subs(tau, 0), (ph, 0, 2 * sp.pi)),
            (th, 0, sp.pi),
        ),
        (chi, sp.pi / 2, sp.pi),
    )
    V_xi = sp.Rational(4, 3) * sp.pi * ell**3
    assert sp.simplify(int_PR - V_xi) == 0
    assert sp.simplify(int_PL + V_xi) == 0
    assert sp.simplify(int_PR + int_PL) == 0
    print(f"  [PASS] Static-patch split: int_PR = +{int_PR}, int_PL = {int_PL}, int_B omega = +{int_B_static}, sum = 0.")

    # The pure-gauge metric perturbation h = L_zeta g0 gives a nonzero
    # first-order boost flux of the volume variation on the fixed slice.
    zeta_tau = tau * sp.cos(chi)
    delta_volume = sp.diff(sqrt_neg_g * zeta_tau, tau).subs(tau, 0)
    assert sp.simplify(delta_volume - sqrt_neg_g.subs(tau, 0) * sp.cos(chi)) == 0
    perturbed_boost_flux = sp.integrate(
        xi_st[0].subs(tau, 0) * delta_volume,
        (ph, 0, 2 * sp.pi), (th, 0, sp.pi), (chi, 0, sp.pi),
    )
    assert sp.simplify(perturbed_boost_flux - sp.pi**2 * ell**3 / 2) == 0
    print(f"  [PASS] Fixed-slice pure-gauge metric perturbation has boost flux {perturbed_boost_flux}.")

    return {
        "killing_vectors_verified": len(names),
        "global_S3_integrals_all_zero": True,
        "komar_components_verified": komar_components_checked,
        "int_PR_xi_static": str(int_PR),
        "int_PL_xi_static": str(int_PL),
        "int_B_omega_static": str(int_B_static),
        "fixed_slice_gauge_example_boost_flux": str(perturbed_boost_flux),
    }


def section2_taub_decoupling_and_intertwiner():
    """
    §2. Exact 2nd-order Einstein tensor scale-invariance identity on a propagating
        4D TT graviton wave (Lemma 1.3), plus finite-dimensional operator-algebra
        check of variable-beta(Lambda) off-diagonal intertwiner vanishing.
    """
    print("\n" + "=" * 72)
    print("§2. SECOND-ORDER TAUB DECOUPLING & VARIABLE-BETA INTERTWINER (THEOREM 1)")
    print("=" * 72)

    eta_c, x, y, z = sp.symbols("eta x y z", real=True)
    ell, k, L1, kap = sp.symbols("ell k Lambda1 kappa", positive=True)
    L0 = 3 / ell**2
    a = L1 / L0
    coords = [eta_c, x, y, z]

    # Exact propagating transverse-traceless spin-2 graviton mode on dS4
    f_mode = (sp.cos(k * eta_c) + k * eta_c * sp.sin(k * eta_c)) * sp.cos(k * z)
    assert sp.simplify(sp.diff(f_mode, eta_c, 2) - 2 / eta_c * sp.diff(f_mode, eta_c) - sp.diff(f_mode, z, 2)) == 0

    def einstein_series_diag(g_mat, order=2):
        n = 4
        g_inv = sp.zeros(n, n)
        for i in range(n):
            g_inv[i, i] = sp.series(1 / g_mat[i, i], kap, 0, order + 1).removeO()
        Gamma = [[[sp.Integer(0) for _ in range(n)] for _ in range(n)] for _ in range(n)]
        for rho in range(n):
            for mu in range(n):
                for nu in range(mu, n):
                    val = sp.Rational(1, 2) * g_inv[rho, rho] * (
                        sp.diff(g_mat[rho, nu], coords[mu])
                        + sp.diff(g_mat[rho, mu], coords[nu])
                        - sp.diff(g_mat[mu, nu], coords[rho])
                    )
                    val_s = sp.expand(sp.series(val, kap, 0, order + 1).removeO())
                    Gamma[rho][mu][nu] = val_s
                    Gamma[rho][nu][mu] = val_s
        Ric = sp.zeros(n, n)
        for mu in range(n):
            for nu in range(mu, n):
                term = sp.Integer(0)
                for rho in range(n):
                    term += sp.diff(Gamma[rho][mu][nu], coords[rho]) - sp.diff(Gamma[rho][mu][rho], coords[nu])
                    for sig in range(n):
                        term += (
                            Gamma[rho][rho][sig] * Gamma[sig][mu][nu]
                            - Gamma[rho][nu][sig] * Gamma[sig][mu][rho]
                        )
                r_s = sp.expand(sp.series(term, kap, 0, order + 1).removeO())
                Ric[mu, nu] = r_s
                Ric[nu, mu] = r_s
        R_sc = sp.expand(sp.series(sum(g_inv[i, i] * Ric[i, i] for i in range(n)), kap, 0, order + 1).removeO())
        G = sp.zeros(n, n)
        for mu in range(n):
            for nu in range(mu, n):
                g_val = sp.expand(sp.series(Ric[mu, nu] - sp.Rational(1, 2) * R_sc * g_mat[mu, nu], kap, 0, order + 1).removeO())
                G[mu, nu] = g_val
                G[nu, mu] = g_val
        return G

    g0 = (ell**2 / eta_c**2) * sp.diag(-1, 1, 1, 1)
    h_phys = (ell**2 / eta_c**2) * sp.diag(0, f_mode, -f_mode, 0)
    h_tilde = h_phys - a * g0

    G_phys = einstein_series_diag(g0 + kap * h_phys, order=2)
    G_tilde = einstein_series_diag(g0 + kap * h_tilde, order=2)

    nonzero_G2_components = 0
    for mu in range(4):
        for nu in range(mu, 4):
            G0 = G_phys[mu, nu].subs(kap, 0)
            assert sp.simplify(G0 + L0 * g0[mu, nu]) == 0
            G1_p = sp.diff(G_phys[mu, nu], kap).subs(kap, 0)
            assert sp.simplify(G1_p + L0 * h_phys[mu, nu]) == 0
            G1_t = sp.diff(G_tilde[mu, nu], kap).subs(kap, 0)
            assert sp.simplify(G1_t + L0 * h_tilde[mu, nu] + L1 * g0[mu, nu]) == 0
            G2_p = sp.Rational(1, 2) * sp.diff(G_phys[mu, nu], kap, 2).subs(kap, 0)
            G2_t = sp.Rational(1, 2) * sp.diff(G_tilde[mu, nu], kap, 2).subs(kap, 0)
            if sp.simplify(G2_p) != 0:
                nonzero_G2_components += 1
            res = sp.simplify((G2_t + L1 * h_tilde[mu, nu]) - (G2_p - (L1**2 / L0) * g0[mu, nu]))
            assert res == 0, f"2nd-order scale identity failed at ({mu},{nu}): {res}"

    assert nonzero_G2_components > 0
    print(
        f"  [PASS] 2nd-order Einstein identity G^(2)[h_tilde] + L1*h_tilde = G^(2)[h_phys] - (L1^2/L0)*g^(0) "
        f"verified on propagating 4D TT graviton ({nonzero_G2_components} nonzero G^(2) upper-tri components)."
    )

    # An infinitesimal uniform metric rescaling p = -delta_Lambda/Lambda0 * g0
    # gives the sign and normalization of the linear area response at fixed cut.
    ell, G = sp.symbols("ell G", positive=True)
    delta_lam, variation = sp.symbols("delta_Lambda variation", real=True)
    Lambda0 = 3 / ell**2
    scaled_area = 4 * sp.pi * ell**2 * (1 - variation * delta_lam / Lambda0)
    patch_area_charge = -sp.diff(scaled_area, variation) / (8 * sp.pi * G * ell)
    patch_lambda_charge = (4 * sp.pi * ell**3 / 3) * delta_lam / (8 * sp.pi * G)
    assert sp.simplify(patch_area_charge - patch_lambda_charge) == 0
    print(f"  [PASS] Fixed-cut uniform rescaling has linear patch charge {patch_area_charge}.")

    # 2b. Finite-dimensional KMS/modular intertwiner test for variable beta(Lambda):
    # A_0 = M_d(C) x I_d on C^d x C^d, H_mod = h x I_d - I_d x h, b_j = 1/beta(Lambda_j).
    # For b1 != b2, check that (b1 H_mod)(K x I) = (K x I)(b2 H_mod) forces K = 0!
    d_mat = 4
    h_diag = np.diag([0.0, 1.0, math.sqrt(2.0), math.pi])
    I_d = np.eye(d_mat)
    H_mod = np.kron(h_diag, I_d) - np.kron(I_d, h_diag)

    def intertwiner_min_sval(b1, b2):
        cols = []
        for i in range(d_mat):
            for j in range(d_mat):
                E = np.zeros((d_mat, d_mat))
                E[i, j] = 1.0
                K_op = np.kron(E, I_d)
                cols.append((b1 * (H_mod @ K_op) - b2 * (K_op @ H_mod)).ravel())
        M = np.column_stack(cols)
        svals = np.linalg.svd(M, compute_uv=False)
        return float(svals[-1]), int(np.sum(svals < 1e-10))

    smin_diff, ker_diff = intertwiner_min_sval(1.0, 1.7320508)
    smin_same, ker_same = intertwiner_min_sval(1.0, 1.0)
    assert ker_diff == 0 and smin_diff > 1.0
    assert ker_same == d_mat  # Diagonal matrices in finite-dim M_d (for ergodic Type III_1 -> only C*1)
    print(
        f"  [PASS] Variable-beta intertwiner check (M_{d_mat} x I): "
        f"b1!=b2 => ker_dim={ker_diff} (min sval={smin_diff:.4f}); b1=b2 => ker_dim={ker_same} (commutant of h)."
    )

    # The same finite bulk model has a nonscalar centralizer. Compute the
    # tensor-product fixed point for a two-dimensional spectator and verify
    # that separate scalar energy shifts cancel within decomposable fibers.
    b1, b2, shift1, shift2 = sp.symbols("b1 b2 shift1 shift2", real=True)
    h = sp.diag(0, 1, 2, 3)
    identity = sp.eye(d_mat)
    modular = sp.kronecker_product(h, identity) - sp.kronecker_product(identity, h)
    bulk_basis = [sp.kronecker_product(sp.eye(d_mat)[:, i] * sp.eye(d_mat)[j, :], identity)
                  for i in range(d_mat) for j in range(d_mat)]
    spectator = sp.eye(2)
    product_generator = sp.kronecker_product(modular, spectator)
    spectator_basis = [spectator[:, i] * spectator[j, :] for i in range(2) for j in range(2)]
    product_basis = [sp.kronecker_product(a, s) for a in bulk_basis for s in spectator_basis]
    product_commutators = [product_generator * a - a * product_generator for a in product_basis]
    product_nullity = len(product_basis) - sum(comm != sp.zeros(32) for comm in product_commutators)
    assert product_nullity == ker_same * len(spectator_basis)
    # These commutators are scalar multiples of distinct basis elements.
    assert all(comm == (h[i // 4, i // 4] - h[i % 4, i % 4]) * a
               for i, bulk in enumerate(bulk_basis)
               for a, comm in zip(product_basis[4 * i:4 * (i + 1)],
                                  product_commutators[4 * i:4 * (i + 1)]))
    for rate, shift in [(b1, shift1), (b2, shift2)]:
        fiber_generator = rate * modular + shift * sp.eye(d_mat**2)
        assert all(fiber_generator * a - a * fiber_generator == rate * (modular * a - a * modular)
                   for a in bulk_basis)
    invariant_vector = sp.eye(d_mat).reshape(d_mat**2, 1)
    projection = invariant_vector * invariant_vector.T / (invariant_vector.T * invariant_vector)[0]
    assert projection != sp.zeros(d_mat**2)
    assert b1 * modular * projection - projection * b2 * modular == sp.zeros(d_mat**2)
    print(f"  [PASS] Spectator fixed space dimension {product_nullity}; scalar shifts cancel in fibers; a larger block admits an invariant projection.")

    return {
        "tt_graviton_nonzero_G2_components": nonzero_G2_components,
        "second_order_scale_identity_exact": True,
        "linear_patch_lambda_charge": str(patch_lambda_charge),
        "finite_spectator_fixed_dimension": product_nullity,
        "intertwiner_distinct_beta_ker_dim": ker_diff,
        "intertwiner_distinct_beta_min_sval": round(smin_diff, 6),
    }


def section3_so14_cohomology_and_coadjoint_orbits():
    """Compute cohomology ranks and centralizers of the published normal forms."""

    print("\n" + "=" * 72)
    print("§3. so(1,4) COHOMOLOGY & COADJOINT ORBIT DIMENSION >= 6 (THEOREM 2A)")
    print("=" * 72)

    eta, gens, names = build_so1d_generators(4)
    n = len(gens)
    assert n == 10

    def mat_to_vec(M):
        return sp.Matrix([M[a, b] for a in range(5) for b in range(a + 1, 5)])

    f = np.zeros((n, n, n), dtype=int)
    ad_mats = []
    for i in range(n):
        cols = []
        for j in range(n):
            v = mat_to_vec(gens[i] * gens[j] - gens[j] * gens[i])
            cols.append(v)
            for k in range(n):
                f[i, j, k] = int(v[k])
        ad_mats.append(sp.Matrix.hstack(*cols))

    # 3a. Killing form & non-degeneracy
    K = sp.Matrix([[(ad_mats[i] * ad_mats[j]).trace() for j in range(n)] for i in range(n)])
    assert K == sp.diag(6, 6, 6, 6, -6, -6, -6, -6, -6, -6)
    det_K = int(K.det())
    assert det_K == 6**10
    print(f"  [PASS] Killing form K = diag(6^4, (-6)^6), det(K) = {det_K} != 0 (semisimple).")

    # 3b. Chevalley-Eilenberg cohomology H^1(so(1,4), R) and H^2(so(1,4), R) over Q
    derived_mat = sp.Matrix.hstack(*[ad_mats[i].col(j) for i in range(n) for j in range(i + 1, n)])
    dim_derived = derived_mat.rank()
    dim_H1 = n - dim_derived
    assert dim_derived == 10 and dim_H1 == 0

    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    pair_idx = {p: idx for idx, p in enumerate(pairs)}

    def coeff_omega(a, b):
        if a == b:
            return None, 0
        return (pair_idx[(a, b)], 1) if a < b else (pair_idx[(b, a)], -1)

    rows = []
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                row = [0] * len(pairs)
                for a, b, c in [(i, j, k), (j, k, i), (k, i, j)]:
                    for m in range(n):
                        val = f[a, b, m]
                        if val != 0:
                            idx, sgn = coeff_omega(m, c)
                            if idx is not None:
                                row[idx] += val * sgn
                if any(row):
                    rows.append(row)
    dim_Z2 = len(pairs) - sp.Matrix(rows).rank()
    dim_B2 = sp.Matrix.hstack(*[sp.Matrix([-f[i, j, m] for (i, j) in pairs]) for m in range(n)]).rank()
    dim_H2 = dim_Z2 - dim_B2
    assert dim_Z2 == 10 and dim_B2 == 10 and dim_H2 == 0
    print(f"  [PASS] Chevalley-Eilenberg cohomology: dim H^1 = {dim_H1}, dim Z^2 = {dim_Z2} = dim B^2 => dim H^2 = {dim_H2}.")

    # Rank over the rational function field gives an upper bound across each
    # parameter family. A rank-size minor with factors nonzero on the declared
    # parameter locus certifies the matching lower bound at every member.
    B1, _, _, _, R12, _, _, R23, _, R34 = ad_mats
    a, b, c = sp.symbols("a b c", real=True, nonzero=True)
    families = [
        ("pure boost", a * B1, 6, ()),
        ("boost and rotation", a * B1 + b * R23, 8, ()),
        ("single rotation", b * R12, 6, ()),
        ("equal frequencies, same sign", b * (R12 + R34), 6, ()),
        ("equal frequencies, opposite signs", b * (R12 - R34), 6, ()),
        ("distinct absolute frequencies", b * R12 + c * R34, 8, (b - c, b + c)),
        ("pure null block", a * (B1 + R12), 6, ()),
        ("null block and rotation", a * (B1 + R12) + b * R34, 8, ()),
    ]
    orbit_dims = {}
    witness_minors = {}
    for name, adjoint, expected_rank, extra_nonzero in families:
        _, columns = adjoint.rref()
        _, row_indices = adjoint[:, list(columns)].T.rref()
        rank = len(columns)
        assert rank == expected_rank
        minor = sp.factor(adjoint.extract(row_indices, columns).det())
        assert minor != 0
        for factor, _ in sp.factor_list(minor)[1]:
            assert factor.is_nonzero or factor in extra_nonzero or -factor in extra_nonzero, (name, minor)
        orbit_dims[name] = rank
        witness_minors[name] = str(minor)
        print(f"    [PASS] {name}: rank {rank}, centralizer dimension {n - rank}, minor {minor}.")
    min_orbit_so14 = min(orbit_dims.values())
    assert min_orbit_so14 == 6
    null_block = gens[0] + gens[4]
    assert null_block**3 == sp.zeros(5)
    assert null_block**2 != sp.zeros(5)

    # Compare one orbit in two spacetime dimensions.
    _, small_gens, _ = build_so1d_generators(2)
    ad_small_boost = sp.Matrix.hstack(*[
        (small_gens[0] * gen - gen * small_gens[0]).reshape(9, 1)
        for gen in small_gens
    ])
    small_boost_rank = ad_small_boost.rank()
    assert small_boost_rank == 2
    print(f"  [PASS] Minimum across the so(1,4) normal forms: {min_orbit_so14}. so(1,2) boost orbit: {small_boost_rank}.")

    return {
        "det_killing_form": det_K,
        "dim_H1": dim_H1,
        "dim_H2": dim_H2,
        "orbit_dims_by_normal_form": orbit_dims,
        "orbit_rank_witness_minors": witness_minors,
        "min_orbit_dim_so14": min_orbit_so14,
        "boost_orbit_dim_so12": small_boost_rank,
    }


def section4_boost_spectrum_and_counterexample():
    """Compute the boost flip, null conjugation and finite-matrix norm example."""

    print("\n" + "=" * 72)
    print("§4. BOOST ADJOINT IDENTITIES AND MATRIX NORM EXAMPLE (THEOREM 2B)")
    print("=" * 72)

    # These three matrices generate the embedded so(1,2) used for any d >= 2.
    _, subgroup_gens, _ = build_so1d_generators(2)
    B1, B2, R12 = subgroup_gens
    Ep = B2 + R12
    Em = B2 - R12
    s = sp.Symbol("s", real=True)

    # 4a. Exact Lie algebra and Ad identities in so(1,4)
    assert (B1 * Ep - Ep * B1) == Ep
    assert (B1 * Em - Em * B1) == -Em
    assert (Ep * Em - Em * Ep) == 2 * B1

    g_pi = sp.simplify(sp.exp(sp.pi * R12))
    assert sp.simplify(g_pi * B1 * g_pi.inv() + B1) == sp.zeros(3, 3)
    assert sp.simplify(sp.exp(s * Ep) * B1 * sp.exp(-s * Ep) - (B1 - s * Ep)) == sp.zeros(3, 3)
    assert sp.simplify(sp.exp(s * Em) * B1 * sp.exp(-s * Em) - (B1 + s * Em)) == sp.zeros(3, 3)
    print("  [PASS] Exact identities: Ad(exp(pi R12))(B1) = -B1, Ad(exp(s E_+))(B1) = B1 - s E_+, [E_+, E_-] = 2 B1.")

    # 4b. Non-unitary finite-dimensional counterexample (5D defining rep):
    # B1 has bounded spectrum {-1, 0, +1}, evading Theorem 2B ONLY because exp(s E_+) is non-unitary!
    _, gens, _ = build_so1d_generators(4)
    B1, Ep = gens[0], gens[1] + gens[4]
    assert Ep**3 == sp.zeros(5, 5)
    B1_np = np.array(B1.tolist(), dtype=float)
    Ep_np = np.array(Ep.tolist(), dtype=float)
    norm_B1 = float(np.linalg.norm(B1_np, ord=2))
    s_test = 50.0
    gs_np = np.eye(5) + s_test * Ep_np + 0.5 * (s_test**2) * (Ep_np @ Ep_np)
    gs_inv_np = np.eye(5) - s_test * Ep_np + 0.5 * (s_test**2) * (Ep_np @ Ep_np)
    assert np.allclose(gs_np, expm(s_test * Ep_np), rtol=1e-12, atol=1e-9)
    assert np.allclose(gs_np @ gs_inv_np, np.eye(5), atol=1e-12)
    conj_norm = float(np.linalg.norm(gs_np @ B1_np @ gs_inv_np, ord=2))
    expected_norm = float(np.linalg.norm(B1_np - s_test * Ep_np, ord=2))
    assert abs(conj_norm - expected_norm) < 1e-9
    assert conj_norm > 50.0 * norm_B1  # Violates unitary norm preservation ||U B1 U^-1|| = ||B1||
    print(
        f"  [PASS] Non-unitary tightness check (5D rep): ||B1||={norm_B1:.2f}, "
        f"||Ad(exp({s_test:.0f} E_+))(B1)||={conj_norm:.2f} (norm grows linearly in |s|)."
    )

    return {
        "boost_flip_identity": True,
        "null_conjugation_identities": True,
        "non_unitary_5d_norm_at_s50": round(conj_norm, 6),
    }


def section5_pauli_deficiency_indices_and_wrapping():
    """
    §5. Pauli / deficiency-index obstruction on L^2(R_+, dLambda) (Theorem 3, E-21):
        - Exact unitary map from L^2(R_+, dLambda) to L^2((-inf, Q_*), dy) and (-inf, 0).
        - Exact deficiency indices (n_+, n_-) = (1, 0) (no self-adjoint extension).
        - Compact cut-off [Q_min, Q_*] periodic extension (1, 1) violates Weyl shift law.
    """
    print("\n" + "=" * 72)
    print("§5. PAULI / DEFICIENCY-INDEX OBSTRUCTION ON Lambda > 0 (THEOREM 3, E-21)")
    print("=" * 72)

    Lam, G = sp.symbols("Lambda G", positive=True)
    Qs, y = sp.symbols("Q_star y", real=True)
    V_xi = 4 * sp.pi * sp.sqrt(3) / Lam ** sp.Rational(3, 2)
    Vol_S4 = 24 * sp.pi**2 / Lam**2
    Q_Lam = Qs - sp.sqrt(3) / (G * sp.sqrt(Lam))
    X_Lam = -3 * sp.pi / (G * Lam)

    # 5a. Unitary equivalence for Killing clock tau_formal and modular clock s_tilde_formal
    psi = sp.Function("psi")

    for label, coord_fn, vol_fn in [
        ("Killing (tau, Q)", Q_Lam, V_xi),
        ("Modular (s_tilde, X)", X_Lam, Vol_S4),
    ]:
        jac = sp.simplify(sp.diff(coord_fn, Lam))
        assert sp.simplify(jac - vol_fn / (8 * sp.pi * G)) == 0
        phi = sp.sqrt(jac) * psi(coord_fn)
        def ordered_clock(wavefunction):
            return 4 * sp.pi * sp.I * G * (
                sp.diff(wavefunction, Lam) / vol_fn + sp.diff(wavefunction / vol_fn, Lam)
            )

        op_phi = ordered_clock(phi)
        expected = sp.sqrt(jac) * sp.I * sp.diff(psi(y), y).subs(y, coord_fn)
        assert sp.simplify(op_phi - expected) == 0
        assert sp.simplify(ordered_clock(coord_fn * phi) - coord_fn * op_phi - sp.I * phi) == 0
        print(f"  [PASS] Exact unitary equivalence U * op_formal * U^-1 = i d/dy for {label}.")

    # 5b. Deficiency indices of A_0 = i d/dy on (-inf, Q_*) and (-inf, 0)
    # A_0^* psi = +i psi => psi_+ = e^{+y}; A_0^* psi = -i psi => psi_- = e^{-y}
    norm_p_Q = sp.integrate(sp.exp(2 * y), (y, -sp.oo, Qs))
    norm_m_Q = sp.integrate(sp.exp(-2 * y), (y, -sp.oo, Qs))
    norm_p_X = sp.integrate(sp.exp(2 * y), (y, -sp.oo, 0))
    norm_m_X = sp.integrate(sp.exp(-2 * y), (y, -sp.oo, 0))
    assert norm_p_Q == sp.exp(2 * Qs) / 2 and norm_m_Q == sp.oo
    assert norm_p_X == sp.Rational(1, 2) and norm_m_X == sp.oo
    print(f"  [PASS] Deficiency indices on (-inf, Q_*): ||e^y||^2 = {norm_p_Q} < inf (n_+=1), ||e^-y||^2 = oo (n_-=0) => NO self-adjoint extension.")

    # 5c. Cut-off interval [0, L] (representing [Q_min, Q_*], L = Q_* - Q_min > 0):
    # (n_+, n_-) = (1, 1); periodic self-adjoint extension tau_0 = i d/dy wraps Q discontinuously!
    lower = sp.Symbol("a", real=True)
    L, u = sp.symbols("L u", positive=True)
    upper = lower + L
    finite_norms = [sp.simplify(sp.integrate(sp.exp(sign * 2 * y), (y, lower, upper)))
                    for sign in (1, -1)]
    for norm in finite_norms:
        assert sp.simplify(norm.subs(L, 0)) == 0
        assert sp.simplify(sp.diff(norm, L)).is_positive
    # Count jumps using the exact images of the two subintervals. With
    # L = u + rest, each image lies in a single strip of the covering line.
    rest = sp.Symbol("rest", positive=True)
    strip_width = u + rest
    left_subinterval = sp.Interval.Ropen(0, u)
    right_subinterval = sp.Interval.Ropen(u, strip_width)
    translate = sp.Lambda(y, y - u)
    strips = [sp.Interval.Ropen(-strip_width, 0), sp.Interval.Ropen(0, strip_width)]
    wrap_errors = []
    for region, strip in zip((left_subinterval, right_subinterval), strips):
        left_margin = sp.simplify(translate(region.start) - strip.start)
        right_margin = sp.simplify(strip.end - translate(region.end))
        assert left_margin.is_nonnegative and right_margin.is_nonnegative
        turn = sp.simplify(strip.start / strip_width)
        assert turn.is_integer
        wrap_errors.append((-turn * strip_width).subs(rest, L - u))
    assert wrap_errors == [L, 0]

    L_val = 2.0
    N_modes = 60
    modes = np.arange(-N_modes, N_modes + 1)
    dim = len(modes)
    # Eigenbasis e_n(y) = exp(2 pi i n y / L) / sqrt(L): (i d/dy) e_n = (-2 pi n / L) e_n
    tau_mat = np.diag(-2.0 * np.pi * modes / L_val)
    Q_mat = np.zeros((dim, dim), dtype=complex)
    for im, m in enumerate(modes):
        for in_, n in enumerate(modes):
            if m == n:
                Q_mat[im, in_] = L_val / 2.0
            else:
                Q_mat[im, in_] = L_val / (2j * np.pi * (n - m))
    assert np.allclose(Q_mat, Q_mat.conj().T)

    # Localized packet at y0 = 0.20, width sigma = 0.04; shift u = 0.50
    # Weyl law for [tau, Q] = i predicts: e^{i u tau} Q e^{-i u tau} = Q - u*I => <Q>_shifted = 0.20 - 0.50 = -0.30
    # Periodic extension instead wraps modulo L=2.0 to -0.30 + 2.00 = +1.70 (error = +2.00 = L)!
    y_grid = np.linspace(0.0, L_val, 4000, endpoint=False)
    y0, sig, u_shift = 0.20, 0.04, 0.50
    psi_grid = np.exp(-0.5 * ((y_grid - y0) / sig) ** 2)
    psi_grid /= np.sqrt(np.trapezoid(np.abs(psi_grid) ** 2, y_grid))
    c_vec = np.array(
        [np.trapezoid(np.exp(-2j * np.pi * m * y_grid / L_val) / math.sqrt(L_val) * psi_grid, y_grid) for m in modes]
    )
    c_vec /= np.linalg.norm(c_vec)
    U_u = expm(1j * u_shift * tau_mat)
    Q_orig = float(np.real(c_vec.conj() @ Q_mat @ c_vec))
    Q_wrapped = float(np.real(c_vec.conj() @ (U_u @ Q_mat @ U_u.conj().T) @ c_vec))
    weyl_pred = Q_orig - u_shift
    wrapping_error = abs(Q_wrapped - weyl_pred)
    assert abs(Q_orig - y0) < 1e-4
    assert abs(Q_wrapped - ((y0 - u_shift) % L_val)) < 1e-3
    assert abs(wrapping_error - L_val) < 1e-3
    print(
        f"  [PASS] Periodic extension on [0, {L_val}]: <Q>={Q_orig:.4f}, "
        f"<e^{{i u tau_0}} Q e^{{-i u tau_0}}>={Q_wrapped:.4f} vs Weyl={weyl_pred:.4f} "
        f"(discrepancy {wrapping_error:.4f}, approaching L)."
    )

    beta = sp.Symbol("beta_0", positive=True)
    band_trace = sp.simplify(sp.integrate(beta * sp.exp(-beta * y), (y, lower, upper)))
    assert sp.simplify(band_trace - (sp.exp(-beta * lower) - sp.exp(-beta * upper))) == 0
    assert sp.simplify(band_trace.subs(L, 0)) == 0
    assert sp.simplify(sp.diff(band_trace, L)).is_positive
    upper_bounded_trace = sp.integrate(beta * sp.exp(-beta * y), (y, -sp.oo, upper))
    assert upper_bounded_trace == sp.oo
    print(f"  [PASS] Auxiliary CLPW band trace {band_trace}; whole upper-bounded half-line trace diverges.")

    return {
        "unitary_equivalence_Killing_and_Modular": True,
        "half_line_deficiency_norms_Q": [str(norm_p_Q), str(norm_m_Q)],
        "finite_interval_deficiency_norms": [str(norm) for norm in finite_norms],
        "symbolic_wrapping_errors": [str(error) for error in wrap_errors],
        "auxiliary_finite_band_trace": str(band_trace),
        "auxiliary_upper_bounded_half_line_trace": str(upper_bounded_trace),
        "periodic_extension_Q_orig": round(Q_orig, 6),
        "periodic_extension_Q_shifted": round(Q_wrapped, 6),
        "weyl_prediction": round(weyl_pred, 6),
        "weyl_violation_magnitude": round(wrapping_error, 6),
    }


def section6_static_patch_multipole_restriction():
    """Check the smooth representative, the old annular flux and the linear selection rule."""
    print("\n" + "=" * 72)
    print("§6. SMOOTH STATIC-PATCH HT PAIRING AND LINEAR MONOPOLE SELECTION (THEOREM 4)")
    print("=" * 72)

    y, chi, th, ph = sp.symbols("y chi theta phi", real=True)
    ell, r, inner = sp.symbols("ell r epsilon", positive=True)
    area = sp.integrate(sp.sin(th), (th, 0, sp.pi), (ph, 0, 2 * sp.pi))
    assert area == 4 * sp.pi
    unit_sphere_density = sp.sin(chi)**2 * sp.sin(th)

    # Induced volume in y = X^0/ell and a chart of the unit S^3.
    global_metric = sp.diag(
        -ell**2 / (1 + y**2),
        ell**2 * (1 + y**2),
        ell**2 * (1 + y**2) * sp.sin(chi)**2,
        ell**2 * (1 + y**2) * sp.sin(chi)**2 * sp.sin(th)**2,
    )
    volume = ell**4 * (1 + y**2) * unit_sphere_density
    assert sp.factor(global_metric.det() + volume**2) == 0
    smooth_A = ell**4 * (y + y**3 / 3) * unit_sphere_density
    assert sp.simplify(sp.diff(smooth_A, y) - volume) == 0

    # Smooth north-center chart: n=(sqrt(1-x.x), x). The form coefficient
    # has no singularity on a neighborhood of x=0, including x=0.
    x = sp.Matrix(sp.symbols("x1:4", real=True))
    chart = sp.Matrix.vstack(sp.Matrix([sp.sqrt(1 - x.dot(x))]), x)
    jac = chart.jacobian(x)
    center_density_squared = sp.factor((jac.T * jac).det())
    assert sp.simplify(center_density_squared - 1 / (1 - x.dot(x))) == 0
    assert center_density_squared.subs(dict.fromkeys(x, 0)) == 1
    # The equatorial coefficient relative to the smooth S^2 area form.
    equatorial_density = sp.sin(chi)**2
    assert equatorial_density.subs(chi, sp.pi / 2) == 1

    xi_y = sp.sqrt(1 + y**2) * sp.cos(chi) / ell
    xi_chi = -y * sp.sin(chi) / (ell * sp.sqrt(1 + y**2))
    cut = {y: 0, chi: sp.pi / 2}
    assert xi_y.subs(cut) == xi_chi.subs(cut) == 0
    assert (xi_chi * smooth_A).subs(cut) == 0
    profile = sp.Function("profile")(y, chi, th, ph)
    # On the slice the Lie derivative of A has only the normal derivative
    # term since A=0 there. Check the component directly for a general profile.
    lie_A = profile * xi_y * sp.diff(smooth_A, y) + sp.diff(profile * xi_chi * smooth_A, chi)
    smooth_pairing_density = sp.simplify(lie_A.subs(y, 0))
    expected_density = (profile * xi_y * volume).subs(y, 0)
    assert sp.simplify(smooth_pairing_density - expected_density) == 0
    radial_map = ell * sp.sin(chi)
    radial_weight = sp.simplify(smooth_pairing_density / (profile.subs(y, 0) * sp.sin(th)))
    assert sp.simplify(radial_weight - radial_map**2 * sp.diff(radial_map, chi)) == 0
    smooth_flux = sp.simplify(area * sp.integrate(radial_weight, (chi, 0, sp.pi / 2)))
    assert smooth_flux == 4 * sp.pi * ell**3 / 3

    # Singular old primitive: A = A_coeff dt ^ dOmega. On the annulus
    # dA = -A_coeff' dt ^ dr ^ dOmega and the inner sphere has opposite sign.
    singular_A = (ell**3 - r**3) / 3
    radial_volume = -sp.diff(singular_A, r)
    assert radial_volume == r**2
    annular_flux = area * sp.integrate(radial_volume, (r, inner, ell))
    outer_flux = area * singular_A.subs(r, ell)
    inner_flux = -area * singular_A.subs(r, inner)
    inner_limit = sp.limit(inner_flux, inner, 0, dir="+")
    assert sp.simplify(annular_flux + outer_flux + inner_flux) == 0
    assert inner_limit == -smooth_flux
    print(f"  [PASS] Smooth representative: hemisphere flux {smooth_flux}. Old annulus: total zero, inner flux tends to {inner_limit}.")

    rotations = [(0, 1),
                 (sp.sin(ph), sp.cot(th) * sp.cos(ph)),
                 (sp.cos(ph), -sp.cot(th) * sp.sin(ph))]
    for Y_th, Y_ph in rotations:
        rotation_lie = sp.diff(Y_th * smooth_A, th) + sp.diff(Y_ph * smooth_A, ph)
        assert sp.trigsimp(rotation_lie) == 0

    higher_modes_checked = 0
    for degree in range(1, 5):
        for order in range(-degree, degree + 1):
            harmonic = sp.Ynm(degree, order, th, ph).expand(func=True)
            angular_integral = sp.integrate(
                harmonic * sp.sin(th), (ph, 0, 2 * sp.pi), (th, 0, sp.pi),
            )
            assert sp.simplify(angular_integral) == 0, (degree, order)
            higher_modes_checked += 1
    assert higher_modes_checked == 24

    # F is a smooth step with derivative supported in the interior and
    # endpoint values F(0)=0, F(ell)=1. Its normalized bump is ell^3 F'/r^2.
    step = sp.Function("F")(r)
    bump = ell**3 * sp.diff(step, r) / r**2
    bump_antiderivative = sp.integrate(sp.simplify(bump * radial_volume), r)
    bump_radial_integral = sp.simplify(
        (bump_antiderivative.subs(r, ell) - bump_antiderivative.subs(r, 0))
        .subs({step.subs(r, ell): 1, step.subs(r, 0): 0})
    )
    assert bump_radial_integral == ell**3
    print(f"  [PASS] Three rotations and {higher_modes_checked} higher harmonics have zero HT pairing for the specified extension. Interior bump radial shift: {bump_radial_integral}.")

    return {
        "smooth_hemisphere_flux": str(smooth_flux),
        "old_annulus_bulk_flux": str(sp.factor(annular_flux)),
        "old_annulus_inner_flux": str(sp.factor(inner_flux)),
        "old_annulus_total_pairing": str(sp.simplify(annular_flux + inner_flux + outer_flux)),
        "old_inner_flux_limit": str(inner_limit),
        "rotations_checked": len(rotations),
        "higher_harmonic_modes_verified_zero": higher_modes_checked,
        "interior_bump_radial_shift": str(bump_radial_integral),
    }


def section7_biunimodular_nonintegrability():
    """Compute frozen-flow contractions and a Hamiltonian with eta drift."""
    print("\n" + "=" * 72)
    print("§7. BI-UNIMODULAR FROZEN FLOW ON THE ASSUMED CHART (THEOREM 5, E-55 OPEN)")
    print("=" * 72)

    X = sp.Symbol("X", negative=True)
    K, rho = sp.symbols("K rho_eff", positive=True)
    s, eta = sp.symbols("s_mod eta", real=True)
    X_of_rho_K = -24 * sp.pi**2 * K**2 / rho
    beta_of_rho_K = 2 * sp.pi * sp.sqrt(3 * K / rho)
    beta = sp.sqrt(-X / (2 * K))
    assert sp.simplify(beta.subs(X, X_of_rho_K) - beta_of_rho_K) == 0

    # Coordinates (s, X, eta, K) and omega = dX ^ ds + dK ^ deta.
    coords = (s, X, eta, K)
    omega = sp.diag(*[sp.Matrix([[0, -1], [1, 0]])] * 2)
    lapse = sp.Function("N")(X, K)
    vector = sp.Matrix([[lapse / beta, 0, 0, 0]])
    contraction = vector * omega
    assert contraction == sp.Matrix([[0, -lapse / beta, 0, 0]])
    derivative = sp.simplify(sp.diff(contraction[1], K) - sp.diff(contraction[3], X))
    assert sp.simplify(derivative + sp.diff(lapse / beta, K)) == 0
    unit_lapse = sp.simplify(derivative.subs(lapse, 1).doit())
    assert sp.simplify(unit_lapse + 1 / (2 * K * beta)) == 0
    assert unit_lapse.is_negative

    f_X = sp.Function("f")(X)
    assert sp.simplify(derivative.subs(lapse, beta * f_X).doit()) == 0
    modular_gradient = sp.Matrix([[sp.diff(X, coord) for coord in coords]])
    assert sp.simplify(contraction.subs(lapse, beta) + modular_gradient) == sp.zeros(1, 4)

    H = -2 * sp.sqrt(-2 * K * X)
    gradient = sp.Matrix([[sp.diff(H, coord) for coord in coords]])
    completed_vector = (-gradient * omega.inv()).applyfunc(sp.simplify)
    assert sp.simplify(completed_vector[0] - 1 / beta) == 0
    assert completed_vector[1] == completed_vector[3] == 0
    assert sp.simplify(completed_vector[2] + sp.sqrt(-2 * X / K)) == 0
    assert completed_vector[2].is_negative
    print(f"  [PASS] Frozen unit lapse coefficient {unit_lapse}; N = beta f(X) closes the contraction.")
    print(f"  [PASS] Hamiltonian completion: Killing rate {completed_vector[0]}, eta drift {completed_vector[2]}.")

    return {
        "beta_XK": str(beta),
        "unit_lapse_d_iota_v_omega_coeff": str(unit_lapse),
        "modular_lapse_hamiltonian": str(X),
        "killing_rate_with_eta_drift": str(completed_vector[0]),
        "eta_drift_for_hamiltonian_completion": str(completed_vector[2]),
    }


def main():
    t0 = time.time()
    results = {}
    results["section1_global_ds4"] = section1_global_ds4_killing_and_komar()
    results["section2_taub_and_intertwiner"] = section2_taub_decoupling_and_intertwiner()
    results["section3_so14_cohomology_orbits"] = section3_so14_cohomology_and_coadjoint_orbits()
    results["section4_boost_adjoint"] = section4_boost_spectrum_and_counterexample()
    results["section5_pauli_deficiency"] = section5_pauli_deficiency_indices_and_wrapping()
    results["section6_static_patch_multipoles"] = section6_static_patch_multipole_restriction()
    results["section7_biunimodular_E55"] = section7_biunimodular_nonintegrability()
    elapsed = time.time() - t0
    results["status"] = "PASS"
    results["elapsed_seconds"] = round(elapsed, 3)

    out_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(out_dir, "T1_verify_results.json")
    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)

    print("\n" + "=" * 72)
    print(f"ALL P4-T1 CHECKS PASSED ({elapsed:.2f}s). Saved {json_path}")
    print("=" * 72)


if __name__ == "__main__":
    main()
