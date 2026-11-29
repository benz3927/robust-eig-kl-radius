# Proposition 12: explicit EIG realization and tie convention

Uniform prior on eight parameter states, four outcomes. Design A deterministically
maps five states to outcome 0 and one state each to outcomes 1,2,3. Its conditional
information terms are log(8/5) with probability 5/8 and log(8) with probability 3/8.
Thus EIG(A)=-(5/8)log(5/8)-3(1/8)log(1/8), approximately 1.07354 nats.
Design B deterministically partitions the states into two groups of four; its
conditional information term is always log(2), hence EIG(B)=log(2), approximately
0.69315. There is no noisy evidence estimation in this example.

For any data-dependent common radius >=0, A's empirical KL minimum is at most
its ordinary mean, while B's score is exactly log(2). With the SAME deterministic
tie-breaking convention for zero and positive radii (choose A on ties, for example),
robust selection of A implies zero-radius selection of A. Every changed choice
therefore loses nominal EIG. This is an exact non-improvement example within
actual Bayesian EIG models, not merely an arbitrary score construction.

The finite nonzero-probability score support is bounded. Some likelihood entries
are zero, but they are never drawn and no positive-probability log ratio is
undefined; implement 0 log 0 conventions in exact EIG. Proposition 13 can be
applied directly to bounded unbiased outer terms, without positive likelihoods.
This example does not disprove benefit on OTHER classes and thus does not
contradict Q01's existential benefit requirement.

It also does not prove statistical indistinguishability of favorable and unfavorable
models. The old sentence saying the data cannot distinguish those classes was
stronger than the monotonicity proof establishes. Repeated samples can distinguish
many such models. Only the no-strict-benefit conclusion above is asserted here.
