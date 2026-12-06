#!/usr/bin/env python3
"""
bridge_calc.py -- numerical checks for bridge_theory_development.md
"Unimodular clock <-> CLPW observer algebra <-> causal-set everpresent Lambda <-> horizon entropy"

Sections
  A. Constants, units, dimensional bookkeeping (SI, explicit hbar, G, c).
  B. 4-volume of the causal past J^-(here,now) in Planck-2018 flat LCDM; compare
     l_P^2/sqrt(V4) with Lambda_obs; sqrt(N4) with S_dS, S_apparent, S_event.
  C. Exact de Sitter identities (sympy): Vol(S^4), sqrt(N)/S, S_dS = Lambda*Vol(S^4)/(8 pi G hbar),
     static-patch Killing volume V_xi, first law beta*V_xi/(8 pi G) = -dS/dLambda,
     thermal (CLPW max-entropy) spread of a unimodular clock energy -> dLambda/Lambda = 1/S_dS.
  D. Everpresent-Lambda "Model 1" (Ahmed-Dodelson-Greene-Sorkin 2004; Das-Nasiri-Yazdi 2023)
     ensembles vs DESI DR2 BAO + CMB compressed prior (theta*, omega_b, omega_bc) used by DESI DR2
     (arXiv:2503.14738, Table IV and Appendix A); LCDM and w0waCDM fits in the same pipeline;
     effective (w0, wa) inferred from each surviving realization.
  E. "Frozen / central-Lambda" variant suggested by the observer-algebra reading.

Run:  python3 bridge_calc.py            (full, ~5-10 min on 4 cores)
      python3 bridge_calc.py --quick    (fewer seeds)
All numbers quoted in the write-up come from the printed output of this script (seeded RNG).
"""
import sys, json, math, time
import numpy as np
from scipy import integrate, optimize

QUICK = "--quick" in sys.argv
OUT = {}

# =============================================================================
# A. Constants (CODATA 2018 / IAU)                                          [SI]
# =============================================================================
c     = 299792458.0               # m s^-1
G     = 6.67430e-11               # m^3 kg^-1 s^-2
hbar  = 1.054571817e-34           # J s
lP    = math.sqrt(hbar*G/c**3)    # m      (Planck length, non-reduced)
tP    = lP/c                      # s
Mpc   = 3.0856775814913673e22     # m
Gyr   = 3.15576e16                # s (Julian)
print("=== A. constants ===")
print(f"l_P = {lP:.6e} m   (sqrt(hbar G/c^3))")
# Units check of the Henneaux-Teitelboim commutator:  [T, Lambda/(8 pi G)] = i hbar  (c=1 form)
# Restoring c:  action term  (c^3/(8 pi G)) * Lambda * T   with T a 4-volume [m^4], Lambda [m^-2]
#   -> [c^3/G] = kg s^-1 ; times m^2 -> kg m^2 s^-1 = J s : same units as hbar.  OK.
#   => [T_hat, Lambda_hat] = i * 8 pi hbar G / c^3 = i * 8 pi l_P^2   (units m^4 * m^-2 = m^2) OK.
print(f"[T,Lambda] = i*8*pi*l_P^2 = i*{8*math.pi*lP**2:.4e} m^2")

# =============================================================================
# B. Planck 2018 flat LCDM (TT,TE,EE+lowE+lensing; Planck 2018 VI, arXiv:1807.06209 Table 2)
# =============================================================================
h0     = 0.6736
Om0    = 0.3153
Tcmb   = 2.7255
Neff   = 3.044
omg_g  = 2.4728e-5*(Tcmb/2.7255)**4          # photons, Omega_gamma h^2
omg_r  = omg_g*(1+0.22710731766*Neff)         # + massless neutrinos (approximation: m_nu=0)
Or0    = omg_r/h0**2
OL0    = 1-Om0-Or0
H0_SI  = h0*100e3/Mpc                         # s^-1
def E(a, Om=Om0, Or=Or0, OL=OL0):
    return np.sqrt(Or/a**4 + Om/a**3 + OL)

# conformal time (in units of 1/H0) and cosmic time
def tau_of_a(a):  # \int_0^a da'/(a'^2 E)
    return integrate.quad(lambda x: 1/(x*x*E(x)), 0, a, epsabs=0, epsrel=1e-11, limit=400)[0]
def t_of_a(a):
    return integrate.quad(lambda x: 1/(x*E(x)), 0, a, epsabs=0, epsrel=1e-11, limit=400)[0]
