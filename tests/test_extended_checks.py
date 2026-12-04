"""Checks of proof identities, numeric certificates and real EIG counterexample."""
import unittest
import numpy as np
from src.eig import reig_dual,reig_max_dual
from src.q01_selection import robust_mean_batch
from src.robust_certificate import robust_mean_certificate
from src.finite_sample import gaussian_kl_pivot,gaussian_radius_rank
from src.radius_rules import plugin_radius,select_plugin
from src.guarded_radius import guarded_plugin_select

class ExtendedChecks(unittest.TestCase):
    def test_legacy_duals_reject_invalid_scores_and_radii(self):
        for fn in [reig_dual,reig_max_dual]:
            for d,e in [([],0),([1,np.nan],.1),([1,np.inf],.1),([1,2],-.1),([1,2],np.nan),([1,2],np.inf),([1,2],[.1,.2])]:
                with self.assertRaises(ValueError):fn(d,e)
            self.assertEqual(fn([2,2],.3)[0],2)

    def test_gaussian_pivot_matches_direct_kl(self):
        data=np.array([-2.,-1.,0.,1.,2.]);mu=.7;sigma=1.8;n=len(data)
        fitted_mean=data.mean();fitted_var=data.var()
        direct=.5*(np.log(fitted_var/sigma**2)+(sigma**2+(mu-fitted_mean)**2)/fitted_var-1)
        z=np.sqrt(n)*(fitted_mean-mu)/sigma;v=n*fitted_var/sigma**2
        self.assertAlmostEqual(float(gaussian_kl_pivot(n,z,v)),direct,places=12)
        for bad in [1,2.5,True]:
            with self.assertRaises(ValueError):gaussian_kl_pivot(bad,0,1)
        for z,v in [(np.nan,1),(0,np.nan),(0,0),(np.inf,1)]:
            with self.assertRaises(ValueError):gaussian_kl_pivot(5,z,v)

    def test_rank_radius_exact_reported_probability(self):
        r=gaussian_radius_rank(5,alpha=.05,draws=999,rng=10)
        self.assertEqual(r.rank,950);self.assertEqual(r.marginal_coverage,.95)
        with self.assertRaises(ValueError):gaussian_radius_rank(5,alpha=.001,draws=10)

    def test_primal_dual_certificate_for_asymmetric_scores(self):
        rng=np.random.default_rng(130014)
        for d in [rng.exponential(size=30),np.r_[np.zeros(29),5.],np.ones(30)]:
            for e in [0.,.01,.2,10.]:
                lo,hi=robust_mean_certificate(d,e,atol=1e-9)
                legacy=float(robust_mean_batch(d,e))
                self.assertLessEqual(lo,legacy+1e-9);self.assertLessEqual(legacy,hi+1e-9)
                self.assertLessEqual(hi-lo,1.01e-9)

    def test_total_plugin_and_guard_match_returned_radius(self):
        for d in [np.ones((8,40)),np.random.default_rng(4).uniform(size=(8,40))]:
            radius=float(plugin_radius(d));self.assertGreaterEqual(radius,0);self.assertLessEqual(radius,1/80)
            r=select_plugin(d,score_tolerance=1e-9)
            self.assertEqual(r['design_index'],int(robust_mean_batch(d,radius).argmax()))
            g=guarded_plugin_select(d,score_range=1)
            self.assertEqual(int(g['choice']),int(robust_mean_batch(d,float(g['radius'])).argmax()))
        self.assertEqual(float(plugin_radius(np.ones((8,40)))),0.)

    def test_realized_eig_counterexample_for_all_sample_compositions(self):
        # Actual deterministic channels: A partitions8 states as5/1/1/1; B as4/4.
        values=np.array([np.log(8/5)]*5+[np.log(8)]*3)
        self.assertGreater(values.mean(),np.log(2))
        for high_count in range(7):
            a=np.r_[np.full(high_count,np.log(8)),np.full(6-high_count,np.log(8/5))]
            d=np.stack([a,np.full(6,np.log(2))]);zero=int(d.mean(-1).argmax())
            for e in [0,.01,.2,1,10]:
                chosen=int(robust_mean_batch(d,e).argmax())
                self.assertFalse(chosen==0 and zero==1)

if __name__=='__main__':unittest.main()
