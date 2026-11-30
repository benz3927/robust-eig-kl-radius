"""Expose the scalar radius corresponding to the bounded-score validation guard."""
import numpy as np
from .q01_selection import robust_mean_batch
from .radius_rules import plugin_radius
from .validation_guard import guarded_choice


def guarded_plugin_select(traces, score_range, delta=.05, validation_fraction=.5):
    """Return zero or the plug-in radius and its computed robust maximizer.

    The guard's theorem requires independent unbiased bounded outer scores and
    a known valid score_range. This does not certify biased NMC/Gaussian scores.
    The robust optimizer here is the historical numerical solver, whose error
    needs its own tolerance if a formal approximate-argmax statement is required.
    """
    x=np.asarray(traces,float)
    eps=plugin_radius(x)
    proposed=robust_mean_batch(x,eps[...,None]).argmax(-1)
    result=guarded_choice(x,proposed,score_range,delta,validation_fraction)
    result['radius']=np.where(result['switched'],eps,0.)
    result['proposed_radius']=eps
    return result