tau0 = tau_of_a(1.0); t0 = t_of_a(1.0)
print("\n=== B. 4-volumes in Planck-2018 LCDM ===")
print(f"Omega_r={Or0:.3e} Omega_L={OL0:.5f}  age t0 = {t0/H0_SI/Gyr:.3f} Gyr (Planck 2018 quotes 13.797+-0.023)")
# V4 of causal past of (here,now):  V = (4pi/3) \int_0^{tau0} dtau a^4 (tau0-tau)^3   [units H0^-4 with c=1]
lna = np.linspace(np.log(1e-9), 0.0, 200001)
a   = np.exp(lna)
dtau_dlna = 1/(a*E(a))
tau = integrate.cumulative_trapezoid(dtau_dlna, lna, initial=0) + 1e-9/(math.sqrt(Or0))  # radiation-era start
tau0n = tau[-1]
V4_H0 = (4*np.pi/3)*integrate.trapezoid(a**4*(tau0n-tau)**3*dtau_dlna, lna)
print(f"tau0 = {tau0:.6f} /H0 (quad) vs {tau0n:.6f} (grid)")
print(f"V4(causal past) = {V4_H0:.5f} H0^-4     [c=1]")
LH = c/H0_SI                                  # Hubble length (m)
V4 = V4_H0*LH**4                              # m^4
Lam_obs = 3*OL0*H0_SI**2/c**2                 # m^-2
sqrtN = math.sqrt(V4)/lP**2                   # sqrt(V4/l_P^4)
S_dS  = 3*math.pi/(Lam_obs*lP**2)             # A/(4 l_P^2), A = 4 pi (3/Lambda)
S_AH  = math.pi*LH**2/lP**2                   # flat FRW apparent horizon = Hubble radius c/H0
# future event horizon R_EH = a0 * c \int_{t0}^\infty dt/a = c/H0 \int_1^\infty da/(a^2 E)
REH = integrate.quad(lambda x: 1/(x*x*E(x)), 1, np.inf, epsrel=1e-10)[0]*LH
S_EH = math.pi*REH**2/lP**2
# Particle horizon
RPH = tau0*LH; S_PH = math.pi*RPH**2/lP**2
print(f"V4 = {V4:.4e} m^4 ;  sqrt(V4)/l_P^2 = sqrt(N4) = {sqrtN:.4e}   (N4 = {sqrtN**2:.3e})")
print(f"Lambda_obs = {Lam_obs:.4e} m^-2 ; Lambda l_P^2 = {Lam_obs*lP**2:.4e}")
print(f"l_P^2/sqrt(V4) = {lP**2/math.sqrt(V4):.4e} m^-2 *(1/l_P^2) -> in Planck units {lP**2/math.sqrt(V4)*1:.4e}/l_P^2... ")
ratio_L = Lam_obs*math.sqrt(V4)               # dimensionless: Lambda * sqrt(V4)
print(f"Lambda_obs * sqrt(V4) = {ratio_L:.4f}   (=> Lambda_obs = {ratio_L:.3f} / sqrt(V4))")
alpha_eff = ratio_L/(8*math.pi)
print(f"DNY convention Lambda ~ N(0, 8 pi alpha/sqrt(V)):  observed value = 1 sigma if alpha = {alpha_eff:.4f}")
print(f"  -> l_cs/l_P = 1/sqrt(2 alpha) = {1/math.sqrt(2*alpha_eff):.3f}")
print(f"S_dS(Lambda_obs) = 3pi/(Lambda l_P^2) = {S_dS:.4e}")
print(f"S_apparent(H0)   = pi c^2/(H0^2 l_P^2) = {S_AH:.4e}")
print(f"S_event          = pi R_EH^2/l_P^2     = {S_EH:.4e}  (R_EH = {REH/LH:.4f} c/H0)")
print(f"S_particle       = pi R_PH^2/l_P^2     = {S_PH:.4e}  (R_PH = {tau0:.4f} c/H0)")
print(f"sqrt(N4)/S_dS = {sqrtN/S_dS:.4f} ; sqrt(N4)/S_AH = {sqrtN/S_AH:.4f} ; sqrt(N4)/S_EH = {sqrtN/S_EH:.4f}")
# naive alternatives for 'V'
V_naive1 = LH**4                              # H0^-4
V_naive2 = (4*math.pi/3)*LH**3*c*t0/H0_SI     # Hubble volume x age
print(f"alternatives: H0^-4: Lambda sqrt(V)= {Lam_obs*LH**2:.3f};  (4pi/3)H0^-3 x t0: {Lam_obs*math.sqrt(V_naive2):.3f}")
# H^4 V at today and in matter-only universe  (DNY quote H0^4 V = 0.033 for zero dark energy)
lnaM = lna; EM = np.sqrt(Or0/a**4 + (1-Or0)/a**3)  # flat, no Lambda, same Or
dt_M = 1/(a*EM); tauM = integrate.cumulative_trapezoid(dt_M, lna, initial=0)+1e-9/math.sqrt(Or0)
V4M = (4*np.pi/3)*integrate.trapezoid(a**4*(tauM[-1]-tauM)**3*dt_M, lna)
print(f"H0^4 V4: LCDM = {V4_H0:.4f};  Omega_m=1 (with radiation) = {V4M:.4f} (analytic EdS: (4pi/3)*2^12/1980 /... see notes)")
# analytic EdS: a=(tau/tau0)^2, tau0=2/H0 ; V = (4pi/3) tau0^12 B(9,4)/tau0^8 ... = (4pi/3)*tau0^4*B(9,4)
B94 = math.gamma(9)*math.gamma(4)/math.gamma(13)
print(f"   analytic EdS H0^4 V = (4pi/3)*2^4*B(9,4) = {(4*math.pi/3)*16*B94:.5f}")
OUT['B'] = dict(t0_Gyr=t0/H0_SI/Gyr, V4_H0units=V4_H0, V4_m4=V4, sqrtN=sqrtN, Lam_obs=Lam_obs,
                Lam_lP2=Lam_obs*lP**2, Lam_sqrtV=ratio_L, alpha_eff=alpha_eff, S_dS=S_dS, S_AH=S_AH,
                S_EH=S_EH, S_PH=S_PH, REH=REH/LH, sqrtN_over_SdS=sqrtN/S_dS, sqrtN_over_SAH=sqrtN/S_AH,
                sqrtN_over_SEH=sqrtN/S_EH, H04V_EdS=V4M)

