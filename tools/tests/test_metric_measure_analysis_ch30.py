"""Finite witness checks of the tangent normalization and scaling models."""
from fractions import Fraction as Q
import math
import unittest

class AMM30(unittest.TestCase):
    def test_ray_normalization(self):
        for N in (2,3,4,7):
            for r in (Q(1,2),Q(1,3),Q(2)):
                a=r**N/N-r**N/(N+1)
                self.assertEqual(a,r**N/(N*(N+1)))
                self.assertEqual(r**N/a,N*(N+1))
    def test_euclidean_normalization(self):
        for k in range(1,8):
            w=math.pi**(k/2)/math.gamma(k/2+1)
            c=(k+1)/w
            self.assertAlmostEqual(c*w/(k+1),1)
    def test_busemann_model(self):
        for z,s in ((3,2),(4,-3),(0,5)):
            for t in (10,100,10000):
                b=t-math.hypot(z,s-t)
                bn=t-math.hypot(z,s+t)
                self.assertLessEqual(b+bn,1e-10)
            self.assertAlmostEqual(b,s,delta=.01)
    def test_energy_rescale(self):
        for b in (Q(2),Q(1,3)):
            for c in (Q(1,2),Q(3)):
                for slope in (Q(0),Q(3,4),Q(5)):
                    self.assertEqual(c*(slope/b)**2/2,c/b**2*slope**2/2)
    def test_reduced_volume_coefficient(self):
        for N in (2,3,7):
            for K in (0,-1,-4):
                for r in (.1,.8,4.0):
                    for t in (.1,.5,.9):
                        a=math.sqrt(-K/N)*r
                        sigma=t if a==0 else math.sinh(t*a)/math.sinh(a)
                        self.assertGreaterEqual(sigma+1e-12,t*math.exp(-a))
    def test_fisher_heat_tail_exponent(self):
        for T in (Q(1,2),Q(1),Q(3)):
            for gap in (Q(1),Q(3),Q(7)):
                a=gap/(4*T)
                self.assertEqual(4*a*a*T-2*a*gap,-gap*gap/(4*T))
    def test_flow_cost_identity(self):
        for x,y,t in ((Q(3),Q(1),Q(-2)),(Q(0),Q(4),Q(5))):
            horizontal=Q(7,3)
            self.assertEqual(horizontal**2+(x+t-y)**2,
                         horizontal**2+(x-y)**2+2*t*(x-y)+t*t)
    def test_dimension_reduction_optimization(self):
        for M in (2,3,5,8):
            for a,b,t in ((.5,3.,.2),(2.,.3,.7),(1.,1.,.5)):
                alpha=a**(-1/(M-1))
                beta=b**(-1/(M-1))
                mixed=(1-t)*alpha+t*beta
                rhs=(1-t)*(a/alpha)**(-1/M)+t*(b/beta)**(-1/M)
                self.assertAlmostEqual(mixed,rhs)
    def test_entropy_branching_gap(self):
        T=Q(1,3)
        for e in (Q(1,100),Q(1,1000)):
            A=Q(1)-e/(T+e)-T*e/((T+e)*(1-T))
            self.assertEqual(1-A,e/((T+e)*(1-T)))
            self.assertEqual((T/(T+e))/(1-A),T*(1-T)/e)
    def test_regular_volume_to_green_exponent(self):
        for n in (3,4,7):
            for r in (.1,.01,.001):
                # Exact integral for V(s)=s**n from r to 1.
                F=(r**(2-n)-1)/(n-2)
                self.assertAlmostEqual(F*r**(n-2),(1-r**(n-2))/(n-2))
    def test_tau_dominates_reduced_sigma(self):
        def distortion(K,M,t,r):
            if K==0 or r==0: return t
            q=math.sqrt(abs(K)/M)*r
            if K>0:
                return math.inf if q>=math.pi else math.sin(t*q)/math.sin(q)
            return math.sinh(t*q)/math.sinh(q)
        for N in (1.3,2.,4.,8.):
            for K in (-4.,0.,1.,3.):
                for r in (.01,.3,.8,2.):
                    for t in (.1,.5,.9):
                        sigma=distortion(K,N,t,r)
                        tau=t**(1/N)*distortion(K,N-1,t,r)**(1-1/N)
                        self.assertTrue(tau>=sigma-1e-12 or math.isinf(tau))

    def test_refined_volume_coefficient(self):
        for N in (2,3,7):
            for K in (-1,-4,-10):
                for r in (.02,.7,4.0):
                    for t in (.1,.5,.9):
                        a=math.sqrt(-K/N)*r
                        sigma=math.sinh(t*a)/math.sinh(a)
                        self.assertGreaterEqual(sigma+1e-12,t*math.exp(-(1-t)*a))

    def test_product_reverse_volume_growth(self):
        # A discrete radial model of the Fubini formula for X x R^3.
        masses=[(Q(0),Q(1,3)),(Q(1,2),Q(2)),(Q(3,2),Q(5,2))]
        volumes=[]
        for r in (Q(1,4),Q(1),Q(2),Q(3)):
            # common positive Euclidean unit-ball factor omitted
            volumes.append(sum(float(m)*(1-float((d/r)**2))**1.5
                               for d,m in masses if d<r))
        self.assertEqual(volumes,sorted(volumes))

    def test_green_dyadic_sum(self):
        # Reverse growth of order 3 controls the far-annulus sum.
        for r in (Q(1,100),Q(2),Q(5)):
            for V in (Q(1,7),Q(3)):
                terms=[(2**j*r)**2/(2**(3*j)*V) for j in range(20)]
                self.assertLess(sum(terms),2*r*r/V)

    def test_harnack_square_completion(self):
        for p in (Q(2),Q(5,2),Q(7)):
            for q in (Q(1),p):
                for w in (Q(0),Q(1,3),Q(5)):
                    for e in (Q(0),Q(1,2),Q(5)):
                        for I in (Q(1,2),Q(2)):
                            lhs=float(p-1)*float(e)/(float(q)**2)-float(w/q)*math.sqrt(float(e/I))
                            self.assertGreaterEqual(lhs,-float(w*w/(4*(p-1)*I))-1e-12)

    def test_no_lower_stratum_exponent(self):
        for n in range(2,12):
            for k in range(1,n):
                # Product has regular dimensions n+3 and k+3.
                self.assertEqual((n+1)*(k+3)-(n+3)*(k+1),2*(n-k))
                self.assertGreater(Q(n+1,k+1)*Q(k+3),n+3)

    def test_heat_defect_reverse_conditioning(self):
        # Finite Markov witness: conditional averaging propagates the
        # defect inequality in the reverse-time supermartingale direction.
        m=(Q(1,4),Q(3,4))
        P=((Q(3,4),Q(1,4)),(Q(1,2),Q(1,2)))
        h=(Q(1),Q(2,3))
        m2=tuple(sum(m[i]*P[i][j] for i in range(2)) for j in range(2))
        h2=tuple(sum(m[i]*h[i]*P[i][j] for i in range(2))/m2[j]
                 for j in range(2))
        for j in range(2):
            reverse=sum(m[i]*(1-h[i])*P[i][j] for i in range(2))/m2[j]
            self.assertEqual(1-h2[j],reverse)

    def test_perimeter_penalty_sign(self):
        # Scalar analogue of the obstacle equation and signs.
        a,b,lam=Q(-1),Q(2),Q(1,10)
        for u in (Q(-3),Q(-1),Q(0),Q(2),Q(3)):
            forcing=max(a-u,0)/lam-max(u-b,0)/lam
            if u<a:self.assertGreater(forcing,0)
            elif u>b:self.assertLess(forcing,0)
            else:self.assertEqual(forcing,0)

if __name__ == '__main__': unittest.main()
