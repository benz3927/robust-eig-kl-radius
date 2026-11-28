"""Independent numerical and budget checks for the new Q01 selector."""
import unittest
import numpy as np
from scipy.optimize import minimize
from src.q01_selection import (robust_mean_batch,capped_discrepancy_radius,
                               channel_traces,finite_channel_family)

class SelectionChecks(unittest.TestCase):
    def test_dual_against_independent_primal(self):
        for d in [np.array([-.7,.1,1.,2.]),np.array([0.,0.,.2,4.])]:
            for eps in [0.01,.2,1.,2.]:
                def kl(q):return np.sum(np.where(q>0,q*np.log(np.maximum(q,1e-300)*len(q)),0))
                result=minimize(lambda q:q@d,np.ones(len(d))/len(d),bounds=[(0,1)]*len(d),
                    constraints=[{'type':'eq','fun':lambda q:q.sum()-1},
                                 {'type':'ineq','fun':lambda q:eps-kl(q)}],
                    method='SLSQP',options={'ftol':1e-11,'maxiter':1000})
                self.assertTrue(result.success)
                self.assertAlmostEqual(float(robust_mean_batch(d,eps)),result.fun,places=7)
    def test_boundaries_and_invariances(self):
        d=np.array([[0.,1.,3.],[-2.,-2.,-2.]])
        np.testing.assert_allclose(robust_mean_batch(d,0),d.mean(axis=-1))
        np.testing.assert_allclose(robust_mean_batch(d,10),d.min(axis=-1))
        np.testing.assert_allclose(robust_mean_batch(d+30,.2)-30,robust_mean_batch(d,.2),atol=1e-10)
        np.testing.assert_allclose(robust_mean_batch(3*d,.2),3*robust_mean_batch(d,.2),atol=1e-10)
    def test_likelihood_budget_and_exact_uniform_control(self):
        a=np.full((2,4,4),.25)
        for shared in [False,True]:
            u,l,c=channel_traces(a,20,5,n2=3,reps=7,rng=1,shared=shared)
            self.assertEqual(c,2*20*3*6)
            np.testing.assert_array_equal(u,0);np.testing.assert_array_equal(l,0)
            _,_,other=channel_traces(a,10,11,n2=3,reps=7,rng=2,shared=shared)
            self.assertEqual(c,other)
    def test_radius_requires_no_reference_values_and_obeys_cap(self):
        u,l,_=channel_traces(finite_channel_family(),30,5,n2=3,reps=8,rng=2)
        e=capped_discrepancy_radius(u,l)
        self.assertEqual(e.shape,(8,));self.assertTrue(np.all(e>=0));self.assertTrue(np.all(e<=30**(-.5)))
        np.testing.assert_array_equal(capped_discrepancy_radius(u,u),0)
    def test_bounded_channel_samples_and_row_sums(self):
        a=finite_channel_family();u,l,_=channel_traces(a,30,5,reps=10,rng=4)
        c=np.log(a.max()/a.min())
        self.assertTrue(np.all(abs(u)<=c+1e-12));self.assertTrue(np.all(abs(l)<=c+1e-12))
        np.testing.assert_allclose(a.sum(axis=-1),1)
    def test_one_sided_calibration_and_unequal_interval_counts(self):
        from src.eig import eps_stat,eig_interval,reig_dual,reig_max_dual
        from scipy.stats import norm
        self.assertAlmostEqual(eps_stat(500),norm.ppf(.95)**2/1000)
        for args in [(0,.05),(10,.7),(10,.5)]:
            with self.assertRaises(ValueError):eps_stat(*args)
        lo=np.array([.1,.2,.3]);up=np.array([.4,.5,.6,.7])
        a,b=eig_interval(lo,up)
        self.assertEqual(a,reig_dual(lo,eps_stat(3))[0])
        self.assertEqual(b,reig_max_dual(up,eps_stat(4))[0])
    def test_invalid_dual_inputs(self):
        for values,eps in [([],0),([1,np.nan],.1),([1,2],-.1)]:
            with self.assertRaises(ValueError):robust_mean_batch(values,eps)

if __name__=='__main__':unittest.main()