# =============================================================================
# C. Exact de Sitter identities (symbolic)
# =============================================================================
import sympy as sp
print("\n=== C. de Sitter identities (sympy, hbar=c=1, l_P^2 = G) ===")
Lm, Gs, r, ell = sp.symbols('Lambda G r ell', positive=True)
l = sp.sqrt(3/Lm)
VolS4 = sp.Rational(8,3)*sp.pi**2*l**4                       # Euclidean dS = round S^4 of radius l
S     = sp.pi*l**2/Gs                                          # A/4G, A=4 pi l^2
print("Vol(S^4) =", sp.simplify(VolS4), " ;  S_dS =", sp.simplify(S))
print("Lambda*Vol(S^4)/(8 pi G) - S_dS =", sp.simplify(Lm*VolS4/(8*sp.pi*Gs) - S))
print("Lambda^2 * Vol(S^4) =", sp.simplify(Lm**2*VolS4), "  (=> Lambda = 2 sqrt(6) pi / sqrt(V), no G!)")
sqrtN_S = sp.simplify(sp.sqrt(VolS4)/Gs / S)
print("sqrt(N)/S_dS with N = Vol(S^4)/l_P^4 :", sqrtN_S, "=", float(sqrtN_S))
# static patch: ds^2 = -(1-r^2/l^2)dt^2 + dr^2/(1-r^2/l^2) + r^2 dOmega^2 ; sqrt(-g) = r^2 sin(theta)
Vxi = sp.integrate(4*sp.pi*r**2, (r, 0, l))                    # 4-volume per unit Killing time
print("V_xi (4-volume per unit static time) =", sp.simplify(Vxi), "= thermodynamic volume 4 pi l^3/3")
beta = 2*sp.pi*l
print("beta*V_xi - Vol(S^4) =", sp.simplify(beta*Vxi - VolS4))
print("first law: beta*V_xi/(8 pi G) + dS/dLambda =", sp.simplify(beta*Vxi/(8*sp.pi*Gs) + sp.diff(S, Lm)))
# unimodular clock energy on the static patch: H_U = p_T V_xi = Lambda V_xi/(8 pi G)
HU = Lm*Vxi/(8*sp.pi*Gs)
print("H_U = Lambda V_xi/(8piG) =", sp.simplify(HU), " ; T_GH*S_dS =", sp.simplify(S/beta))
# thermal spread at T_GH of the clock energy (CLPW max-entropy state ~ e^{-beta q}, q>=0): sigma_q = 1/beta
sigL = 8*sp.pi*Gs/(beta*Vxi)
print("sigma_Lambda/Lambda (thermal clock) =", sp.simplify(sigL/Lm), " ; 1/S_dS =", sp.simplify(1/S))
# Everpresent (DNY eq.20, l_cs=l_P):  dLambda = 4 pi l_P^2/(l_cs^2 sqrt(V)) evaluated on S^4
dL_ep = 4*sp.pi/sp.sqrt(VolS4)
print("everpresent dLambda/Lambda on S^4 (l_cs=l_P) =", sp.simplify(dL_ep/Lm), "=", float(sp.simplify(dL_ep/Lm)))
print("ratio (everpresent spread)/(thermal-clock spread) =", sp.simplify(dL_ep/sigL), " (~ S_dS)")
OUT['C'] = dict(sqrtN_over_S_S4=float(sqrtN_S), ep_dL_over_L=float(sp.simplify(dL_ep/Lm)))

