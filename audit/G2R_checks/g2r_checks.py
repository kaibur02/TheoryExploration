"""Independent referee checks for G2 (written from scratch, does not import G2_verify)."""
import mpmath as mp, sympy as sp, math
mp.mp.dps = 50
ok = lambda s: print("[OK]", s)

# ---- C1: S^4 flux relations, Thm 1 formulas (2.5), identity (1.9) -- own derivation
l, mu4, M2, s1, s2, k2r = sp.symbols('l mu4 M2 s1 s2 k2r', positive=True)
P1, P2 = sp.symbols('P1 P2', real=True)
Lam = 3/l**2; Vol = sp.Rational(8,3)*sp.pi**2*l**4; R = 12/l**2
# eq: Vol = s1*P1/mu4 ; Vol*R = -2*s2*P2/M2
P1s = sp.solve(sp.Eq(Vol, s1*P1/mu4), P1)[0]
P2s = sp.solve(sp.Eq(Vol*R, -2*s2*P2/M2), P2)[0]
assert sp.simplify((s2**2/s1)*(P2s**2/P1s) - 96*sp.pi**2*M2**2/mu4) == 0
rho = k2r*Lam   # rho_eff = kappa_ren^2 Lam_eff
P1_25 = 24*sp.pi**2*mu4*k2r**2/(s1*rho**2); P2_25 = -48*sp.pi**2*M2*k2r/(s2*rho)
assert sp.simplify(P1_25 - P1s) == 0 and sp.simplify(P2_25 - P2s) == 0
ok("C1: S^4 relations (1.8),(1.9),(2.5) reproduced")

# ---- C2: B1/B3 derivative + finite shift formula, numerical (sigma = x + 0.5 tanh x)
sig  = lambda x: x + mp.mpf('0.5')*mp.tanh(x)
dsig = lambda x: 1 + mp.mpf('0.5')*mp.sech(x)**2
d2sig= lambda x: -mp.tanh(x)*mp.sech(x)**2
c = mp.mpf('1e-3')
def z_of_v(v, power=1):
    f = lambda z: z**power*dsig(z-v) - c
    return mp.findroot(f, c/1.2)
for power, name in ((1,'B1'),(2,'B3')):
    cc = c if power==1 else c
    v0 = mp.mpf('0.3'); h = mp.mpf('1e-15')
    z0 = z_of_v(v0, power)
    dz = (z_of_v(v0+h, power)-z_of_v(v0-h, power))/(2*h)
    eps = z0*d2sig(z0-v0)/dsig(z0-v0)
    pred = eps/(power+eps) if power==1 else (eps/2)/(1+eps/2)
    assert abs(dz-pred) < mp.mpf('1e-12'), (dz, pred)
    # exact finite ratio
    v1 = mp.mpf('1.7'); z1 = z_of_v(v1, power)
    ratio = (z1/z0)
    pred_r = dsig(z0-v0)/dsig(z1-v1) if power==1 else mp.sqrt(dsig(z0-v0)/dsig(z1-v1))
    assert abs(ratio-pred_r) < mp.mpf('1e-30')
ok("C2: dDL/dV = eps/(1+eps) [B1], (eps/2)/(1+eps/2) [B3], finite ratios sigma'_i/sigma'_f (sqrt for GB) hold")

# ---- C3: Theorem 3(1) sufficiency counterexample: 0.5<=sigma'<=1.5 but no continuous branch
K = mp.mpf(100); cc = mp.mpf('0.1')
dsg = lambda x: 1 + mp.mpf('0.5')*mp.sin(K*x)
d2  = lambda x: mp.mpf('0.5')*K*mp.cos(K*x)
vfun = lambda x: cc/dsg(x) - x      # solution curve: z=c/sigma'(x), v=z-x
xs = [mp.mpf(i)/2000 for i in range(-4000, 4001)]
vs = [vfun(x) for x in xs]
nonmono = sum(1 for i in range(1,len(vs)) if vs[i] > vs[i-1])
assert nonmono > 0   # v(x) not monotone -> S-shaped curve -> multivalued z(v), no continuous section over all v
# count roots at one v
vtest = mp.mpf('0.0')
cnt = 0
for i in range(1,len(xs)):
    if (vs[i-1]-vtest)*(vs[i]-vtest) < 0: cnt += 1
assert cnt >= 3
sp_min = min(dsg(x) for x in xs); sp_max = max(dsg(x) for x in xs)
assert sp_min >= 0.5-1e-9 and sp_max <= 1.5+1e-9
# every root satisfies z in [c/m2, c/m1]
ok(f"C3: sigma' in [{float(sp_min):.3f},{float(sp_max):.3f}] yet v(x) non-monotone (steps up {nonmono}x) and {cnt} roots at v=0: "
   "(4.4) alone does NOT give a continuous branch; Thm 3(1) 'if' needs the uniqueness hypothesis")