# =============================================================================
# D. Everpresent Lambda Model 1 vs DESI DR2 BAO + CMB compressed prior
# =============================================================================
print("\n=== D. DESI DR2 BAO (arXiv:2503.14738 Table IV) + (theta*,omega_b,omega_bc)_CMB prior (App. A) ===")
cKm = 299792.458
H100 = 100.0/cKm             # Mpc^-1 for h=1
# --- data
zB = 0.295; DV_B, sDV_B = 7.942, 0.075
rows = [  # z, DM/rd, sig, DH/rd, sig, r
    (0.510, 13.588, 0.167, 21.863, 0.425, -0.459),
    (0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
    (0.934, 21.576, 0.152, 17.641, 0.193, -0.416),
    (1.321, 27.601, 0.318, 14.176, 0.221, -0.434),
    (1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
    (2.330, 38.988, 0.531,  8.632, 0.101, -0.431)]
zs = np.array([r_[0] for r_ in rows])
dvec = [DV_B]; Cb = np.zeros((13,13)); Cb[0,0] = sDV_B**2
for k,(z,dm,sdm,dh,sdh,rho) in enumerate(rows):
    i = 1+2*k; dvec += [dm, dh]
    Cb[i,i] = sdm**2; Cb[i+1,i+1] = sdh**2; Cb[i,i+1] = Cb[i+1,i] = rho*sdm*sdh
dvec = np.array(dvec); iCb = np.linalg.inv(Cb)
muC = np.array([0.01041, 0.02223, 0.14208])
CC = 1e-9*np.array([[0.006621, 0.12444, -1.1929],[0.12444, 21.344, -94.001],[-1.1929, -94.001, 1488.4]])
iCC = np.linalg.inv(CC)

def zstar_HS(wb, wm):   # Hu & Sugiyama 1996
    g1 = 0.0783*wb**-0.238/(1+39.5*wb**0.763); g2 = 0.560/(1+21.1*wb**1.81)
    return 1048*(1+0.00124*wb**-0.738)*(1+g1*wm**g2)
def zdrag_EH(wb, wm):   # Eisenstein & Hu 1998
    b1 = 0.313*wm**-0.419*(1+0.607*wm**0.674); b2 = 0.238*wm**0.223
    return 1291*wm**0.251/(1+0.659*wm**0.828)*(1+b1*wb**b2)

# common log-a grid for all background integrals
NG = 2400 if not QUICK else 1600
LNA = np.linspace(np.log(1e-8), 0.0, NG); AG = np.exp(LNA); DL = LNA[1]-LNA[0]
def observables_from_H(Hg, wb, wm):
    """Hg: H(a) on grid AG in Mpc^-1 (array, possibly 2D [nreal, NG]). Returns obs vector (13 BAO) and theta*."""
    Hg = np.atleast_2d(Hg)
    dtau = 1/(AG*Hg)                                   # dtau/dlna
    tau = integrate.cumulative_trapezoid(dtau, LNA, axis=1, initial=0) + AG[0]/(H100*np.sqrt(omg_r))
    R = 3*wb/(4*omg_g)*AG
    cs = 1/np.sqrt(3*(1+R))
    rs_cum = integrate.cumulative_trapezoid(cs*dtau, LNA, axis=1, initial=0) + cs[0]*AG[0]/(H100*np.sqrt(omg_r))
    zst, zd = zstar_HS(wb, wm), zdrag_EH(wb, wm)
    lna_st, lna_d = -np.log(1+zst), -np.log(1+zd)
    out_rs = np.array([np.interp(lna_st, LNA, x) for x in rs_cum])*KSTAR
    out_rd = np.array([np.interp(lna_d,  LNA, x) for x in rs_cum])*KDRAG
    tau0 = tau[:,-1]
    DMst = tau0 - np.array([np.interp(lna_st, LNA, x) for x in tau])
    theta = out_rs/DMst
    lnz = -np.log(1+zs)
    DM = np.stack([t0_ - np.interp(lnz, LNA, x) for t0_, x in zip(tau0, tau)])
    Hz = np.stack([np.interp(lnz, LNA, x) for x in Hg])
    DH = 1/Hz
    tB = np.array([np.interp(-np.log(1+zB), LNA, x) for x in tau])
    HB = np.array([np.interp(-np.log(1+zB), LNA, x) for x in Hg])
    DMB = tau0 - tB; DVB = (zB*DMB**2/HB)**(1/3)
    obs = np.empty((Hg.shape[0], 13))
    obs[:,0] = DVB/out_rd
    obs[:,1::2] = DM/out_rd[:,None]; obs[:,2::2] = DH/out_rd[:,None]
    return obs, theta, out_rd, Hg[:,-1]/H100

def chi2(obs, theta, wb, wbc):
    d = obs - dvec
    cb = np.einsum('ij,jk,ik->i', d, iCb, d)
    dc = np.stack([theta-muC[0], np.full_like(theta, wb-muC[1]), np.full_like(theta, wbc-muC[2])], axis=1)
    cc = np.einsum('ij,jk,ik->i', dc, iCC, dc)
    return cb + cc, cb, cc

def H_w0wa(h, wbc, w0, wa, wb=None):
    wm = wbc  # massless neutrinos (approximation)
    wde = h*h - wm - omg_r
    f = AG**(-3*(1+w0+wa))*np.exp(-3*wa*(1-AG))
    return H100*np.sqrt(omg_r/AG**4 + wm/AG**3 + wde*f)

# --- calibration of the approximate sound-horizon pipeline
KSTAR = KDRAG = 1.0
wb_P, wc_P = 0.02237, 0.1200
o, th, rd_raw, _ = observables_from_H(H_w0wa(0.6736, wb_P+wc_P, -1, 0), wb_P, wb_P+wc_P)
KSTAR = 0.0104110/th[0]
o, th, rd_raw, _ = observables_from_H(H_w0wa(0.6736, 0.02236+0.1196, -1, 0), 0.02236, 0.1432)
KDRAG = 147.05/rd_raw[0]
print(f"calibration factors (fitting-formula z*, z_d; massless nu): K* = {KSTAR:.5f}, Kdrag = {KDRAG:.5f}")
OUT['calib'] = dict(KSTAR=KSTAR, KDRAG=KDRAG)

def chi2_w0wa(p, fix_de=False):
    if fix_de: h, wbc, wb = p; w0, wa = -1.0, 0.0
    else: h, wbc, wb, w0, wa = p
    if wa < -3 or wa > 2 or w0 < -3 or w0 > 1 or (w0+wa) >= 0: return 1e9
    obs, th, rd, _ = observables_from_H(H_w0wa(h, wbc, w0, wa), wb, wbc)
    return float(chi2(obs, th, wb, wbc)[0][0])
resL = optimize.minimize(chi2_w0wa, [0.68, 0.142, 0.0222], args=(True,), method='Nelder-Mead',
                         options=dict(xatol=1e-7, fatol=1e-6, maxiter=4000))
resW = optimize.minimize(chi2_w0wa, list(resL.x)+[-0.5, -1.5], method='Nelder-Mead',
                         options=dict(xatol=1e-7, fatol=1e-6, maxiter=20000, maxfev=20000))
hL, wbcL, wbL = resL.x
print(f"LCDM   best fit: h={hL:.4f} omega_bc={wbcL:.5f} omega_b={wbL:.5f} Om={(wbcL)/hL**2:.4f}  chi2={resL.fun:.2f}")
print(f"w0waCDM best fit: h={resW.x[0]:.4f} w0={resW.x[3]:.3f} wa={resW.x[4]:.3f}  chi2={resW.fun:.2f}  dchi2={resW.fun-resL.fun:.2f}")
print("   (DESI DR2 paper, DESI+(theta*,wb,wbc)_CMB: w0=-0.43+-0.22, wa=-1.72+-0.64, dchi2_MAP=-8.0)")
OUT['fits'] = dict(LCDM=dict(h=hL, wbc=wbcL, wb=wbL, chi2=resL.fun), w0wa=dict(x=list(resW.x), chi2=resW.fun))

def chi2_bao_free_rd(obs):
    # obs = D/r_d ; rescale by free factor k (= r_d,model/r_d,true): best k analytic
    obs = np.atleast_2d(obs)
    num = np.einsum('ij,jk,k->i', obs, iCb, dvec); den = np.einsum('ij,jk,ik->i', obs, iCb, obs)
    k = num/den; d = obs*k[:,None] - dvec
    return np.einsum('ij,jk,ik->i', d, iCb, d)
def chi2_L_bao(p):
    h, wbc = p
    obs, th, rd, _ = observables_from_H(H_w0wa(h, wbc, -1, 0), 0.02223, wbc)
    return float(chi2_bao_free_rd(obs)[0])
resLB = optimize.minimize(chi2_L_bao, [0.68, 0.14], method='Nelder-Mead')
print(f"LCDM BAO-only (free r_d): Om={resLB.x[1]/resLB.x[0]**2:.4f} chi2={resLB.fun:.2f}  (DESI DR2 quotes Om=0.2975+-0.0086)")
OUT['fits']['LCDM_BAOonly'] = dict(Om=resLB.x[1]/resLB.x[0]**2, chi2=resLB.fun)

# --- Model 1 ensembles
def model1(alpha, xi, wb=0.02223, wbc=0.14208, i0=0):
    """Ahmed et al 2004 / DNY 2023 Model 1: Lambda(V) = 8 pi alpha * sum_i sqrt(dV_i) xi_i / V,
       V = 4-volume of the past light cone measured from the big bang, only the first Friedmann eq. is used.
       The volume (and the accumulated noise) before a_start = AG[0] (deep radiation era, a = C tau) is put in
       analytically: I_j = C^4 tau^(5+j)/(5+j), S_0 = sqrt(V_0) xi_0.  xi: array (NG, nreal) of N(0,1).
       Units: Mpc, c = 1."""
    wm = wbc
    n = xi.shape[1]
    C = H100*np.sqrt(omg_r)
    # pre-start history (a < AG[i0]) treated as pure radiation era, a = C tau  (exact enough for AG[i0] <= 1e-4 up to O(a/a_eq))
    tau = np.full(n, AG[i0]/C)
    I = np.array([np.full(n, C**4*tau[0]**(5+j)/(5+j)) for j in range(4)])
    V = (4*np.pi/3)*(tau**3*I[0] - 3*tau**2*I[1] + 3*tau*I[2] - I[3])
    Ssum = np.sqrt(V)*xi[0]
    Lam = 8*np.pi*alpha*Ssum/V
    crashed = np.zeros(n, bool)
    Hg = np.empty((n, NG)); LamG = np.zeros((n, NG))
    Hg[:, :i0] = H100*np.sqrt(omg_r/AG[:i0]**4 + wm/AG[:i0]**3)   # Lambda neglected before start (DNY-like)
    for i in range(i0, NG):
        ai = AG[i]
        H2 = H100**2*(omg_r/ai**4 + wm/ai**3) + Lam/3
        crashed |= H2 <= 0
        H = np.sqrt(np.where(crashed, np.nan, H2))
        Hg[:, i] = H; LamG[:, i] = Lam
        if i == NG-1: break
        dtau = DL/(ai*H)          # explicit Euler in ln a
        a4 = ai**4
        tmid = tau + 0.5*dtau
        for j in range(4): I[j] += a4*tmid**j*dtau
        tau = tau + dtau
        Vn = (4*np.pi/3)*(tau**3*I[0] - 3*tau**2*I[1] + 3*tau*I[2] - I[3])
        dV = np.clip(Vn - V, 0, None); V = Vn
        Ssum = Ssum + np.sqrt(dV)*xi[i+1]
        Lam = np.where(crashed, 0.0, 8*np.pi*alpha*Ssum/V)
    return Hg, LamG, crashed, V

alphas = [0.0005, 0.001, 0.002, 0.005, 0.01]
NR = 6000 if not QUICK else 1500
# reference LCDM chi2 at the CMB-prior means (same omega's used for Model 1 seeds)
ens_results = {}
zstar = zstar_HS(0.02223, 0.14208)
i_star = np.searchsorted(LNA, -np.log(1+zstar))
for al in alphas:
    t1 = time.time()
    XI = np.random.default_rng(12345+int(al*1e4)).standard_normal((NG, NR))
    Hg, LamG, cr, Vf = model1(al, XI)
    ok = ~cr
    rho_tot = 3*Hg**2      # in units with 8 pi G/3 absorbed: Omega_L = Lambda/(3H^2)
    OmL = LamG/(3*Hg**2)
    obs, th, rd, hh = observables_from_H(np.where(ok[:,None], Hg, 1.0), 0.02223, 0.14208)
    X, Xb, Xc = chi2(obs, th, 0.02223, 0.14208)
    X = np.where(ok, X, np.inf)
    good = ok & np.isfinite(X)
    res = dict(alpha=al, n=NR, crash_frac=float(cr.mean()),
               h_mean=float(np.nanmean(hh[ok])), h_std=float(np.nanstd(hh[ok])),
               OmL0_std=float(np.nanstd(OmL[ok,-1])), OmL_star_std=float(np.nanstd(OmL[ok,i_star])),
               frac_OmL0_in_06_08=float(np.mean((OmL[ok,-1] > 0.6) & (OmL[ok,-1] < 0.8))),
               frac_h_gt_064=float(np.mean(hh[ok] > 0.64)),
               chi2_min=float(np.min(X)), chi2_LCDM=float(resL.fun),
               frac_within_LCDMplus10=float(np.mean(X < resL.fun + 10)),
               frac_better_than_LCDM=float(np.mean(X < resL.fun)),
               frac_better_than_w0wa=float(np.mean(X < resW.fun)))
    # the best seeds
    order = np.argsort(X)[:5]
    res['best'] = [dict(chi2=float(X[k]), chi2_bao=float(Xb[k]), chi2_cmb=float(Xc[k]), h=float(hh[k]),
                        OmL0=float(OmL[k,-1]), OmL_star=float(OmL[k,i_star])) for k in order]
    ens_results[al] = (res, Hg, LamG, ok, X, hh, OmL, XI)
    print(f"alpha={al}: crash={res['crash_frac']:.3f}  <h>={res['h_mean']:.3f}+-{res['h_std']:.3f}  "
          f"sd(OmL0)={res['OmL0_std']:.3f} sd(OmL(z*))={res['OmL_star_std']:.3f}  "
          f"P(0.6<OmL0<0.8)={res['frac_OmL0_in_06_08']:.4f}  chi2min={res['chi2_min']:.1f} "
          f"(LCDM {resL.fun:.1f}, w0wa {resW.fun:.1f})  P(chi2<LCDM+10)={res['frac_within_LCDMplus10']:.4f} "
          f"[{time.time()-t1:.0f}s]")
    for b in res['best'][:3]: print("    best:", {k: round(v, 4) for k, v in b.items()})
    OUT.setdefault('model1', []).append(res)

# --- conditional ensembles: realizations that look like our universe today (the selection any observer applies)
print("\nConditional scan: P(survive & 0.64<h<0.72 & 0.62<Omega_L0<0.76), then DESI+CMB-prior chi2 of those:")
NSCAN = 40000 if not QUICK else 8000
CH = 10000 if not QUICK else 4000
scan = []
SEL = {}
for a_start in (1e-8, 1e-4):
    i0 = int(np.searchsorted(AG, a_start))
    for al in (0.005, 0.0075, 0.01, 0.0125, 0.015, 0.02):
        nsel = 0; nalive = 0; chis = []; keep = []; bao_only = []; signch = []
        for ch in range(NSCAN//CH):
            XI = np.random.default_rng(777+ch+int(al*1e5)+int(-np.log10(a_start))*1000).standard_normal((NG, CH))
            Hg, LamG, cr, _ = model1(al, XI, i0=i0)
            ok = ~cr
            hh = Hg[:, -1]/H100
            OmL0 = LamG[:, -1]/(3*Hg[:, -1]**2)
            sel = ok & (hh > 0.64) & (hh < 0.72) & (OmL0 > 0.62) & (OmL0 < 0.76)
            nalive += ok.sum(); nsel += sel.sum()
            if sel.any():
                obs, th, rd, _ = observables_from_H(Hg[sel], 0.02223, 0.14208)
                X = chi2(obs, th, 0.02223, 0.14208)
                chis += list(X[0]); bao_only += list(chi2_bao_free_rd(obs))
                zz = 1/AG - 1; m = (zz < 2.5)
                signch += list(np.sum(np.diff(np.sign(LamG[sel][:, m]), axis=1) != 0, axis=1))
                for k in np.where(sel)[0]: keep.append((Hg[k].copy(), LamG[k].copy()))
        chis = np.array(chis)
        row = dict(a_start=a_start, alpha=al, n=NSCAN, alive=float(nalive/NSCAN), p_sel=float(nsel/NSCAN),
                   n_sel=int(nsel), chi2_min=float(chis.min()) if len(chis) else None,
                   chi2_med=float(np.median(chis)) if len(chis) else None,
                   frac_sel_better_LCDM=float(np.mean(chis < resL.fun)) if len(chis) else None,
                   frac_sel_within_LCDM_plus_6=float(np.mean(chis < resL.fun+6)) if len(chis) else None,
                   bao_only_min=float(np.min(bao_only)) if len(bao_only) else None,
                   bao_only_med=float(np.median(bao_only)) if len(bao_only) else None,
                   frac_bao_only_within_LCDM_plus_6=float(np.mean(np.array(bao_only) < resLB.fun+6)) if len(bao_only) else None,
                   frac_sign_change_z_lt_2p5=float(np.mean(np.array(signch) > 0)) if len(signch) else None)
        scan.append(row); SEL[(a_start, al)] = (keep, chis)
        print(f"  a_start={a_start:g} alpha={al}: alive={row['alive']:.3f}  P(sel)={row['p_sel']:.2e} (n={nsel})  "
              f"chi2 min/med = {row['chi2_min']}/{row['chi2_med']}  (LCDM {resL.fun:.1f}; w0wa {resW.fun:.1f}); "
              f"BAO-only free-r_d min/med = {row['bao_only_min']}/{row['bao_only_med']} (LCDM {resLB.fun:.1f}); "
              f"P(BAO-only<LCDM+6)={row['frac_bao_only_within_LCDM_plus_6']}; P(Lambda changes sign at z<2.5)={row['frac_sign_change_z_lt_2p5']}")
OUT['scan'] = scan

# --- refine best seeds: optimise (omega_bc) at fixed seed and alpha (profile), as DNY 'Method 3'
print("\nRefining best seeds (free omega_bc, omega_b within prior; alpha fixed):")
def refine(al, xi1):
    def f(p):
        wbc, wb = p
        if not (0.12 < wbc < 0.17 and 0.020 < wb < 0.025): return 1e9
        Hg, LamG, cr, _ = model1(al, xi1, wb, wbc)
        if cr[0]: return 1e9
        obs, th, rd, hh = observables_from_H(Hg, wb, wbc)
        return float(chi2(obs, th, wb, wbc)[0][0])
    return optimize.minimize(f, [0.14208, 0.02223], method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-4, maxiter=300))
OUT['refined'] = []
if not QUICK:
    for al in [0.001, 0.002]:
        res, Hg, LamG, ok, X, hh, OmL, XI = ens_results[al]
        for k in np.argsort(X)[:2]:
            r_ = refine(al, XI[:, [k]])
            print(f"  alpha={al} seed-index {k}: chi2 {X[k]:.2f} -> {r_.fun:.2f} at omega_bc={r_.x[0]:.5f}, omega_b={r_.x[1]:.5f}"
                  f"  (LCDM {resL.fun:.2f})")
            OUT['refined'].append(dict(alpha=al, idx=int(k), chi2_fixed=float(X[k]), chi2_ref=float(r_.fun), x=list(r_.x)))

# --- effective (w0,wa) of surviving realizations: fit w0waCDM to each realization's own noise-free observables
print("\nEffective CPL parameters of Model-1 realizations (fit w0waCDM to each realization's own BAO+theta*):")
def fit_cpl_to_mock(obs_m, th_m, wb, wbc):
    def f(p):
        h, w0, wa = p
        if wa < -5 or wa > 5 or w0 < -4 or w0 > 2 or (w0+wa) >= 0 or h < 0.3 or h > 1.2: return 1e9
        obs, th, rd, _ = observables_from_H(H_w0wa(h, wbc, w0, wa), wb, wbc)
        d = obs[0]-obs_m; cb = d@iCb@d; cc = ((th[0]-th_m)/math.sqrt(CC[0,0]))**2
        return float(cb+cc)
    best = None
    for start in ([0.6,-1,0],[0.7,-0.7,-1],[0.65,-1.3,0.8]):
        r_ = optimize.minimize(f, start, method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-5, maxiter=1500))
        if best is None or r_.fun < best.fun: best = r_
    return best
cpl_stats = {}
for key, (keep, chis) in SEL.items():
    if len(keep) < 5: continue
    W = []
    for (Hk, Lk), xk in list(zip(keep, chis))[:(120 if not QUICK else 30)]:
        obs_m, th_m, _, _ = observables_from_H(Hk, 0.02223, 0.14208)
        r_ = fit_cpl_to_mock(obs_m[0], th_m[0], 0.02223, 0.14208)
        # direct w_eff(z) of the realization: rho_DE ~ Lambda(a); w=-1-(1/3)dln|Lambda|/dlna, smoothed over 0.1 e-fold
        W.append((r_.x[1], r_.x[2], r_.fun, xk))
    W = np.array(W)
    q = (W[:,0] > -1) & (W[:,1] < 0); cross = W[:,0] + W[:,1] < -1
    st = dict(a_start=key[0], alpha=key[1], n=int(len(W)), w0_med=float(np.median(W[:,0])), wa_med=float(np.median(W[:,1])),
              w0_16_84=[float(np.percentile(W[:,0],16)), float(np.percentile(W[:,0],84))],
              wa_16_84=[float(np.percentile(W[:,1],16)), float(np.percentile(W[:,1],84))],
              frac_DESI_quadrant=float(q.mean()), frac_quadrant_and_crossing=float((q&cross).mean()),
              frac_cpl_resid_lt_4=float(np.mean(W[:,2] < 4)),
              corr_chi2_vs_quadrant=float(np.mean(W[q,3])) if q.any() else None)
    cpl_stats[str(key)] = st
    print(f"  {key}: n={st['n']} median w0={st['w0_med']:.2f} [{st['w0_16_84'][0]:.2f},{st['w0_16_84'][1]:.2f}] "
          f"median wa={st['wa_med']:.2f} [{st['wa_16_84'][0]:.2f},{st['wa_16_84'][1]:.2f}]  P(w0>-1&wa<0)={st['frac_DESI_quadrant']:.2f}"
          f"  P(quadrant & w0+wa<-1)={st['frac_quadrant_and_crossing']:.2f}  P(CPL describes it, resid<4)={st['frac_cpl_resid_lt_4']:.2f}")
OUT['cpl'] = cpl_stats

# =============================================================================
# E. Frozen ("central") Lambda: a single conserved Lambda drawn once, N(0, 8 pi alpha / sqrt(V0))
# =============================================================================
print("\n=== E. central/frozen Lambda (HT: Lambda conserved; spread set by present V4) ===")
# Omega_L0 = Lambda/(3 H0^2); sigma_Omega = 8 pi alpha /(3 H0^2 sqrt(V0)) evaluated self-consistently in LCDM
from scipy.stats import norm
for al in [0.002, 0.005, 0.01, alpha_eff]:
    sig = 8*math.pi*al/(3*math.sqrt(V4_H0))
    p = 2*norm.sf(OL0/sig)
    print(f"alpha={al:.4f}: sigma(Omega_L0)={sig:.3f};  P(|Omega_L0| >= {OL0:.3f}) = {p:.3e}")
OUT['E'] = dict(sigma_per_alpha=8*math.pi/(3*math.sqrt(V4_H0)))

with open(__file__.replace('.py', '_results.json'), 'w') as fh:
    json.dump(OUT, fh, indent=1, default=float)
print("\nsaved", __file__.replace('.py', '_results.json'))