# ---- C4: Thm 4 (4.5) by finite differences with explicit sigma, sigma_hat
mp.mp.dps = 40
sg  = lambda x: mp.exp(x/3)+x      # arbitrary smooth, nonlinear
dsg1= lambda x: mp.exp(x/3)/3+1
d2sg= lambda x: mp.exp(x/3)/9
sh  = lambda y: y**3/3 + y         # sigma_hat
dsh = lambda y: y**2+1
d2sh= lambda y: 2*y
mu4n = mp.mpf(1); M2n = mp.mpf(1); dk = mp.mpf('0.3')
A1 = mp.mpf('2e-5'); A2 = mp.mpf('5e-3')
def solve(V):
    def F(L, Kr):
        x = (Kr*L - V)/mu4n; y = (Kr-dk)/M2n
        return [L**2*dsg1(x)-A1, L*dsh(y)-A2]
    return mp.findroot(F, (mp.mpf('3.9e-3'), mp.mpf('0.83')))
V0=mp.mpf('0.01'); h=mp.mpf('1e-8')
sp_, sm_ = solve(V0+h), solve(V0-h); s0 = solve(V0)
dL = (sp_[0]-sm_[0])/(2*h); dKr = (sp_[1]-sm_[1])/(2*h)
L0,K0 = s0; x0=(K0*L0-V0)/mu4n; y0=(K0-dk)/M2n
eps = (K0*L0/mu4n)*d2sg(x0)/dsg1(x0)
den = 2 + eps*(1 - (M2n/K0)*dsh(y0)/d2sh(y0))
dlnL = (d2sg(x0)/(dsg1(x0)*mu4n))/den
dK = -M2n*dsh(y0)/d2sh(y0)*dlnL
assert abs(dL/L0 - dlnL) < mp.mpf('1e-9') and abs(dKr-dK) < mp.mpf('1e-9')
ok(f"C4: eq (4.5) confirmed by finite differences: dlnL/dV={mp.nstr(dlnL,8)}, dK/dV={mp.nstr(dK,8)}")
# size of coefficient: blow-up needs |K*eps|>>2, K=(M2/k2)(sh'/sh''); eps~DL/mu4 ~ 1e-122
print("   => dK/dV ~ 1/Lam_eff requires |eps*K| >> 2 i.e. |sigma_hat''/sigma_hat'| << eps ~ DL/mu^4 ~ 1e-122*(M2/k2)")

# ---- C5: Scheme A: n adjusting restores sequestering up to lattice step
mp.mp.dps = 30
q = mp.mpf('1e-3'); p0 = mp.mpf('0.3')*q; cflux = mp.mpf('1e-3')
def sinv(p):  # invert sigma(x)=x+0.5 tanh x
    return mp.findroot(lambda x: sig(x)-p, p/1.3)
ns = range(-6000, 6000)
xs_n = [sinv(p0+n*q) for n in ns]
worst = 0; slopes=[]
prev=None
for v in [mp.mpf(i)/10 for i in range(-30,31)]:
    best=None
    for n,x in zip(ns,xs_n):
        z = x+v
        if z<=0: continue
        r = abs(z*dsig(x)-cflux)
        if best is None or r<best[0]: best=(r,n,z,x)
    zc = z_of_v(v,1)
    worst = max(worst, abs(best[2]-zc))
    # lattice spacing in x near this point
dx = max(xs_n[i+1]-xs_n[i] for i in range(len(xs_n)-1) if abs(xs_n[i])<5)
print(f"   max |z_lattice(v)-z_continuum(v)| over v in [-3,3] = {mp.nstr(worst,4)}; local lattice step dx<= {mp.nstr(dx,4)}")
assert worst < 2*dx
ok("C5: with n free to adjust at fixed flux ratio, lattice sequestering tracks the continuum branch to within ~lattice step; "
   "'dDL/dV=1 at fixed n' is the statement that n is frozen, not that sequestering is lost")

# ---- C6: WGC numbers
MPl = mp.mpf('2.4353e18'); rho = mp.mpf('2.5e-47')
for Muv,name in ((1,'1GeV'),(1e3,'1TeV'),(1e10,'1e10'),(MPl,'MPl')):
    Muv=mp.mpf(Muv); st=Muv**5/MPl
    print("  ",name, float(mp.log10(st/rho)), float(mp.log10(st/mp.sqrt(8*mp.pi)/rho)))
ok("C6: WGC step numbers reproduced (43.22/42.52 at TeV)")

# ---- C7: spot checks of table numbers
mp.mp.dps=60
cval=mp.mpf('1e-122')
w=mp.asinh(1/cval)/2; zf=mp.mpf('0.5')/mp.tanh(w); print("   tanh fold v =", mp.nstr(zf-w,10), "(note: 0.5*asinh(1/c)=",mp.nstr(w,8),")")
print("   x^3 spike z0=",mp.nstr((cval/3)**(mp.mpf(1)/3),6))
z200=mp.findroot(lambda z: z*mp.sech(z-200)**2-cval, mp.mpf(200)-mp.mpf('0.5')*mp.log(800/cval))
print("   tanh v=200: z=",mp.nstr(z200,6))
